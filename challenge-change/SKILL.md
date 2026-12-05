---
name: challenge-change
disable-model-invocation: true
description: Have independent reviewers try to break a pull request, branch, or commit, and report only findings a run proves. Changes nothing.
---

# Challenge A Change

A reviewer that shares the author's context tends to share its blind spots.
This skill gives a change to independent reviewers whose only goal is to break
it, and reports only what they can prove. Use it for high-risk or
agent-written changes, in addition to `review-change` and human review, not
instead of them.

## Establish Scope

Point the challengers at the right change and the engineer's real concerns:

- Identify the change, its head, and its comparison base as `review-change`
  does. Ask when the base or scope is unclear.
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
  scratch directory. Never run against the user's worktree, shared
  environments, or remote state.
- Keep a finding only if its run shows the failure. List unproven suspicions
  separately, with the run that would settle each one.

## Boundaries

Report only. Do not fix findings, edit the reviewed work, commit, push, post
comments, or change remote state. Remove temporary worktrees and files when
done.

## Report

Report the scope, the angles and models used, and any runtime limitations. For
each proven finding, give the file and line, the run and its output, the
impact, and a concise recommendation, in priority order. Then list the
unproven suspicions and the angles that found nothing. Finding nothing does not
prove the change is correct, so say what the challenge did not cover.

End with the parts of the change the engineer should read personally and the
questions they should be able to answer before approving, as `review-change`
requires.
