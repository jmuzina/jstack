---
name: explain-change
disable-model-invocation: true
description: Help the engineer understand a change well enough to explain and defend it without the agent, covering its intent, how it works, why it is shaped that way, and what it could break.
---

# Explain A Change

The engineer is accountable for what merges, so they need to understand a
change, not just approve a summary of it. Use this skill for any change,
whoever wrote it, before the engineer approves, merges, or presents it. It
changes nothing.

## Establish The Change

Start from what the engineer needs, not from a full tour of the diff:

- Identify the change and its task sources. Ask when either is unclear.
- Ask what the engineer already understands and what feels unclear, so the
  explanation fills gaps instead of repeating what they know.

## Explain

Explain each of these in plain language, citing the files and lines that
carry it:

- Intent: the goal in your own words, and what is in and out of scope. Point
  out where the change does more or less than the task asks.
- How: the path through the change for its main scenario, in the order it
  runs, and where it connects to existing code.
- Why: why the change is shaped this way, whether it is the cheapest
  sufficient solution under the laziness protocol below, the alternatives and
  why they lost, and the constraints that forced choices. Separate reasons found in sources
  from your own inferences, and say when the reason is unknown.
- Risk: what the change could break, how each failure would show up, and what
  evidence shows it does not. Give each piece of evidence a confidence level
  from the Evidence levels below; an existing test is not proof that it covers
  the risk.

Keep it short enough to read in a few minutes. Point to the code instead of
paraphrasing it line by line.

## Check Understanding

Finish with the shared report ending below. Offer to discuss their answers.
Do not grade the engineer or block their work on the answers.

## Laziness Protocol

Use this to judge the change's shape, not as steps to take.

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

## Evidence Levels

- Stated: a source, comment, or summary claims it, but nothing was checked.
- Cited: specific lines or sources show the problem.
- Reasoned: the code path was traced, showing how the failure occurs or why
  it cannot.
- Proven: a run, such as a reproduction script or a failing test, showed it.

## Shared Report Ending

End with the parts of the change the engineer should read personally and a few
questions they should be able to answer unaided before approving, such as why
an approach was chosen or how a risky path fails. These keep the engineer's
understanding, not the review summary, as the basis for approval. If the
engineer could not answer them, suggest invoking `explain-change`. Skills that
build on this one must include these items in their reports.
