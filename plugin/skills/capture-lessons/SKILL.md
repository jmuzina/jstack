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

Write from the reader's side, so they can follow each step and want to:

- Start from the reader's mind. At each point, ask what they know, what they
  are wondering, and what they can take in next. Lead them on purpose, and
  welcome them in rather than test them.
- Keep one thread. Each sentence follows visibly from the ones before it, so
  the reader never wonders why they are being told something.
- Reach the strongest idea early. Order by the argument, not by when the work
  happened or when the evidence turned up, and state the core idea as soon as
  the reader has what they need to understand it.
- Choose the form that carries each step best, whether a sentence, a table, a
  code sample, a citation, or a demo, and use only that one.
- Move detours off the thread. Setup, tool instructions, edge cases, and
  caveats earn a place on it, or shrink to a sentence, move into a collapsed
  section, or move into the tool itself. Cut a side finding that does not
  serve the thread, even a true one.
- Make the subtext intentional. Link text, headings, names, and what is shown
  at all tell the reader what matters. Let link text name what the source is
  to the reader, such as "as seen in Safari" with the link on "Safari", then
  say what the source shows and why it matters here. Do not make file names,
  paths, or internal structure the visible text unless the reader needs them.
- Cut what does not lead: restated points, hedges that belong in a note, and
  mechanics the reader does not need yet.

When a skill, a template, or the work's form fixes what a piece must contain
or its order, such as a report's required items, keep it and apply these
principles within it.

When the thread keeps breaking, whether you are drafting or checking, stop
patching transitions and question the premise, as `challenge-premise`
describes. The signals are breaks in two different places, or a fix that
holds only by writing around the point. Go a level up: from the sentences to
the flow and the structural argument, then to whether the evidence is strong
enough to carry it, then to whether the piece or passage is worth writing at
all. A thread that will not hold often means the argument is not yet sound,
not that the prose is weak. Restructuring the argument, changing its point,
or cutting the piece is the engineer's decision: present it as options with
the evidence.
