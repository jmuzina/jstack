---
name: advance-change-pr
disable-model-invocation: true
description: Advance a pull request's implementation based on review comments and authoritative product requirements.
---

# Advance A Change Through A PR

Use this workflow to act on what an open pull request currently needs, based
on its context, review comments, and requirements. It prepares local changes
on the PR head for the engineer to iterate on; it does not push them or update
the PR.

This PR-specific workflow includes the shared change and PR discussion
guidance below. Follow it in addition to the PR-specific steps.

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

Read the discussion and related work as evidence, and bound the investigation
to what connects to this PR:

- Read the PR's discussion as the shared discussion guidance below describes.
  Group comments by underlying action, linking each thread and identifying its
  request, question, or suggestion.
- When applying the shared product-need check, look at relevant recent changes
  on the PR's base or upstream branches, its comments, and directly related
  PRs, including the descriptions and discussion of PRs that reference this
  PR, its branch, or upstream or dependent work. Unrelated upstream activity
  is not a reason to block it.
- Beyond the limits in the shared change guidance, do not post or reply to
  comments, resolve threads, submit a review, or change the PR's status or
  target. Make supported changes locally on the PR head branch only.

## Report

Add these items to the report that the shared change guidance requires: the PR
and its head branch, and for each follow-up the threads it answers and whether
it was implemented, needs a user decision, was already addressed, or is not
actionable.

## Shared PR Discussion Guidance

<!-- include:review-change#pr-discussion -->

## Shared Change Guidance

<!-- include:advance-change -->
