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

Add the PR and its head branch to the report that the shared change guidance
requires. Report every review thread in a table, including:

- A link to the thread and a short quotation of its opening words.
- Whether and how its concern was addressed, including work already present
  and changes made during this session. Link each fixing commit when published;
  identify local-only commits by their hashes without inventing remote links.
- For concerns not addressed, what remains to be done or explored, or why no
  action is needed. Identify decisions and blockers without presenting them as
  completed fixes.
- Whether a reply or other action on the thread is needed. Distinguish the
  actual state of the concern from the thread's resolved or outdated status.

Report review-summary feedback separately if it has no corresponding thread,
and say when discussion could not be retrieved completely.

## Shared PR Discussion Guidance

For a PR, read every review thread and all its replies, using pagination as
needed, and note whether each is unresolved, resolved, or outdated. Read the
general conversation when it gives task or review context. Report anything
that could not be retrieved. When a finding overlaps a thread, link the thread
and say whether the review adds evidence or a distinct concern, instead of
presenting it as new.

## Shared Change Guidance

Use this change workflow when the user asks to move a specific implementation
change toward its intended product outcome. A branch, pull request, ticket, or
other source of feedback may represent the change. Keep the focus on the
product change, not on completing an artifact or satisfying comments for
their own sake. Use a source-specific extension when one applies.

### Establish The Change

Confirm what the change is for and that it is still wanted before doing work
that depends on it:

- Identify the implementation change, repository, intended outcome, and
  authoritative task sources. If the target or source is ambiguous or missing,
  ask the user instead of expanding into open-ended cleanup.
- Read the primary requirements and decisions the user points to, such as a
  ticket, specification, design decision, or implementation plan. Follow
  repository instructions and established conventions. Distinguish committed
  requirements from proposals, comments, and unresolved questions.

- Check that the change still addresses a current product need. Consider
  relevant updates to its requirements, decisions, implementation context, and
  directly connected feedback. If credible evidence suggests it is superseded,
  no longer useful, or incompatible with established product direction, show
  the evidence and present continuing, pausing, and re-scoping as options for
  the next step before doing work that depends on that decision. Do not
  abandon or redirect the change on the user's behalf.

- For a change that involves design choices, ask the user for their intended
  approach before implementing, unless they already gave one. Keeping the
  engineer's reasoning first preserves their ownership of the design. If they
  decline, proceed. Otherwise, assess their approach as you would an option
  they propose, and raise material differences from your planned approach
  before implementing.

### Decide And Implement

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
  making dependent changes, through the agent runtime's available interaction
  mechanism. Present the evidence and the decision as the following rules
  describe.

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

- Stop and question the premise when an approach has failed in two different
  ways, when an attempt succeeds only by distorting the goal, when the
  explanation of the failure keeps changing, or when the outcome does not
  respond to your changes. A third variation of the same approach is likely
  to rest on the same untested assumptions.
- Go a level up: from the attempt to the approach, from the approach to how
  the problem is framed, and from the framing to the goal behind it. Name
  what every attempt took for granted, look at the problem from a different
  angle, and test the cheapest premise in a way that could come out either
  way before trying again.
- Undo earlier attempts that served only a premise you disproved, especially
  ones that distorted the goal. Reframing the problem, changing the goal, or
  lowering how success is judged is the engineer's decision: present it as
  options with the evidence.
- When the change includes writing for a reader, such as documentation, a
  post, a PR description, or code and tests that others will maintain,
  follow the shared writing guidance below.
- Keep implementation changes local. Commit them when the implementation is
  ready for engineer review; do not push, publish, or modify source records or
  remote state unless the user explicitly asks and the applicable workflow
  permits it.
- The work is done when the changes are committed locally and ready for the
  engineer to review and iterate on. Do not suggest pushing, opening or
  updating a pull request, or replying to feedback as next steps; the engineer
  decides when the change is ready to share.

### Report

Summarize whether continuing appears to improve the product based on
established inputs, what changed, and any uncertainty. Report user decisions
needed, work already addressed or not actionable, possible overengineering
noticed, and focused validation performed. Give each claim that the change
works a confidence level from the Evidence section below, because the engineer
should know what is proven. Omit the overengineering item only when none was
noticed. Keep source comments distinct from requirements and implementation
choices. Frame next steps as iteration on the local changes, such as decisions
to make, parts to read, or checks to run, not as sharing or publishing them.
Write the report as the shared writing guidance below describes.

The engineer remains accountable for the change, so also report:

- Judgment calls made without asking, such as interpretations of requirements,
  trade-offs, and rejected alternatives, including cheaper candidates the
  laziness protocol set aside, with the reason for each. Write "none" when
  there were none.

- The specific parts of the change the engineer should read personally
  because they carry the most risk or the least obvious reasoning. Do not
  suggest that the summary substitutes for reading them.


Skills that extend `advance-change` must include these items in their reports.

Suggest these skills when they apply. They require explicit invocation, so
do not run them yourself:

- `explain-change` when the engineer did not supply the approach or the
  reasoning is hard to follow.
- `review-change` or `challenge-change` before merging a high-risk change.
- `capture-lessons` when the user corrected the agent in a way likely to
  recur.
- `challenge-premise` when an approach keeps failing and the engineer wants
  a full examination of the problem's framing and premises.

### Shared Writing Guidance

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

### Evidence Levels

- Stated: a source, comment, or summary claims it, but nothing was checked.
- Cited: specific lines or sources show the problem.
- Reasoned: the code path was traced, showing how the failure occurs or why
  it cannot.
- Proven: a run, such as a reproduction script or a failing test, showed it.
