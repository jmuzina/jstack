---
name: lead-reader
disable-model-invocation: true
description: Write, revise, or check anything a person will read, such as prose, documentation, reports, PR descriptions, tests, or code, so it leads the reader along one thread to its strongest idea.
---

# Lead The Reader

A reader follows writing one step at a time, holding only what it has given
them so far. A piece that follows the order the work happened, or stops to
explain every tool and side finding, asks them to carry what they cannot yet
place, and they lose the thread or the will to follow it. This skill writes,
revises, or checks a piece from the reader's side: what they know at each
point, and what they need next to reach the idea that matters. It applies to
any writing with a reader, including the code and tests that maintainers
read. Other skills include its principles, and an extension can add guidance
for one kind of writing.

## Establish The Reader And The Point

The reader and the point decide every other choice, and the point is the
engineer's:

- Identify the piece, who will read it, what they already know, and what they
  should understand or be able to do afterward. Ask when the audience is
  unclear.
- Ask the engineer for the piece's strongest idea, unless they already gave
  it. If they decline, propose one and mark it as your reading.
- Follow the project's style and the form the piece must take.

## Write For The Reader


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


## Check A Draft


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


## Write Or Revise

When revising the engineer's writing, keep their point and voice, and change
only what the principles and checks support. Keep changes local, and do not
publish, post, commit, or push unless the engineer asks.

## Report

Write the report as the principles above describe. Report:

- The reader and the strongest idea you worked toward, and whether the
  engineer gave them or you inferred them.
- For a check, the findings in order of how much they cost the reader, each
  with its location and a concise recommendation. For a revision, what moved,
  shrank, or was cut, and why.
- Judgment calls made without asking, such as cuts and reorderings the
  engineer might disagree with. Write "none" when there were none.
- The specific parts of the change the engineer should read personally
  because they carry the most risk or the least obvious reasoning. Do not
  suggest that the summary substitutes for reading them.

Suggest these skills when they apply. They require explicit invocation, so do
not run them yourself:

- `challenge-premise` when drafts keep missing the point in different ways.
- `capture-lessons` when the engineer corrected the writing in a way likely
  to recur.
