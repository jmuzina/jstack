# jstack Administration

Help the user create, maintain, move, or troubleshoot skills. Work only on the
requested skills and preserve their intended behavior, invocation settings, and
supporting files unless the user asks to change them.

## Establish Scope

Understand the skills and their surroundings before changing anything:

- Identify the requested operation, skill names, and whether the skills are
  personal, project-specific, plugin-provided, or in a registered custom
  directory. Ask when the intended scope or behavior is unclear.
- Inspect the relevant `SKILL.md` files, supporting assets, repository
  instructions, and existing worktree changes before editing. Check for related
  skills and name collisions; avoid creating competing sources of truth.
- Consult the active agent runtime's documentation or help for skill
  discovery, metadata, and commands when needed. Do not assume a runtime
  supports an undocumented feature.

## Make Changes

These rules keep skills consistent, safe to share, and owned by the engineer:

- Name every skill maintained in this repository with an imperative verb
  followed by its primary object; append domain or workflow qualifiers after
  the object (for example, `review-change`, `advance-change-pr`, and
  `advance-change-<domain>-pr`). Keep the skill directory and frontmatter
  `name` identical, and update all references when renaming.
- Use a descriptive skill name and frontmatter that explains what the skill
  does and when it applies. Write focused, actionable instructions, with
  explicit inputs, boundaries, and verification where relevant. Avoid
  duplicating shared instructions; reference them and explain how to use them.
- Preserve existing invocation-control metadata and behavior when present.
  New skills in this repository should require explicit invocation unless the
  user requests automatic invocation and the target runtime supports it.
- When moving or renaming a skill, inspect its complete directory and relevant
  references, preserve supporting files and dependencies, and update paths and
  references. Check for conflicting destination files before moving anything.
  Distinguish an uncommitted removal from a change already recorded in Git.
- Preserve engineer ownership. Skills that implement, plan, or review work
  must leave product, design, and approval decisions with the engineer: ask
  for their approach before design work, report judgment calls made without
  asking, and identify what they should read personally. Do not weaken these
  safeguards without the user's explicit request. When a skill makes
  findings or claims that a change works, it states whether a run proved
  them, and it suggests related skills the engineer could invoke instead of
  running them itself.
- Keep every skill organization-neutral. Do not reference a specific
  organization's products, tools, repositories, or paths. Those belong in a
  separate extension repository that builds on jstack skills by name, so
  jstack stays usable for any project and safe to share.
- Respect source ownership: do not modify plugin or unrelated project skills,
  configuration, or other repositories unless the requested operation requires
  it. Do not delete, overwrite, publish, commit, or push without explicit user
  authorization. Treat a runtime's skill-removal command as potentially
  deleting a skill, not merely hiding it.

## Verify and Report

Check the result and report what was and was not verified:

- Check frontmatter, paths, references, and the behavior requested. Run
  `make build`, then `make test`, which runs `scripts/check-skills.sh` to test
  the rules above that can be checked mechanically; when a new rule can be
  checked that way, add it to the script rather than relying on prose. Use the runtime's documented skill-discovery
  mechanism when applicable; report name collisions, stale catalogs, or other
  limitations. Do not claim that a skill was behaviorally tested if only
  discovery or static checks were done.
- Summarize the changes, where the skills live, invocation behavior, validation,
  and any remaining action such as refreshing the runtime's skill catalog or
  committing changes.
