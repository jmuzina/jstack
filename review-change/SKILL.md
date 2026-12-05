---
name: review-change
disable-model-invocation: true
description: Review a pull request, branch, or commit against its task, current product direction, feasibility, and repository standards. Report findings locally without changing the reviewed work.
---

# Review A Change

Review the change as a teammate, focusing on whether it improves the product
in line with established inputs and on consequential risks. Use the
product-fit, source-grounding, and proportionality principles in
the `advance-change` skill as review criteria only; this skill is read-only and
does not inherit its implementation steps. Report results in the conversation
only. Do not post comments or reviews, resolve threads, change GitHub state,
push, commit, or modify the reviewed code. Read-only GitHub and Git operations
are allowed. Follow the repository's instructions and use its existing review
skills or guidance when applicable.

## Establish Scope

Pin down exactly what is under review and what it should achieve, so findings
apply to the right diff and requirements:

- Accept a PR number, branch, or commit SHA and identify the repository and exact head. For a PR, read its description, head, and base. Determine the comparison base and merge base; use the PR base or an explicitly supplied base when available. Do not assume the default branch is the right base for stacked changes. If the intended base or review scope is unclear, ask before proceeding.
- Review the committed diff from the merge base to the specified head, not unrelated worktree changes. Identify stacked dependencies and distinguish changes already present in the base from changes under review. Do not switch branches or disturb the user's worktree. If required refs or files are unavailable, explain the limitation.
- Obtain the task and its acceptance criteria from the user's spec, ticket, linked documents, or PR description. Read the primary sources, not just summaries; ask the user for missing or inaccessible context. If it cannot be obtained, explicitly limit the task-completion assessment rather than guessing. Identify relevant specifications or artifacts in other branches or repositories when the user points to them, without disrupting existing worktrees.

## Review

Judge the change against its task, the product, and its risks:

- Understand the task and surrounding design before judging the implementation. For each acceptance criterion, trace evidence through the implementation and relevant tests; identify unmet, partially met, or unverifiable requirements and out-of-scope changes. Do not treat a test's existence as proof that the behavior works.
- Read the full diff and enough surrounding code, callers, tests, and existing patterns to verify behavior. Apply repository instructions, standards, conventions, and idiomatic practices for the languages and stack. Distinguish an actual conflict with a standard from a gap or ambiguity in the standard.
- Assess product fit and continued relevance against the authoritative task sources and current product direction, not just whether the PR satisfies reviewer comments or its original ticket. Consider directly relevant updates to specifications, decisions, dependencies, base/upstream branches, or related PR discussions. If credible evidence suggests the change is no longer needed, has been superseded, or conflicts with established direction, report the evidence and whether the PR should pause or be re-scoped. Do not infer direction from unrelated activity.
- Assess feasibility against the current architecture, dependencies, constraints, and established patterns. Ground concerns in concrete evidence; distinguish a blocking incompatibility from a trade-off, preference, or speculative future need. If product direction or feasibility depends on an unresolved decision, ask the user or state the uncertainty rather than inventing a requirement.
- Scrutinize the areas with the greatest risk for this change, such as data integrity, authorization, concurrency, failures, compatibility, migrations, and integration boundaries where relevant. Check edge cases and test gaps. If repository CI runs the relevant checks, do not run linting, formatting, building, tests, or similar checks locally; say local execution is unnecessary and inspect/report CI results when available. Run checks locally only when CI does not cover them, CI results are unavailable and verification is needed, or the user asks.
- Consider security, privacy, and accessibility risks relevant to the changed behavior. For privacy, examine data flows, collection, purpose, access, retention, and exposure where applicable. For accessibility, examine the affected interaction and content, including keyboard use, semantics, focus, and assistive-technology feedback where relevant. Ground findings in applicable requirements or standards, distinguish confirmed failures from gaps or recommendations, and do not invent requirements for areas the change does not affect.
- Identify new abstractions, dependencies, patterns, or behavioral contracts that represent a meaningful departure from existing practice and may warrant team agreement. Explain the trade-off and alternatives without labeling every deviation a defect or assuming that future work is already required.
- Assess whether the implementation's complexity is proportionate to the stated task and acceptance criteria. Do not equate novelty with overengineering, and do not recommend extra abstractions, dependencies, configuration, generalization, or broad refactors unless the task clearly requires them. Always report possible overengineering you notice, even when it is not an actionable defect: cite the implementation and task context, explain why the complexity may be unnecessary, and suggest a simpler alternative when clear.
- Identify opportunities to document the rationale for new conventions or solutions to previously undocumented problems, especially when future contributors will need that context. Distinguish documentation gaps from decisions that still need team agreement.
- Assess clarity, maintainability, and useful strengths.

