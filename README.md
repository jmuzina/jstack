# jstack

jstack is my set of agent skills for advancing and reviewing changes, such as
code, documentation, or configuration in a branch or pull request. The
skills check each change against its requirements and current product
direction, and leave product, design, and approval decisions with the
engineer. It is inspired by Lauren Tan's
[pstack](https://github.com/cursor/plugins/tree/main/pstack).

## Skills

jstack has three skills, each invoked explicitly:

- `advance-change`: implement a change against its requirements and product direction.
- `advance-change-pr`: apply `advance-change` to a pull request and its review discussion.
- `review-change`: review a pull request, branch, or commit without changing it.

## Safeguards

Every skill follows these rules, because the engineer is accountable for what
merges and should be able to explain it without the agent:

- Ask for the engineer's approach before design work.
- Report judgment calls the agent made without asking, and the parts of the
  change the engineer should read personally.
- Surface work that is superseded or conflicts with product direction instead
  of finishing it.
- Report possible overengineering.
- Never commit, push, post comments, or change other remote state without
  explicit permission.

## Install

Clone this repository and install the skills from the checkout, so pulling
updates them without reinstalling.

### GitHub Copilot CLI

Register the checkout as a skill directory:

```bash
copilot skill add <path-to-jstack>
```

After pulling changes, run `/skills reload` in active sessions.

### Claude Code

Claude Code has no setting for extra skill directories, but it loads personal
skills from `~/.claude/skills/<name>/` and follows symlinked skill folders.
Link each skill to its checkout:

```bash
mkdir -p ~/.claude/skills
for skill in <path-to-jstack>/*/; do
  ln -sfn "${skill%/}" ~/.claude/skills/"$(basename "$skill")"
done
```

Use absolute paths. Claude Code picks up edits and pulls within a session. Run
the loop again after a pull adds a skill, and delete the link when a skill is
removed.

## Extend

Put organization- or product-specific skills in a separate repository so
jstack stays usable for any project. An extension names the jstack skill it
builds on and reports a problem if that skill is unavailable. Install it
alongside jstack and keep skill names unique across both.

## Contribute

[AGENTS.md](AGENTS.md) covers skill naming and the rules for maintaining
jstack.
