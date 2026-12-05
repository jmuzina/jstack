#!/usr/bin/env bash
# Check that every skill in a skill repository follows the AGENTS.md rules
# that can be tested mechanically. Usage: check-skills.sh [repository-root]
set -euo pipefail

root="${1:-$(cd "$(dirname "$0")/.." && pwd)}"
status=0

fail() {
  echo "$1: $2" >&2
  status=1
}

frontmatter_value() {
  # Print the value of a key from the frontmatter block at the top of a file.
  awk -v key="$2" '
    NR == 1 && $0 != "---" { exit }
    NR > 1 && $0 == "---" { exit }
    NR > 1 && index($0, key ":") == 1 {
      sub("^" key ":[[:space:]]*", ""); print; exit
    }
  ' "$1"
}

for dir in "$root"/*/; do
  name="$(basename "$dir")"
  [[ "$name" == scripts ]] && continue
  skill="$dir/SKILL.md"
  if [[ ! -f "$skill" ]]; then
    fail "$name" "missing SKILL.md"
    continue
  fi
  [[ "$(head -n 1 "$skill")" == "---" ]] || fail "$name" "SKILL.md does not start with frontmatter"
  [[ "$(frontmatter_value "$skill" name)" == "$name" ]] || fail "$name" "frontmatter name does not match the directory"
  [[ -n "$(frontmatter_value "$skill" description)" ]] || fail "$name" "frontmatter description is missing"
  [[ "$(frontmatter_value "$skill" disable-model-invocation)" == "true" ]] || fail "$name" "disable-model-invocation is not true"
  grep -q "\`$name\`" "$root/README.md" || fail "$name" "not listed in README.md"
done

[[ $status -eq 0 ]] && echo "All skills passed."
exit $status
