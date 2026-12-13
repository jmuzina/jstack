---
name: capture-lessons
disable-model-invocation: true
description: Turn durable corrections from a session into proposed edits to skills, instructions, or checks, and apply them only after the user approves.
---

# Capture Lessons

When the user corrects an agent, the correction is usually lost when the
session ends, and the same mistake recurs. This skill finds corrections worth
keeping and proposes where to record them. Use it at the end of a session or
after a correction the user expects to repeat.

## Find Lessons

Look for corrections that would prevent the same mistake in future work:

- Read the session for points where the user corrected the agent, rejected an
  action, restated a preference, or where a mistake cost time.
- Keep only lessons likely to recur in other work. Drop one-off task details,
  facts that are cheap to rediscover, and anything sensitive or personal.
- For each lesson, quote the evidence from the session.

## Choose Where Each Lesson Goes

Prefer structure over prose, because a check cannot be skipped and an
instruction can. In order of preference:

1. A check, such as a script, linter rule, or test, when the lesson can be
   tested mechanically.
2. An edit to the skill, instructions file, or documentation that governed
   the work. Prefer tightening an existing rule to adding a new one.
3. A note in the session report only, when no durable home fits.

Respect source ownership. Propose edits only to files the user maintains, and
put organization-specific lessons in the matching extension repository, not in
an organization-neutral one.

## Propose And Apply

Present the lessons in three groups: proposed, with the target file and exact
edit; rejected, with the reason; and deferred, for lessons that need more
evidence. Mark any lesson you inferred rather than heard from the user, so
they can judge it. Write the proposals as the shared writing guidance
below describes. Wait for the user's approval. Apply only the approved
edits, then run the repository's checks for the changed files. Do not commit
or push unless the user asks.

## Shared Writing Guidance

<!-- include:lead-reader#reader-writing -->
