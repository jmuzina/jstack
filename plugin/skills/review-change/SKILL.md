---
name: review-change
disable-model-invocation: true
description: Review a pull request, branch, or commit against its task, current product direction, feasibility, and repository standards. Report findings locally without changing the reviewed work.
---

# Review A Change

Review the change as a teammate: judge whether it improves the product in line
with its established inputs, and find the risks that matter. Apply the shared
product and risk principles below as review criteria, not implementation
steps. Follow the repository's instructions and use its existing review
guidance when it applies.

## Boundaries


Report in the conversation only. Do not modify the reviewed work, commit,
push, post or reply to comments, submit reviews, resolve threads, or change
other remote state. Read-only Git and GitHub operations are allowed. Do not
switch branches or disturb the user's worktree. Skills that build on this one
keep these boundaries.


## Establish Scope

Pin down exactly what is under review and what it should achieve, so findings
apply to the right diff and requirements:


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


## Review

Judge the change against its task, the product, and its risks:

- Task: trace each acceptance criterion through the implementation and its
  tests, and mark it met, partly met, unmet, or unverifiable. Flag changes
  outside the task. A test's existence does not prove the behavior works.
- Code: read the full diff and enough surrounding code, callers, tests, and
  patterns to verify behavior. Apply the repository's standards and the
  idioms of its stack, and distinguish a conflict with a standard from a gap
  in it.
- Product fit: apply the product-need check below. When evidence suggests the
  change is no longer needed or conflicts with established direction, report
  it and whether the change should pause or be re-scoped.
- Feasibility: judge the change against the current architecture,
  dependencies, constraints, and patterns. Separate a blocking incompatibility
  from a trade-off, a preference, or a speculative future need. When fit or
  feasibility depends on an unresolved decision, ask or state the uncertainty
  instead of inventing a requirement.
- Risk: focus on the riskiest areas the change touches, such as data
  integrity, authorization, concurrency, failure handling, compatibility,
  migrations, and integration boundaries. Check edge cases and test gaps.
  Separate confirmed security, privacy, and accessibility failures from gaps
  and recommendations.
- Departures: identify new abstractions, dependencies, patterns, or
  behavioral contracts that depart from existing practice and may need team
  agreement. Explain the trade-off and alternatives; a departure is not a
  defect by itself.
- Laziness: apply the laziness protocol below to the change and to your own
  recommendations. Report when a cheaper sufficient solution exists, or when
  the change rests on an assumption no one validated that a cheap check
  could settle. Do not recommend extra abstractions, dependencies,
  configuration, or refactors the task does not require.
- Documentation: note where the rationale for a new convention, or the
  solution to a previously undocumented problem, should be recorded for
  future contributors. Separate documentation gaps from decisions that still
  need team agreement.
- Writing: raise writing in the change only when a piece is hard to
  follow, such as documentation, a post, a PR description, or code and tests
  that others will maintain. Then use the writing checks below to find where
  it loses its reader, and offer that to the writer as a suggestion that
  would help later readers. Do not list stylistic nitpicks.
- Quality: assess clarity and maintainability, and note strengths worth
  keeping.

## Evidence

A finding is only as strong as its evidence, and the engineer needs to know
which findings to verify before acting on them. Rate each finding with one of
these confidence levels, which other skills use for their claims too:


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


## Independence

An agent reviewing agent-written work tends to share its blind spots. If the
change was written or advanced by an agent, including in this session or with
the `advance-change` skill, state that in the report. Make clear that this
review supplements a human review rather than replacing it. For high-risk or
agent-written changes, suggest that the engineer invoke `challenge-change` for
an adversarial review by independent reviewers.

## Existing PR Discussion


For a PR, read every review thread and all its replies, using pagination as
needed, and note whether each is unresolved, resolved, or outdated. Read the
general conversation when it gives task or review context. Report anything
that could not be retrieved. When a finding overlaps a thread, link the thread
and say whether the review adds evidence or a distinct concern, instead of
presenting it as new.


## Report

Start with the scope: the head, base, and merge base, and the task sources.
Then assess explicitly whether the task is satisfied and whether continuing
appears to improve the product, with the acceptance-criterion evidence,
product direction, feasibility, and any uncertainty.

Present actionable findings in priority order. For each, give:

- The file and line, and the exact expectation it fails, linked to or quoted
  from its source: an acceptance criterion, specification, agreed decision,
  or repository guideline.
- The concrete scenario and its impact.
- Whether it is an explicit requirement, an inferred invariant with its
  reasoning, a test gap, or a recommendation. A decision the source leaves
  open or defers is not a requirement of this change.
- Its confidence level and, when proven, the run and its output.
- A concise recommendation.

Keep these apart from the findings: overlaps with existing discussion,
team-level design decisions, documentation opportunities, writing
suggestions, and possible overengineering, which is not a defect unless it
causes a concrete failure.
Then name the highest-risk areas and why they matter, meaningful strengths,
and the validation performed and its gaps. If there are no actionable
findings, say so without implying that unverified requirements have passed.
Write the report as the shared writing guidance below describes.


