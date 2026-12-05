#!/usr/bin/env bash
# Check that every skill in a skill repository follows the AGENTS.md rules
# that can be tested mechanically.
# Usage: check-skills.sh [repository-root [other-skill-root...]]
# Skill names that skills or the README cite in backticks must exist in the
# repository or in one of the other skill roots, such as the jstack checkout
# an extension builds on.
set -euo pipefail

root="${1:-$(cd "$(dirname "$0")/.." && pwd)}"
skill_roots=("$root" "${@:2}")
status=0
count=0

fail() {
  echo "$1: $2" >&2
  status=1
}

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
    [[ -f "$skill_root/$1/SKILL.md" ]] && return 0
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

is_unlinked_reference() {
  # Succeed when a backticked mention of the skill on the line is not the text
  # of a Markdown link, such as [`name`](path) or [`name`][label].
  awk -v target="$2" -v ref="$3" '
    NR == target {
      token = "`" ref "`"
      from = 1
      while ((pos = index(substr($0, from), token))) {
        start = from + pos - 1
        after = substr($0, start + length(token), 2)
        if (start == 1 || substr($0, start - 1, 1) != "[" ||
            (after != "](" && after != "]["))
          found = 1
        from = start + length(token)
      }
      exit
    }
    END { exit !found }
  ' "$1"
}

for dir in "$root"/*/; do
  name="$(basename "$dir")"
  [[ "$name" == scripts || "$name" == plugin ]] && continue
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
  grep -q "\`$name\`" "$root/README.md" || fail "$name" "not listed in README.md"
done

# Every backticked kebab-case name in a skill, the README, or CONTRIBUTING.md
# must be a skill, and the README and CONTRIBUTING.md must link each one.
for file in "$root"/*/SKILL.md "$root/README.md" "$root/CONTRIBUTING.md"; do
  [[ -f "$file" ]] || continue
  while IFS=: read -r line ref; do
    ref="${ref//\`/}"
    if skill_exists "$ref"; then
      # Readers of the documentation should reach each skill it mentions.
      if [[ "$file" != */SKILL.md ]] && is_unlinked_reference "$file" "$line" "$ref"; then
        fail "${file#"$root"/}:$line" "mentions skill \`$ref\` without linking to it"
      fi
    else
      is_branch_reference "$file" "$line" "$ref" ||
        fail "${file#"$root"/}:$line" "references unknown skill \`$ref\`"
    fi
  done < <(grep -onE '`[a-z0-9]+(-[a-z0-9]+)+`' "$file" || true)
done

# The README and CONTRIBUTING.md must link each skill's generated copy, because
# a source skill's include comments leave its shared sections empty. A missing
# generated copy means the skills were not built.
for file in "$root/README.md" "$root/CONTRIBUTING.md"; do
  [[ -f "$file" ]] || continue
  while IFS=: read -r line target; do
    target="${target##*[(: ]}"
    target="${target#./}"
    ref="${target%/SKILL.md}"
    ref="${ref##*/}"
    if [[ "$target" != "plugin/skills/$ref/SKILL.md" ]]; then
      fail "${file#"$root"/}:$line" "links source skill \`$ref\`; link plugin/skills/$ref/SKILL.md"
    elif [[ ! -f "$root/$target" ]]; then
      fail "${file#"$root"/}:$line" "links $target, which does not exist; run the build"
    fi
  done < <(grep -onE '(\]\(|\]: )(\./)?(plugin/skills/)?[a-z0-9]+(-[a-z0-9]+)+/SKILL\.md' "$file" || true)
done

script_root="$(cd "$(dirname "$0")/.." && pwd)"
if [[ "$(cd "$root" && pwd)" == "$script_root" ]]; then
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
