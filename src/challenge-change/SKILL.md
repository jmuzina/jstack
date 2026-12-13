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

<!-- include:review-change#scope -->

## Shared Evidence

<!-- include:review-change#evidence-levels -->
<!-- include:review-change#evidence-validation -->

## Shared Boundaries

<!-- include:review-change#boundaries -->

## Shared Writing Guidance

<!-- include:lead-reader#reader-writing -->

## Shared Report Ending

<!-- include:review-change#report-ending -->