## Evidence

A finding is only as strong as its evidence, and the engineer needs to know
which findings to verify before acting on them. Rate each finding with one of
these confidence levels:

- Stated: a source, comment, or summary claims it, but nothing was checked.
- Cited: specific lines or sources show the problem.
- Reasoned: the code path was traced, showing how the failure occurs or why
  it cannot.
- Proven: a run, such as a reproduction script or a failing test, showed it.

Prove each finding that would block the change when a targeted run is cheap
and safe. Run it in a temporary worktree with a detached checkout, or in a
scratch directory, never against the user's worktree, shared environments, or
remote state, and remove it when done. This is a targeted reproduction, not a
rerun of checks that CI already covers. When proof is not practical, keep the
lower level and say what run would settle it.

## Independence

An agent reviewing agent-written work tends to share its blind spots. If the
change was written or advanced by an agent, including in this session or with
the `advance-change` skill, state that in the report. Make clear that this
review supplements a human review rather than replacing it. For high-risk or
agent-written changes, suggest that the engineer invoke `challenge-change` for
an adversarial review by independent reviewers.

## Existing PR Discussion

For a PR, read existing review threads, including all unresolved threads and their replies, using pagination as needed. Check their current and outdated status and link relevant threads. Also consider other PR discussion when it provides task or review context. For each overlapping finding, point to the existing thread and explain whether the review adds evidence or a distinct concern; do not present it as a new independent issue. Report if comments or thread status could not be retrieved. Never post, reply, resolve, or otherwise mutate remote state.

## Report

Start with the review scope, head, base and merge base, and the task sources. Give an explicit assessment of whether the task is satisfied and whether continuing appears to improve the product, with acceptance-criterion evidence, product-direction context, feasibility, and any uncertainty.

For each finding, cite both the relevant code or test lines and the exact expectation they fail. Link directly to the applicable acceptance criterion, specification section, agreed decision, or repository guideline, or quote the relevant passage with its source and location. Explain what happens in the concrete scenario and why that contradicts the source. State the finding's confidence level and, for a proven finding, the run and its output.

Distinguish an explicit requirement from an inferred invariant, a test gap, or a recommendation. For an inference, cite the source and explain the reasoning. If the source leaves a decision open or assigns it to follow-up work, do not present it as a requirement of the reviewed change.

Present actionable findings in priority order, with file and line references, the concrete scenario and impact, and a concise recommendation. Separate existing discussions from new findings, and separate team-level design decisions and documentation opportunities from confirmed bugs. Highlight the highest-risk areas and why they matter, note meaningful strengths, and list validation performed and gaps. If there are no actionable findings, say so without implying unverified requirements have passed.

Report possible overengineering noticed as a distinct concern, not as a defect unless it causes a concrete failure. Omit it only when none was noticed.

End with the parts of the diff the engineer should read personally and a few questions they should be able to answer before approving, such as why an approach was chosen or how a risky path fails. These keep the engineer's understanding, not the review summary, as the basis for approval. If the engineer could not answer them unaided, suggest invoking `explain-change`. Skills that extend this one must include these items in their reports.
