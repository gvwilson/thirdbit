---
title: Workshop Proposal
date: 2026-12-08
category: software-engineering education
---
I'd like to run this tutorial at tech conferences next year.
It would have been a natural for Strange Loop, but sadly, those days are gone.
Where would be a good home for it instead?
If you have suggestions, please [reach out](mailto:gvwilson@third-bit.com).

## 1. Title

Hype-othesis Testing: How to Tell If AI is Helping or Not

## 2. Description

Your team adopted an AI coding tool because everyone else did.  Is it helping?
This hands-on workshop will show you how to turn that worry into a testable
question, and how to design and run a small study you can actually run with the
skills and resources you have.

## 3. Audience

Level: Some experience.

This tutorial is for working programmers, tech leads, engineering managers, and
data scientists: anyone whose team uses an AI coding assistant, is being asked
to adopt one, and has to justify their token spend. It is also for people who
have been asked what AI use should look like in a performance review, or how
their organization should judge the tool.

- Expected background: experience working in software teams, over periods of
  weeks to months, on applications with real users.
- Who would benefit most: people who must answer, "Is this helping?"  for
  themselves, their team, or their manager, and who would rather answer it with
  evidence than with a vendor slide deck.

## 4. Learning goals

After this tutorial, attendees will be able to:

1. Turn a vague concern into a specific, answerable question.
2. Choose an evaluation method that fits the team's needs, culture, and
   resources, and write a one-page justification and analysis plan for it.
3. Recognize common failure modes, including gamed proxies, novelty and
   Hawthorne effects, selection effects, task-mix changes, p-hacking, and
   over-reading small samples.

## 5. Format

- The tutorial is highly interactive: every block after the opening ends with
  something the attendees have produced and can defend.
- Six 30-minute blocks, with a 15-minute break folded into the fourth block.
- 45% short lecture and demo, 40% hands-on pair exercises, 15% discussion and
  share-out.
- Attendees work in pairs or threes.
- Synthetic data will be provided for participants to explore and analyze.

## 6. Outline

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
  reduction (but what about maintainability?).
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

## 7. Teaching team

The proposer will be the main instructor. He is currently editing a multi-author
book, each chapter of which describes a different actionable way to assess the
impact of AI on software development.  Contributors to that book who are at the
conference will be invited to talk about their chapters in the appropriate
tutorial segments.

## 8. Past experience

Greg Wilson has taught people in academia and industry how to program, analyze
data, and teach for thirty-five years. In 2026 alone he delivered half a dozen
workshops in person or online on topics ranging from the basics of the Unix
shell and SQL to organizational change and project closure.

## 9. Example presentation

https://www.youtube.com/watch?v=ewXvFQByRqY

## 10. Internet preparation plan

Seven days before: email every enrolled attendee to ask them to bring a laptop
with Python 3.11 or later, and to download the exercise bundle (about 150 KB of
plain files) from the tutorial page.

Two days before: reminder email with a one-minute self-check, and an invitation
to reply with problems.

On the day:

- USB drives holding the complete bundle are available at the door.
- Attendees who did not prepare, or who enroll on the day, are paired with a
  prepared neighbor and given a USB drive; a helper gets them running during the
  first exercise while the rest of the room continues.
- The first exercise has a short on-ramp, so a late start costs no content.

The bundle is small enough (less than a megabyte) to copy over the conference
network in seconds if someone prefers that to the USB drive.

## 11. Internet during the tutorial

The tutorial is offline-first. Data exercises use local CSV files and stock
Python; design and observation exercises use a text editor.

- At the conference's expected bandwidth of less than 1 Mbps per attendee,
  nothing changes: the only download is the data bundle.
- If the network fails entirely, the tutorial proceeds unchanged (modulo the
  time required to share the USB).
- If an attendee's laptop fails, they pair with a neighbor.

## 12. Accessibility requests

Disability-related needs: none currently known.

Room and materials requests:

- A projector with HDMI and USB-C inputs.
- Tables arranged so that pairs can work side by side.
- Power access at the tables.
- A microphone for the presenter.

Material accommodations: slides will be shared 48 hours in advance; a
large-print workbook is available on request; every exercise (except the
bootstrap resampling) will have a paper equivalent and requires no audio or
video. We will work with the conference on any captioning or transcription
request.

## 13. Known conflicts

- The Education Summit may run on May 12-13, overlapping the tutorial days.

## 14. Notes to reviewers

- This tutorial distills a 10-12 chapter open book on practical ways to assess
  AI's impact on software developers and teams. Chapter drafts are due April
  2027, but material that can be used to prepare the four lectures described
  above will be available by March.
- The subject is assessment, not a product: no specific tools are promoted, and
  the material is designed to remain useful as the tools change.
- Data exercises use Python; design and observation exercises do not depend on
  the language, and the methods themselves transfer to any language.
- The tutorial complements existing tutorials on using AI tools by asking if the
  tool is helping at all, and if so, who and how.

## 15. Biography

Greg Wilson co-founded Software Carpentry and was its first Executive Director,
growing it into a worldwide volunteer organization that has taught basic
software skills to tens of thousands of researchers.  He is a Fellow of the
Python Software Foundation, author of *Teaching Tech Together*, co-editor of
*Beautiful Code*, *Making Software*, and the first two volumes of *The
Architecture of Open Source Applications*, and received ACM SIGSOFT's
Influential Educator Award in 2020.
