---
title: LLM Summaries of Lessons
date: 2026-11-29
category: education
---
Following up on [yesterday's post][describing-a-lesson]
about using LLMs to generate and check concepts maps for lessons,
I gave DeepSeek the [SQL lessons][sql]
and the textual descriptions of the corresponding concept maps,
and prompted it to
(a) fix any important omissions or inconsistencies in the latter
and (b) write `.dot` files for [graphviz][graphviz]
to generate a new set of concept maps.

The results (shown below) aren't terrible,
but they're also not usable.
Setting aside the number of crossed lines (which aren't the LLM's fault),
some key relationships are garbled or missing entirely.
And despite explicit prompting,
the LLM conflates multiple uses of the same relationship:
`A--X->B` and `C--X->D` becomes `{A,C}--X->{C,D}`,
which just ain't so.

I'm interested in this line of thought
because I want to be able to interact with the LLM at a higher level than punchcards
(which is what all text formats are, with or without ASCII arrows or Markdown conventions).
I use concept maps because I can get an overview of a lesson (or anything else)
much more quickly from a diagram than I can from point-form text.
I also think that I'm more likely to review a diagram
than I am to review an equivalent textual expression
of the same information.
However,
if the diagrams that the LLM produces have gaps or are misleading,
the fact that those mistakes are happening at a higher level
also means that they're going to have more impact.

> Later: someone has pointed out that
> using an LLM to generate a diagram may be a category error.
> An LLM is a large *language* model;
> it can only generate meaningful diagrams
> insofar as what's meaningful in those diagrams can be captured accurately in text.
> I don't know enough to know if this is a valid argument or not.
> If you're working in this area,
> or can point me at evidence-backed results (not vendor hype or "it seems to me" claims),
> please [reach out][email].

## Introduction

<div class="row">
<div class="col-6">
<a href="@root/files/2026/sql_intro.svg">
<img src="@root/files/2026/sql_intro.svg" alt="introduction" width="90%">
</a>
</div>
<div class="col-6">
<a href="@root/files/2026/llm_intro.svg">
<img src="@root/files/2026/llm_intro.svg" alt="introduction (LLM)" width="90%">
</a>
</div>
</div>

## Basic Selection

<div class="row">
<div class="col-6">
<a href="@root/files/2026/sql_basic_select.svg">
<img src="@root/files/2026/sql_basic_select.svg" alt="basic selection" width="90%">
</a>
</div>
<div class="col-6">
<a href="@root/files/2026/llm_basic_select.svg">
<img src="@root/files/2026/llm_basic_select.svg" alt="basic selection (LLM)" width="90%">
</a>
</div>
</div>

## Filtering

<div class="row">
<div class="col-6">
<a href="@root/files/2026/sql_filter.svg">
<img src="@root/files/2026/sql_filter.svg" alt="filtering" width="90%">
</a>
</div>
<div class="col-6">
<a href="@root/files/2026/llm_filter.svg">
<img src="@root/files/2026/llm_filter.svg" alt="filtering (LLM)" width="90%">
</a>
</div>
</div>

## Grouping and Aggregation

<div class="row">
<div class="col-6">
<a href="@root/files/2026/sql_aggregate_group.svg">
<img src="@root/files/2026/sql_aggregate_group.svg" alt="grouping and aggregation" width="90%">
</a>
</div>
<div class="col-6">
<a href="@root/files/2026/llm_aggregate_group.svg">
<img src="@root/files/2026/llm_aggregate_group.svg" alt="grouping and aggregation (LLM)" width="90%">
</a>
</div>
</div>

## Nulls

<div class="row">
<div class="col-6">
<a href="@root/files/2026/sql_null.svg">
<img src="@root/files/2026/sql_null.svg" alt="nulls" width="90%">
</a>
</div>
<div class="col-6">
<a href="@root/files/2026/llm_null.svg">
<img src="@root/files/2026/llm_null.svg" alt="nulls (LLM)" width="90%">
</a>
</div>
</div>

## Joins

<div class="row">
<div class="col-6">
<a href="@root/files/2026/sql_join.svg">
<img src="@root/files/2026/sql_join.svg" alt="joins" width="90%">
</a>
</div>
<div class="col-6">
<a href="@root/files/2026/llm_join.svg">
<img src="@root/files/2026/llm_join.svg" alt="joins (LLM)" width="90%">
</a>
</div>
</div>

## Keys

<div class="row">
<div class="col-6">
<a href="@root/files/2026/sql_keys.svg">
<img src="@root/files/2026/sql_keys.svg" alt="keys" width="90%">
</a>
</div>
<div class="col-6">
<a href="@root/files/2026/llm_keys.svg">
<img src="@root/files/2026/llm_keys.svg" alt="keys (LLM)" width="90%">
</a>
</div>
</div>

## Subqueries

<div class="row">
<div class="col-6">
<a href="@root/files/2026/sql_subquery.svg">
<img src="@root/files/2026/sql_subquery.svg" alt="subqueries" width="90%">
</a>
</div>
<div class="col-6">
<a href="@root/files/2026/llm_subquery.svg">
<img src="@root/files/2026/llm_subquery.svg" alt="subqueries (LLM)" width="90%">
</a>
</div>
</div>

## Modifying Data

<div class="row">
<div class="col-6">
<a href="@root/files/2026/sql_modify.svg">
<img src="@root/files/2026/sql_modify.svg" alt="modifying data" width="90%">
</a>
</div>
<div class="col-6">
<a href="@root/files/2026/llm_modify.svg">
<img src="@root/files/2026/llm_modify.svg" alt="modifying data (LLM)" width="90%">
</a>
</div>
</div>

[describing-a-lesson]: @root/2026/11/28/describing-a-lesson/
[email]: mailto:gvwilson@third-bit.com
[graphviz]: https://graphviz.org/
[sql]: @root/sql/
