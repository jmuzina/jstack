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
paraphrasing it line by line. Write it as the shared writing guidance below
describes, starting from what the engineer said they already understand.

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
