---
name: challenge-change
disable-model-invocation: true
description: Give a pull request, branch, or commit to reviewers who lack the author's context, and report a failure only when a reproduction demonstrates it. Read-only.
---

# Challenge A Change

A reviewer that shares the author's context tends to share its blind spots.
This skill hands a change to reviewers who lack that context and asks each to
find a way it fails, reporting a failure only when a reproduction demonstrates
it. Use it for high-risk or agent-written changes, in addition to
`review-change` and human review, not instead of them.

## Establish Scope

Point the challengers at the right change and the engineer's real concerns:

- Identify the change, its head, and its comparison base using the shared
  scope guidance below. Ask when the base or scope is unclear.
- Read the task sources and acceptance criteria so challengers attack the
  intended behavior, not invented requirements.
- Ask the engineer which areas worry them most. Their concerns direct the
  challengers first.

## Challenge

Run the reviewers so that each judges the change independently and backs its
findings with a run:

- Start several independent reviewers, such as subagents, each with a
  distinct angle: correctness at boundaries, failure and recovery, security
  and data exposure, concurrency and ordering, compatibility, and the
  engineer's stated concerns. Pick only the angles this change touches.
- Use different models for reviewers when the runtime supports it, because
  different models miss different things. If the runtime supports only one
  reviewer or model, say so and run the angles in sequence.
- Give each reviewer the diff, the task sources, and its angle, but not the
  author's reasoning or earlier review conclusions, so it judges the change
  fresh.
- Each reviewer must try to prove its finding with a targeted run, such as a
  reproduction script or a failing test, in its own temporary worktree or
  scratch directory, following the shared Evidence guidance below.
- Keep a finding only if its run shows the failure. List unproven suspicions
  separately, with the run that would settle each one.

## Boundaries

Report only, within the shared boundaries below, and do not fix findings.
Remove temporary worktrees and files when done.

## Report

Report the scope, the angles and models used, and any runtime limitations. For
each proven finding, give the file and line, the run and its output, the
impact, and a concise recommendation, in priority order. Then list the
unproven suspicions and the angles that found nothing. Finding nothing does not
prove the change is correct, so say what the challenge did not cover.

End with the shared report ending below. Write the report as the shared
writing guidance below describes.

## Shared Scope

- Accept a PR number or URL, a branch, or a commit SHA, and identify the
  repository and exact head. Use the PR base or a base the user supplies, and
  find the merge base. Do not assume the default branch is the base of a
  stacked change. Ask when the base or scope is unclear.
- Review the committed diff from the merge base to the head, not unrelated
  worktree changes. Separate changes already in the base, including stacked
  dependencies, from the changes under review. Explain any refs or files that
  are unavailable.
- Get the task and its acceptance criteria from the spec, ticket, linked
  documents, or PR description, reading primary sources rather than
  summaries. Read sources in other branches or repositories when the user
  points to them. Ask for missing or inaccessible context; if it cannot be
  obtained, limit the task assessment instead of guessing.

## Shared Evidence

- Stated: a source, comment, or summary claims it, but nothing was checked.
- Cited: specific lines or sources show the problem.
- Reasoned: the code path was traced, showing how the failure occurs or why
  it cannot.
- Proven: a run, such as a reproduction script or a failing test, showed it.
Prove each finding that would block the change when a targeted run is cheap
and safe. Run it in a temporary worktree with a detached checkout, or in a
scratch directory, never against the user's worktree, shared environments, or
remote state, and remove it when done. When proof is not practical, keep the
lower level and say what run would settle it.

A targeted run is not a rerun of CI. When the repository's CI covers linting,
formatting, building, or tests, inspect its results instead of running them
locally. Run them locally only when CI does not cover them, its results are
unavailable and verification is needed, or the user asks.

## Shared Boundaries

Report in the conversation only. Do not modify the reviewed work, commit,
push, post or reply to comments, submit reviews, resolve threads, or change
other remote state. Read-only Git and GitHub operations are allowed. Do not
switch branches or disturb the user's worktree. Skills that build on this one
keep these boundaries.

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

## Shared Report Ending

End with the parts of the change the engineer should read personally and a few
questions they should be able to answer unaided before approving, such as why
an approach was chosen or how a risky path fails. These keep the engineer's
understanding, not the review summary, as the basis for approval. If the
engineer could not answer them, suggest invoking `explain-change`. Skills that
build on this one must include these items in their reports.
