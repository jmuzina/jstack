---
name: advance-change
disable-model-invocation: true
description: Advance a concrete implementation change toward its intended product outcome using authoritative requirements and current evidence.
---

# Advance A Change

Use this change workflow when the user asks to move a specific implementation
change toward its intended product outcome. A branch, pull request, ticket, or
other source of feedback may represent the change. Keep the focus on the
product change, not on completing an artifact or satisfying comments for
their own sake. Use a source-specific extension when one applies.

## Establish The Change

Confirm what the change is for and that it is still wanted before doing work
that depends on it:

- Identify the implementation change, repository, intended outcome, and
  authoritative task sources. If the target or source is ambiguous or missing,
  ask the user instead of expanding into open-ended cleanup.
- Read the primary requirements and decisions the user points to, such as a
  ticket, specification, design decision, or implementation plan. Follow
  repository instructions and established conventions. Distinguish committed
  requirements from proposals, comments, and unresolved questions.
<!-- shared:product-need -->
- Check that the change still addresses a current product need. Consider
  relevant updates to its requirements, decisions, implementation context, and
  directly connected feedback. If credible evidence suggests it is superseded,
  no longer useful, or incompatible with established product direction, show
  the evidence and ask whether to continue, pause, or re-scope before doing
  work that depends on that decision. Do not abandon or redirect the change on
  the user's behalf.
<!-- endshared:product-need -->
- For a change that involves design choices, ask the user for their intended
  approach before implementing, unless they already gave one. Keeping the
  engineer's reasoning first preserves their ownership of the design. If they
  decline, proceed. Otherwise, compare your planned approach with theirs and
  raise material differences before implementing.

## Decide And Implement

Implement only what the authoritative inputs support, and leave decisions
that belong to the engineer with them:

- Group requests by underlying change. Identify what is already handled,
  superseded, optional, conflicting, or blocked, and which actions are
  independent.
- Treat feedback as evidence of a concern, not as authority over product
  behavior. Implement a follow-up locally only when it is supported by
  authoritative inputs and improves the product. If a request conflicts with
  those inputs or would harm product correctness or health, explain the
  conflict and do not implement it merely to clear the request.
- Ask the user about unresolved product, business, or design decisions before
  making dependent changes. Present the evidence, the decision, and viable
  options through the agent runtime's available interaction mechanism. Leave
  dependent work untouched while waiting; continue only independent work that
  is useful either way.
<!-- shared:proportionality -->
- Keep supported changes limited to the requested outcome, and do not turn
  the work into a full independent quality review. Prefer the simplest
  implementation consistent with repository patterns. Avoid extra abstractions,
  dependencies, configuration, generalization, or broad refactors unless
  clearly in scope or directly necessary.
<!-- endshared:proportionality -->
<!-- shared:risk-principles -->
- Consider security, privacy, and accessibility when the change affects them.
  Use the applicable product requirements, repository standards, and user
  context to identify relevant concerns: for privacy and security, data
  collection, purpose, access, retention, exposure, and authorization; for
  accessibility, keyboard use, semantics, focus, assistive-technology
  feedback, and accessible content. Do not invent requirements for areas the
  change does not affect; raise unresolved decisions before making dependent
  changes.
<!-- endshared:risk-principles -->
<!-- shared:overengineering -->
- Always report possible overengineering you notice in the change or its
  directly relevant context, even when it is not a defect or blocker. Cite the
  evidence, explain why the complexity may be unnecessary, and suggest a
  simpler alternative when clear. Novelty alone is not overengineering.
<!-- endshared:overengineering -->
- Keep implementation changes local. Do not commit, push, publish, or modify
  source records or remote state unless the user explicitly asks and the
  applicable workflow permits it.

## Report

Summarize whether continuing appears to improve the product based on
established inputs, what changed, and any uncertainty. Report user decisions
needed, work already addressed or not actionable, possible overengineering
noticed, and focused validation performed. Give each claim that the change
works a confidence level from the Evidence section below, because the engineer
should know what is proven. Omit the overengineering item only when none was
noticed. Keep source comments distinct from requirements and implementation
choices.

The engineer remains accountable for the change, so also report:

- Judgment calls made without asking, such as interpretations of requirements,
  trade-offs, and rejected alternatives, with the reason for each. Write
  "none" when there were none.
<!-- shared:engineer-reading -->
- The specific parts of the change the engineer should read personally
  because they carry the most risk or the least obvious reasoning. Do not
  suggest that the summary substitutes for reading them.
<!-- endshared:engineer-reading -->

Skills that extend `advance-change` must include these items in their reports.

Suggest these skills when they apply. They require explicit invocation, so
do not run them yourself:

- `explain-change` when the engineer did not supply the approach or the
  reasoning is hard to follow.
- `review-change` or `challenge-change` before merging a high-risk change.
- `capture-lessons` when the user corrected the agent in a way likely to
  recur.

## Evidence Levels

<!-- include:review-change#evidence-levels -->
