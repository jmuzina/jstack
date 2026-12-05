#!/usr/bin/env bash
# Check that every skill in a skill repository follows the AGENTS.md rules
# that can be tested mechanically.
# Usage: check-skills.sh [repository-root [other-skill-root...]]
# Skill names that skills or the README cite in backticks must exist in the
# repository or in one of the other skill roots, such as the jstack checkout
# an extension builds on.
set -euo pipefail

# Resolve symlinks, so the scripts beside this one are found when it is run
# through a link.
script_dir="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
script_root="$(dirname "$script_dir")"
root="${1:-$script_root}"
skill_roots=("$root" "${@:2}")
status=0
count=0

fail() {
  echo "$1: $2" >&2
  status=1
}

# A mistyped skill root, or one without a src directory, would hold no
# skills, so the checks that use its skills would pass without checking
# anything.
for skill_root in "${skill_roots[@]}"; do
  if [[ ! -d "$skill_root" ]]; then
    fail "$skill_root" "skill root is not a directory"
  elif [[ ! -d "$skill_root/src" ]]; then
    fail "$skill_root" "skill root has no src directory"
  fi
done
[[ $status -eq 0 ]] || exit $status

frontmatter_value() {
  # Print the value of a key from the frontmatter block at the top of a file,
  # joining YAML block scalars (">" or "|") and removing surrounding quotes.
  awk -v key="$2" '
    NR == 1 { if ($0 != "---") exit; next }
    $0 == "---" { exit }
    collecting {
      if ($0 ~ /^[[:space:]]*$/) next
      if ($0 !~ /^[[:space:]]/) exit
      sub(/^[[:space:]]+/, "")
      value = value (value == "" ? "" : " ") $0
      next
    }
    index($0, key ":") == 1 {
      value = $0
      sub("^" key ":[[:space:]]*", "", value)
      if (value == "" || value ~ /^[>|][-+0-9]*[[:space:]]*$/) { value = ""; collecting = 1; next }
      exit
    }
    END {
      sub(/[[:space:]]+$/, "", value)
      if (value ~ /^".*"$/ || value ~ /^\047.*\047$/) value = substr(value, 2, length(value) - 2)
      print value
    }
  ' "$1"
}

skill_exists() {
  local skill_root
  for skill_root in "${skill_roots[@]}"; do
    [[ -f "$skill_root/src/$1/SKILL.md" ]] && return 0
  done
  return 1
}

is_branch_reference() {
  awk -v target="$2" -v ref="$3" '
    NR == target {
      pos = index($0, "`" ref "`")
      if (pos) {
        following = substr($0, pos + length(ref) + 2)
        if (following ~ /^[[:space:]]+branch([[:space:][:punct:]]|$)/)
          found = 1
      }
      next
    }
    NR == target + 1 {
      if (pos && following ~ /^[[:space:]]*$/ &&
          $0 ~ /^[[:space:]]*branch([[:space:][:punct:]]|$)/)
        found = 1
      exit
    }
    END { exit !found }
  ' "$1"
}

for dir in "$root"/src/*/; do
  [[ -d "$dir" ]] || continue
  name="$(basename "$dir")"
  skill="$dir/SKILL.md"
  if [[ ! -f "$skill" ]]; then
    fail "$name" "missing SKILL.md"
    continue
  fi
  count=$((count + 1))
  [[ "$(head -n 1 "$skill")" == "---" ]] || fail "$name" "SKILL.md does not start with frontmatter"
  [[ "$(frontmatter_value "$skill" name)" == "$name" ]] || fail "$name" "frontmatter name does not match the directory"
  [[ -n "$(frontmatter_value "$skill" description)" ]] || fail "$name" "frontmatter description is missing"
  [[ "$(frontmatter_value "$skill" disable-model-invocation)" == "true" ]] || fail "$name" "disable-model-invocation is not true"
done

# Every backticked kebab-case name in a skill, the README, or CONTRIBUTING.md
# must be a skill.
for file in "$root"/src/*/SKILL.md "$root/README.md" "$root/CONTRIBUTING.md"; do
  [[ -f "$file" ]] || continue
  while IFS=: read -r line ref; do
    ref="${ref//\`/}"
    skill_exists "$ref" || is_branch_reference "$file" "$line" "$ref" ||
      fail "${file#"$root"/}:$line" "references unknown skill \`$ref\`"
  done < <(grep -onE '`[a-z0-9]+(-[a-z0-9]+)+`' "$file" || true)
done

# The README must link every skill, and the README and CONTRIBUTING.md must
# link each skill they mention to its generated file: by relative path for
# this repository's skills, and by URL for skills from the other skill roots. The script parses Markdown,
# so uv installs its dependencies.
if command -v uv >/dev/null; then
  uv run --quiet --script "$script_dir/check-doc-links.py" "$root" "${@:2}" || status=1
else
  fail "check-skills.sh" "uv is required to check documentation links; see CONTRIBUTING.md"
fi

if [[ "$(cd "$root" && pwd -P)" == "$script_root" ]]; then
  if ! python3 "$script_root/scripts/build-skills.py" --check; then
    status=1
  fi
  for skill in "$script_root"/plugin/skills/*/SKILL.md; do
    [[ -f "$skill" ]] || continue
    name="$(basename "$(dirname "$skill")")"
    [[ "$(frontmatter_value "$skill" name)" == "$name" ]] || fail "$skill" "frontmatter name does not match the directory"
    [[ "$(frontmatter_value "$skill" disable-model-invocation)" == "true" ]] || fail "$skill" "disable-model-invocation is not true"
  done
fi

# A skill count stated in the README, such as "has six skills", must match.
stated="$(grep -oiE 'has [a-z0-9]+ skills' "$root/README.md" | head -n 1 | awk '{print tolower($2)}' || true)"
if [[ -n "$stated" ]]; then
  words=(zero one two three four five six seven eight nine ten eleven twelve
    thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty)
  stated_number=""
  if [[ "$stated" =~ ^[0-9]+$ ]]; then
    stated_number="$stated"
  else
    for i in "${!words[@]}"; do
      [[ "${words[$i]}" == "$stated" ]] && stated_number="$i"
    done
  fi
  if [[ "$stated_number" != "$count" ]]; then
    fail "README.md" "says it has $stated skills, but the repository has $count"
  fi
fi

[[ $status -eq 0 ]] && echo "All skills passed."
exit $status
