# jstack

jstack is my set of agent skills for advancing and reviewing changes, such as
code, documentation, or configuration in a branch or pull request. The skills
check each change against its requirements and current product direction, and
leave product, design, and approval decisions with the engineer. It builds on
ideas from Lauren Tan's
[pstack](https://github.com/cursor/plugins/tree/main/pstack); see
[Credits](#credits).

## Skills

jstack has six skills, each invoked explicitly:

- `advance-change`: implement a change against its requirements and product direction.
- `advance-change-pr`: apply `advance-change` to a pull request and its review discussion.
- `review-change`: review a pull request, branch, or commit without changing it, rating each finding by its evidence.
- `challenge-change`: give a change to reviewers who lack the author's context, and report a failure only when a reproduction demonstrates it.
- `explain-change`: explain a change's intent, workings, rationale, and risks so the engineer can defend it unaided.
- `capture-lessons`: turn corrections from a session into proposed skill edits or checks, applied only with approval.

## Safeguards

The skills follow these rules where they apply, because the engineer is
accountable for what merges and should be able to explain it without the
agent:

- Ask for the engineer's approach before design work.
- Report judgment calls the agent made without asking, and the parts of the
  change the engineer should read personally.
- Surface work that is superseded or conflicts with product direction instead
  of finishing it.
- Report possible overengineering.
- Say whether each claim or finding was proven by a run or rests on reading.
- Never commit, push, post comments, or change other remote state without
  explicit permission.

## Install

The installed skills are generated from the source skills in this repository.
They include the shared rules they need, so no skill has to load another at
runtime. All skills still require explicit invocation.

### GitHub Copilot CLI

Clone this repository, then register the generated skill directory:

```bash
copilot skill add <path-to-jstack>/plugin/skills
```

After pulling changes, run `/skills reload` in active sessions. If the
checkout root was registered previously, disable or remove that registration
using Copilot's documented controls after confirming they will not delete the
checkout, to avoid duplicate skill names.

### Claude Code

Register the jstack marketplace and install its plugin:

```bash
claude plugin marketplace add jmuzina/jstack
claude plugin install jstack@jstack-marketplace
```

Invoke a skill using its plugin-qualified name, for example
`/jstack:advance-change`. Update it with
`claude plugin update jstack@jstack-marketplace` and reload plugins in an
active session. Marketplace installs use the published repository, not local
uncommitted changes. To test a checkout instead, start Claude Code with
`claude --plugin-dir <path-to-jstack>/plugin`.

If you installed the old personal-skill symlinks, remove only those links after
confirming their targets; otherwise both copies can be discovered. Do not
remove their target directories.

## Extend

Put organization- or product-specific skills in a separate repository so
jstack stays usable for any project. An extension that depends on shared rules
must include them in its installed skill, rather than loading another skill at
runtime. Its build must use the jstack source as the authority and fail when
generated copies are stale. Keep skill names unique across both repositories.

An extension can use the jstack builder to copy marked rules or an entire
skill into its own generated tree:

```bash
python3 <path-to-jstack>/scripts/build-skills.py \
  --root <path-to-extension> --dependency-root <path-to-jstack>
python3 <path-to-jstack>/scripts/build-skills.py \
  --root <path-to-extension> --dependency-root <path-to-jstack> --check
```

In an extension's source skill, write an include comment such as
`<!-- include:review-change#evidence-levels -->` for a marked section, or
`<!-- include:advance-change -->` for a whole skill. Install the generated
extension skills alongside the generated jstack skills. Its CI must provide
the intended jstack checkout and run the check against it; copying files
manually would let the rules drift.

## Contribute

[AGENTS.md](AGENTS.md) covers skill naming and the rules for maintaining
jstack. Edit the source skills in the top-level skill directories, then run
`make build` to regenerate the shared runtime tree under `plugin/skills`. The `include` and `shared` comments identify rules to copy;
do not edit the generated files directly. The builder fails on missing,
duplicate, or cyclic includes and broken local links.

Run `make test` before committing. It runs `scripts/check-skills.sh`, which
checks generated files, frontmatter, names, invocation settings, and README
listings, and the builder's own tests. CI runs the same target.

## Credits

jstack builds on Lauren Tan's
[pstack](https://github.com/cursor/plugins/tree/main/pstack) and differs from
it on one deliberate point. pstack keeps agents moving and lets the human
correct course afterward; jstack keeps design and approval decisions with the
engineer, because the engineer is accountable for what merges. These jstack
skills build directly on pstack skills:

- `challenge-change` builds on `interrogate`, which sets adversarial
  reviewers on a change and keeps only what they prove.
- `capture-lessons` builds on `reflect`, which turns session lessons into
  skill edits, and `correct`, which prefers checks over written rules.
- `explain-change` builds on `teach`, which explains work so a person
  understands it.