End with the parts of the change the engineer should read personally and a few
questions they should be able to answer unaided before approving, such as why
an approach was chosen or how a risky path fails. These keep the engineer's
understanding, not the review summary, as the basis for approval. If the
engineer could not answer them, suggest invoking `explain-change`. Skills that
build on this one must include these items in their reports.


## Shared Product And Risk Principles

- Check that the change still addresses a current product need. Consider
  relevant updates to its requirements, decisions, implementation context, and
  directly connected feedback. If credible evidence suggests it is superseded,
  no longer useful, or incompatible with established product direction, show
  the evidence and present continuing, pausing, and re-scoping as options for
  the next step before doing work that depends on that decision. Do not
  abandon or redirect the change on the user's behalf.
- When asking the engineer to decide, or when research or findings leave a
  choice of how to proceed, present the viable options you found for the next
  step, including continuing unchanged or stopping when those are viable. For
  each, give its pros, cons, and implications for the product, the change,
  and later work, and the assumptions it rests on, with each assumption's
  Evidence level. Recommend one option and say why.
- State that these are the options you found, not every possible option, and
  name what you did not explore. Invite the engineer to challenge the
  options, their assumptions, and the framing of the decision itself, and to
  propose their own. Options presented as complete tend to narrow the
  engineer's thinking to the agent's view of the problem.
- Assess an option the engineer proposes as you assessed your own: its pros,
  cons, implications, and assumptions, and its fit with the current product
  need, the authoritative inputs, feasibility, and the risk principles. If it
  conflicts with any of them, show the evidence plainly instead of deferring.
  If it is better than your recommendation, say so. The choice stays with the
  engineer.
- Leave dependent work untouched while waiting; continue only independent work
  that is useful either way.
- Follow the laziness protocol: find the cheapest way to solve the stated
  problem that fully solves it. Cheap does not mean low quality. It means
  lowest in cost to the people who must understand, review, and maintain the
  result: the fewest new concepts to fit into the existing system, the
  closest fit to the product as it is, and the fewest assumptions that no one
  has validated. A shorter solution is not cheaper if it is harder to follow.
- Look for the cheapest candidates first: the problem may already be solved,
  may not need solving, or may be solved by reusing or extending what the
  system or product already has. Build something new only when those fall
  short, and know why they do.
- Be lazy defensively. Never make a solution cheaper by dropping a
  requirement, security, privacy, or accessibility needs, tests the change
  needs, or verification; that only defers the cost. Count each unvalidated
  assumption as a cost: when a cheap check could settle it, run the check
  instead of building around the assumption or guarding against a case that
  may never occur.
- Research the same way: gather only the evidence the next decision needs,
  from the cheapest reliable source first, and stop once it settles that
  decision. Go to primary sources when a summary would leave an assumption
  unvalidated.
- Limit the work to the stated problem, and do not turn it into a full
  independent quality review. Avoid extra abstractions, dependencies,
  configuration, generalization, or broad refactors unless clearly in scope
  or directly necessary; each adds cost now for a need no one has validated.
- Consider security, privacy, and accessibility when the change affects them.
  Use the applicable product requirements, repository standards, and user
  context to identify relevant concerns: for privacy and security, data
  collection, purpose, access, retention, exposure, and authorization; for
  accessibility, keyboard use, semantics, focus, assistive-technology
  feedback, and accessible content. Do not invent requirements for areas the
  change does not affect; raise unresolved decisions before making dependent
  changes.
- Always report possible overengineering you notice in the change or its
  directly relevant context, even when it is not a defect or blocker:
  anything that costs more than the cheapest sufficient solution under the
  laziness protocol. Cite the evidence, name the cost it adds, and suggest
  the cheaper sufficient alternative when clear. Also report false economy:
  a shortcut that looks cheap but drops a requirement or rests on an
  unvalidated assumption. Novelty alone is not overengineering; something
  new can be the cheapest fit.
- The specific parts of the change the engineer should read personally
  because they carry the most risk or the least obvious reasoning. Do not
  suggest that the summary substitutes for reading them.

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
Check a draft against the writing principles by reading it as its reader
would:

- Trace each paragraph to the one before it, and mark any that does not
  follow.
- Find where the strongest idea first appears, as a share of the length. For
  everything before it, ask whether the reader needs it to understand that
  idea.
- List each detour, such as setup, tool usage, caveats, and side findings, and
  decide whether it serves the thread or should shrink, collapse, or go.
- Read the link texts, headings, and names alone. Check that they speak the
  reader's concepts rather than the author's implementation details.
- Read it once as a newcomer to the topic, and mark where they would get
  lost, bored, or overwhelmed. This reading is your inference; a real
  reader's reaction is stronger evidence.
