---
name: challenge-premise
disable-model-invocation: true
description: When an approach to a problem has failed in two different ways, stop trying variations and question the problem and the approach themselves, testing what every attempt took for granted. Applies to any work, such as code, research, writing, or design.
---

# Challenge A Premise

When an approach keeps failing, the natural move is another variation of it.
Each variation tends to rest on the same untested assumptions, about what the
problem is, what success means, or how to get there, so it fails again or
succeeds only by distorting the goal. Two failures from different angles are a
sign that the fault may lie in the premise rather than in the attempts. This
skill stops the loop, looks at the problem from a different angle, and tests
the premises before any further attempt. It applies to any problem: a failing
test, a bug, a research question, a piece of writing, or a design.

## When To Stop

These rules also apply inside other jstack workflows, so the agent can stop
itself before the engineer has to:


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


Distorting the goal includes changing product behavior to pass a test,
choosing sources because they support the expected answer, and writing around
a point instead of making it.

## Establish The Problem

Pin down the problem and what has been tried, so the premises can be named:

- Identify the problem, the goal behind it, and how success is judged, such
  as a test, acceptance criteria, an answered question, or a reader's
  understanding. Follow the repository's or project's instructions that
  govern the work.
- List the attempts so far: what each tried, how it failed, and what it cost.
  Note which ones distorted the goal. Do not undo anything yet.
- If the engineer named a premise they doubt, start there. Otherwise ask
  which one worries them, and proceed if they have no view.

## Test The Premises

Name what the attempts took for granted about how success is judged, how the
problem is framed, the approach, the context, and the goal. Test the premises
the attempts leaned on most, cheapest first, in a way that could come out
either way. Choose tests that suit the work:

- Remove or reverse: take away what the approach relies on, or assume the
  opposite. If the outcome does not change, that premise is not what drives
  it. For example, remove the code under test, drop the source an argument
  leans on, or cut the section a draft is built around.
- Break on purpose: give the measure of success a result known to be wrong,
  such as deliberately broken code, a claim known to be false, or a draft
  that misses the point. If the measure accepts it, it cannot judge the work.
- Baseline: compare with the state before the attempts. When outcomes vary,
  gather enough runs, samples, or sources to compare rates rather than
  trusting one result, and never repeat an attempt until it happens to pass.
- Observe: record what actually happens where the attempts assumed it, such
  as timing and state in a program, the primary source behind a summary, or
  a reader's reaction to a draft.
- Change the angle: look from another environment, source, audience, or
  discipline, or state the problem from the other side, such as the user's
  view instead of the implementation's, or the question that would disprove
  the expected answer.

Keep experiments reversible, restore the work after each one, and keep a copy
of anything set aside. Do not touch shared environments, published work, or
remote state.

## Reframe And Decide

Classify what the tests showed, and act only on what they support:

- The approach was wrong: choose the cheapest approach under the laziness
  protocol below that addresses the cause the tests exposed, not the
  symptom.
- The measure of success was wrong: propose a corrected measure, and show it
  still rejects a result known to be wrong.
- The measure cannot apply in some context: propose narrowing it to where it
  can, record the reason with it, and show it still works elsewhere.
- The problem was framed wrong: restate it, with the evidence for the new
  framing, and say what earlier work still applies.
- The goal itself is in question: raise it as a product, research, or
  editorial decision.
- Every premise held: say so. The approach stands, and the cleared premises
  need not be retested by later attempts.

Undo earlier attempts the tests no longer justify, and say what each was
costing. Reframing the problem, changing the goal, or weakening, narrowing,
or removing a measure of success removes a safeguard or redefines the work,
so present it to the engineer as the decision guidance below describes and
wait for their choice.

Keep changes local and limited to what the tests support, and do not commit,
push, publish, or change remote state unless the engineer asks.

## Report

Report what the attempts were assuming and what the tests showed, so the
engineer can see why the approach changed. Write the report as the shared
writing guidance below describes. Report:

- The problem, how success is judged, and each earlier attempt with how it
  failed or what it cost.
- Each premise tested, the test, its result, and its Evidence level. List the
  premises you did not test and the test that would settle each.
- The classification, the new framing or approach, the changes made, and the
  attempts undone.
- Decisions the engineer needs to make.
- Judgment calls made without asking, including cheaper candidates the
  laziness protocol set aside, with the reason for each. Write "none" when
  there were none.
- The specific parts of the change the engineer should read personally
  because they carry the most risk or the least obvious reasoning. Do not
  suggest that the summary substitutes for reading them.

Suggest these skills when they apply. They require explicit invocation, so do
not run them yourself:

- `capture-lessons` when the disproved premise is likely to mislead later
  work, such as a shared test or a widely cited source.
- `review-change` or `challenge-change` before merging a change that resulted.
- `explain-change` when the reasoning behind the new approach is hard to
  follow.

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

## Shared Decision Guidance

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

## Shared Laziness Protocol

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
