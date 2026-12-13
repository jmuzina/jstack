# jstack

jstack is my set of agent skills for advancing and reviewing changes, such as
code, documentation, or configuration in a branch or pull request. The skills
check each change against its requirements and current product direction, and
leave product, design, and approval decisions with the engineer. It builds on
ideas from Lauren Tan's
[pstack](https://github.com/cursor/plugins/tree/main/pstack); see
[Credits](#credits).

## Skills

jstack has eight skills, each invoked explicitly. Each link opens the generated
skill, which contains the shared rules it runs with; edit its source instead,
as [CONTRIBUTING.md](CONTRIBUTING.md) describes.

- [`advance-change`](plugin/skills/advance-change/SKILL.md): implement a change against its requirements and product direction.
- [`advance-change-pr`](plugin/skills/advance-change-pr/SKILL.md): apply [`advance-change`](plugin/skills/advance-change/SKILL.md) to a pull request and its review discussion.
- [`review-change`](plugin/skills/review-change/SKILL.md): review a pull request, branch, or commit without changing it, rating each finding by its evidence.
- [`challenge-change`](plugin/skills/challenge-change/SKILL.md): give a change to reviewers who lack the author's context, and report a failure only when a reproduction demonstrates it.
- [`explain-change`](plugin/skills/explain-change/SKILL.md): explain a change's intent, workings, rationale, and risks so the engineer can defend it unaided.
- [`capture-lessons`](plugin/skills/capture-lessons/SKILL.md): turn corrections from a session into proposed skill edits or checks, applied only with approval.
- [`challenge-premise`](plugin/skills/challenge-premise/SKILL.md): when an approach to a problem fails in two different ways, question the problem and the approach instead of trying another variation.
- [`lead-reader`](plugin/skills/lead-reader/SKILL.md): write, revise, or check anything a person will read so it leads them along one thread to its strongest idea.

## Safeguards

The skills follow these rules where they apply, because the engineer is
accountable for what merges and should be able to explain it without the
agent:

- Ask for the engineer's approach before design work.
- Report judgment calls the agent made without asking, and the parts of the
  change the engineer should read personally.
- Surface work that is superseded or conflicts with product direction instead
  of finishing it.
- Present options for the next step with their pros, cons, implications, and
  assumptions; invite the engineer to challenge them or propose their own, and
  assess those against the same criteria.
- Follow a laziness protocol: solve the stated problem in the cheapest way
  that fully solves it, meaning the fewest new concepts, the closest fit to
  the product, and the fewest unvalidated assumptions, never lower quality.
  Report possible overengineering against it, and shortcuts that only defer
  cost.
- When an approach fails in two different ways, question the problem and
  the approach instead of distorting the goal until an attempt succeeds.
- Write for the reader: lead them along one thread to the strongest idea,
  and cut what does not lead.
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

## Extend and Contribute

[CONTRIBUTING.md](CONTRIBUTING.md) explains how to extend jstack with
organization- or product-specific skills and how to change jstack itself.

## Credits

jstack builds on Lauren Tan's
[pstack](https://github.com/cursor/plugins/tree/main/pstack) and differs from
it on one deliberate point. pstack keeps agents moving and lets the human
correct course afterward; jstack keeps design and approval decisions with the
engineer, because the engineer is accountable for what merges. These jstack
skills build directly on pstack skills:

- [`challenge-change`](plugin/skills/challenge-change/SKILL.md) builds on
  [`interrogate`][interrogate], which sets adversarial reviewers on a change
  and keeps only what they prove.
- [`capture-lessons`](plugin/skills/capture-lessons/SKILL.md) builds on
  [`reflect`][reflect], which turns session lessons into skill edits, and
  [`correct`][correct], which prefers checks over written rules.
- [`explain-change`](plugin/skills/explain-change/SKILL.md) builds on [`teach`][teach],
  which explains work so a person understands it.

[interrogate]: https://github.com/cursor/plugins/tree/a0ddd1a6e4d568ff68fd6a7c3612192808f19c8e/pstack/skills/interrogate
[reflect]: https://github.com/cursor/plugins/tree/a0ddd1a6e4d568ff68fd6a7c3612192808f19c8e/pstack/skills/reflect
[correct]: https://github.com/cursor/plugins/tree/a0ddd1a6e4d568ff68fd6a7c3612192808f19c8e/pstack/skills/correct
[teach]: https://github.com/cursor/plugins/tree/a0ddd1a6e4d568ff68fd6a7c3612192808f19c8e/pstack/skills/teach
