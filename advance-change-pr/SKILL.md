---
name: advance-change-pr
disable-model-invocation: true
description: Advance a pull request's implementation based on review comments and authoritative product requirements.
---

# Advance A Change Through A PR

This is the PR-specific extension of the `advance-change` skill. Read and
follow that skill in addition to the steps below. If it is unavailable, do not
silently skip its guidance; report the problem.

## Establish The PR

Confirm the PR and its head before editing, so changes land on the right
branch without disturbing other work:

- Accept a PR number or URL, or a branch name that identifies the PR. Confirm
  the repository and exact head branch. If the branch maps to multiple PRs or
  no PR can be identified, ask which PR to use.
- Read the PR title, description, head and base, and relevant diff. Use them
  to understand the intended change and whether feedback is already addressed.
- Do not switch branches or disturb the user's worktree. Before editing,
  verify the checked-out branch is the PR head and inspect existing worktree
  changes in files relevant to the follow-ups. If the branch is not the PR
  head, or existing changes could be overwritten or mixed with the fix, ask
  how to proceed instead of changing branches or files.

## Interpret PR Feedback And Context

Read the discussion and related work as evidence, and bound the
investigation to what connects to this PR:

- Read the PR's review threads and general conversation. Include every reply
  in relevant threads, check whether each thread is unresolved, resolved, or
  outdated, and use pagination as needed. Group comments by underlying
  action, linking each thread and identifying its request, question, or
  suggestion. If discussion or status cannot be retrieved, state that
  limitation.
- Compare the PR's purpose and approach with relevant recent changes on its
  base or upstream branches, comments in the PR, and directly related PRs.
  Inspect related PR descriptions and discussions when they reference this
  PR, its branch, or upstream/dependent work. Check whether newer work or clear
  product direction has superseded the PR, made its approach untenable, or
  changed the need it addresses. Keep this investigation limited to evidence
  connected to the PR; unrelated upstream activity is not a reason to block it.
- If credible evidence materially calls the PR's value, approach, or continued
  relevance into question, surface it and ask the user whether the PR should
  move forward before implementing dependent changes. Do not silently abandon,
  retarget, or change the PR's status.
- Do not post or reply to comments, resolve threads, submit a review, commit,
  or push. Make supported code changes locally on the PR head branch only.
- Do not perform a full independent quality review. Keep investigation and
  implementation bounded to the requested change and relevant evidence.

## Report

Include the PR and branch, relevant task sources, and whether the available
evidence supports continuing. Report clear follow-ups implemented with their
thread context, user decisions needed, items already addressed or not
actionable, possible overengineering noticed, and focused validation results.
