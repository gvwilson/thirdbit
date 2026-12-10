---
title: "PyCon 2027 Tutorial Proposal"
date: 2026-12-10
category: education
---
## Hype-othesis Testing: How to Tell If AI is Helping or Not

Your team adopted an AI coding tool because everyone else did.  Is it helping?
This hands-on workshop will show you how to turn that worry into a testable
question, and how to design and run a small study you can actually run with the
skills and resources you have.

## Audience

This tutorial is for working programmers, tech leads, engineering managers, and
data scientists: anyone whose team uses an AI coding assistant, is being asked
to adopt one, and has to justify their token spend. It is also for people who
have been asked what AI use should look like in a performance review, or how
their organization should judge the tool.

## Learning goals

After this tutorial, attendees will be able to:

1. Turn a vague concern into a specific, answerable question.
2. Choose an evaluation method that fits the team's needs, culture, and
   resources, and write a one-page justification and analysis plan for it.
3. Recognize common failure modes, including gamed proxies, novelty and
   Hawthorne effects, selection effects, task-mix changes, p-hacking, and
   over-reading small samples.

## Format

- The tutorial is highly interactive: every block after the opening ends with
  something the attendees have produced and can defend.
- Six 30-minute blocks, with a 15-minute break folded into the fourth block.
- 45% short lecture and demo, 40% hands-on pair exercises, 15% discussion and
  share-out.
- Attendees work in pairs or threes.
- Synthetic data will be provided for participants to explore and analyze.

## Outline

The outline presents four low-resource approaches, each of which introduces a
different kind of method. Note that one or two sections may be replaced with
other approaches by the time the workshop runs, based on earlier runs of this
material.

### 0:00-0:30: "Is this thing on?"

- Why vendor claims don't answer a team's question: "55% faster" came from 95
  developers on one 90-minute greenfield task, vendor-funded.
- What makes evidence credible: comparison, pre-declared outcome, enough data,
  attention to confounds.
- The approaches we will cover: task speed and rework; the working day; team and
  organizational outcomes; where the tool helps or hinders.
- Opener: pairs name a result that would change their mind and the decision it
  would inform.
- Deliverable: a decision statement and a first choice of approach.

### 0:30-1:00: Controlled comparison

- Randomized paired tasks: the same kind of task with and without the assistant,
  order randomized; 10-20 pairs is enough to see large effects.
- Pre-declare the primary metric and decision rule; analyze with a median
  difference and a percentile bootstrap interval, and interpret the interval.
- Worked example: a preregistered two-phase experiment found a 30.7% median time
  reduction (but note: it did not consider maintainability).
- Exercise: pairs choose one task type, write the comparison and decision rule,
  and check it for confounds (novelty, learning, task mix).
- Deliverable: a paired-task plan the team could run next sprint.

### 1:00-1:30: Diary study

- Brief daily or end-of-task prompts (under two minutes): task, assistant use,
  perceived productivity, friction, one surprise.
- Two to three weeks lets novelty wear off; keep the prompts unchanged
  throughout.
- Worked example: a 3-week diary alongside an RCT found sustained use raised
  perceived usefulness and enjoyment while trust was unchanged; daily surveys
  across five teams found individual perceptions predict team perceptions.
- Exercise: pairs write five prompts and a schedule, then mark which results
  will be distorted by Hawthorne effect or social desirability.
- Deliverable: a two-week diary plan and a pre-declared summary measure.

### 1:30-2:00: Break

- 15-minute break.

### 2:00-2:30: Repository-plus-interview case study

- Start with data the team already has (cycle time, review time, rework,
  throughput, and incidents from Git, issues, and CI); explain why it's hard to
  normalize for task mix and seasonality.
- Compare adopters with non-adopters or a pre/post baseline, and check for
  selection.
- Add three to five short interviews to explain the numbers; use SPACE to check
  that speed is not crowding out satisfaction, collaboration, or quality.
- Exercise: pairs map the data they can get, one comparison, and one interview
  question; mark the biggest selection risk.
- Deliverable: a brief measurement plan for the team or organization.

### 2:30-3:00: Think-aloud observation

- Three representative tasks, four or five developers, one observer per session;
  record friction, workarounds, prompt strategies, and time lost per occurrence.
- Use RITE-style iteration: after each session, fix the biggest problem in the
  task or instructions and rerun.
- Worked example: a 27-developer think-aloud study found five interaction modes
  and ten underlying needs, showing that one workflow does not fit everyone.
- Exercise: pairs run a ten-minute think-aloud on a supplied task and compare
  notes.
- Decision clinic: choose one or two approaches, write one performance-review
  sentence and one manager ask, and book the retrospective that will repeat the
  measurement.
