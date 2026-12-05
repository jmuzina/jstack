---
name: advance-change-pr
disable-model-invocation: true
description: Advance a pull request's implementation based on review comments and authoritative product requirements.
---

# Advance A Change Through A PR

This is the PR-specific extension of the `advance-change` skill. Read and
follow that skill, and the parts of `review-change` cited below, in addition
to these steps. If either is unavailable, do not silently skip its guidance;
report the problem.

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

- Read the PR's discussion as the Existing PR Discussion section of
  `review-change` describes. Group comments by underlying action, linking
  each thread and identifying its request, question, or suggestion.
- When applying the product-need check from Establish The Change in
  `advance-change`, look at relevant recent changes on the PR's base or
  upstream branches, its comments, and directly related PRs, including the
  descriptions and discussion of PRs that reference this PR, its branch, or
  upstream or dependent work. Unrelated upstream activity is not a reason to
  block it.
- Beyond the limits in `advance-change`, do not post or reply to comments,
  resolve threads, submit a review, or change the PR's status or target.
  Make supported changes locally on the PR head branch only.

## Report

Add to the report `advance-change` requires: the PR and its head branch, and
for each follow-up the threads it answers and whether it was implemented,
needs a user decision, was already addressed, or is not actionable.
