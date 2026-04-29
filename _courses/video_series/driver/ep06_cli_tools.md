---
id: ep06_driver_cli_tools
kind: course_module
pillar: P05
nucleus: n04
title: "Talk to Your Brain -- CLI Tools (150+)"
version: 1.0.0
quality: null
tier: driver
language: en
module_number: 6
course: cexai_video_series
domain: cli_tools
difficulty: beginner
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text]
bloom_levels: [Apply, Analyze]
episode: 6
series: driver
concept: cli_tools
analogy_set: [car, bible, game]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 2
instructor_led: false
prerequisites: [ep02_driver_8f_pipeline]
tldr: "Episode 6: 150+ CLI tools at zero token cost -- validate, search, and compile without burning your API budget. The instrument panel of your AI brain."
learning_outcomes:
  - id: lo01
    verb: Run
    bloom_level: Apply
    statement: "Run cex_doctor.py on an artifact and interpret the output to determine artifact health."
  - id: lo02
    verb: Explain
    bloom_level: Understand
    statement: "Explain why zero-token tools reduce the total cost of AI ownership in a CEXAI workflow."
  - id: lo03
    verb: Compare
    bloom_level: Analyze
    statement: "Compare the role of CLI tools vs LLM calls in a CEXAI workflow, identifying which tasks belong to each."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "cex_doctor.py shows FAIL: H04 (ID mismatch). What do you fix?"
    options: ["Delete and rebuild", "Fix the id field in frontmatter to match filename", "Re-run the LLM", "Ignore it"]
    correct: [1]
  - id: a02
    type: short_answer
    bloom_level: Understand
    outcome_ref: lo02
    prompt: "Name two operations CLI tools handle at zero token cost that other frameworks send to an LLM."
  - id: a03
    type: multiple_choice
    bloom_level: Analyze
    outcome_ref: lo03
    prompt: "Which task belongs to an LLM call, NOT a CLI tool?"
    options: ["Validate frontmatter YAML", "Search for similar artifacts", "Generate the body of a knowledge_card", "Check ASCII compliance"]
    correct: [2]
tags: [course_module, video, roteiro, driver, cli_tools, zero_token, cexai, tools]
related:
  - "[[p01_kc_8f_pipeline]]"
  - "[[p05_cm_ep02_8f_protocol]]"
  - "[[p05_cm_ep07_git_intelligence]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Episode 6 of the CEXAI Driver Series. Target: entrepreneur paying for every API call
who wonders where the budget goes. No CLI experience required. This episode reveals
150+ local tools that handle clerical work for free so AI spend goes only to reasoning
and creation.

## [0:00-0:30] HOOK

[VISUAL: Terminal. Text types: "python _tools/cex_doctor.py"]
[VISUAL: Output floods screen. Green. Fast. No spinner.]

0.3 seconds. No API call. No cost. Your entire AI brain checked for structural problems.

[VISUAL: Cost counter: $0.00.]

What if most of your AI work cost nothing?

## [0:30-1:30] PROBLEM

[VISUAL: Token counter ticking upward.]

Every "is this valid?" costs tokens. Every search: tokens. Every format conversion:
tokens. Infrastructure questions eat your creative budget.

[VISUAL: Pie chart. "40% of token spend on validation, routing, and retrieval."]

Most frameworks route everything through the model. Validation: LLM call. Search: LLM
call. You pay reasoning prices for clerical work.

[VISUAL: Invoice. Long. Expensive.]
[Speaker note: two-second pause. Let the cost register.]

Clerical work should cost zero. CEXAI makes it so.

## [1:30-3:00] CONCEPT

[VISUAL: Title card: "150+ CLI tools. Zero tokens. Zero API calls."]

Three analogies. One will click.

[VISUAL: Car dashboard.] **The Car.** Speedometer does not burn fuel to show your speed.
Gauges read what is already there. CEXAI tools work the same: cex_doctor.py reads your
files. cex_retriever.py searches your corpus. cex_compile.py converts your markdown.
No engine touched. Zero fuel.

[VISUAL: Bible concordance.] **The Bible.** The concordance at the back finds any verse
in seconds. It did not write scripture. cex_retriever.py is your AI brain's concordance.
Free to consult, unlimited times.

[VISUAL: RPG HUD.] **The Game.** Health bar, minimap, inventory on screen -- no pause.
cex_doctor.py is your health bar. cex_retriever.py is your minimap. Game runs on.

[Speaker note: car = business owners. Bible = educators. Game = developers.]

## [3:00-5:00] DEMO

[VISUAL: Terminal. Three commands. Live output.]

**Command 1 -- Health Check.**
```
python _tools/cex_doctor.py
```
[VISUAL: "H01 PASS... H04 FAIL: id mismatch... Score: 8.4"]
Brain scanned. Errors surfaced. Quality scored. Zero tokens.

**Command 2 -- Compile.**
```
python _tools/cex_compile.py _courses/video_series/driver/ep01_what_is_cexai.md
```
[VISUAL: "Compiled: ep01_what_is_cexai.yaml -- wikilinks resolved -- index updated."]
Markdown to YAML. Wikilinks validated. Index updated. No LLM.

**Command 3 -- Search.**
```
python _tools/cex_retriever.py "8F pipeline"
```
[VISUAL: "Top 3 -- p01_kc_8f_pipeline (0.94) / ep02 (0.88) / cm_driver_01 (0.81)"]
Corpus searched. Best matches ranked. Milliseconds. AI never had to look.

[Speaker note: let output breathe. Real infrastructure, not a chat wrapper.]

## [5:00-7:00] DEEP DIVE

[Tone: connect to Ep 2 and Ep 3.]

Episode 2: the 8F pipeline. Of 8 functions, only F4 REASON and F6 PRODUCE need the LLM.
F1, F2, F3, F5, F7, F8 all run via tools. Zero tokens. The pipeline is mostly free.

[VISUAL: 8F diagram. F4 and F6 glow. All others: "tool, 0 tokens".]

Episode 3: each tool knows its pillar. cex_doctor.py enforces P06 schema. cex_retriever
searches all 12 pillars. cex_compile.py writes to the correct directory. One taxonomy.

The math: 30 artifacts without CEXAI costs 500K tokens. Mode A cuts infrastructure to
zero: 300K, 40% cheaper. Mode B decomposes planning from generation: 150K, 70% cheaper.

[VISUAL: Bar chart. "No CEXAI: 500K / Mode A: 300K / Mode B: 150K."]

Every tool replacing an LLM call saves tokens permanently, on every run.

## [7:00-8:30] EXERCISE

[VISUAL: White slide. Text appears as spoken.]

Three wishes. Recognize any?

"Check if my work is correct" -- cex_doctor.py.
"Find similar work I have done" -- cex_retriever.py.
"Convert my work to another platform" -- cex_compile.py.

[VISUAL: Three wishes. Three tools. Side by side.]
[Speaker note: pause after each. Let them match frustration to tool.]

If you have cloned the repo, open a terminal now:
```
python _tools/cex_doctor.py
```
Health score in under a second. Zero cost.

## [8:30-9:30] RECAP

[VISUAL: Three bullets, one at a time.]

**1.** 150+ CLI tools run at zero token cost. Validation, search, compilation -- free.

**2.** Tools handle the clerical. LLM handles the creative. That split is the cost
advantage.

**3.** Episode 7: every save makes your AI brain smarter. Git is intelligence
persistence.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Zero-cost infrastructure missing from your workspace? Subscribe and hit the bell.

Episode 7: how git turns every save into permanent intelligence. Open-source.
github.com/GatoaoCubo/cex -- in the description. See you in Episode 7.

## Accessibility Notes

- 4.5:1 contrast on visual text (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only signals (WCAG 1.4.1)
- Terminal output: line-by-line progression for screen readers
- Speaker notes: production-only, never displayed

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a03 | Immediately after |
| L3 Behavior | "Run cex_doctor.py on your repo?" check-in | 14 days post-watch |
| L4 Results | Cohort-level token cost reduction reporting | 90-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_8f_pipeline]] | upstream context | 0.68 |
| [[p05_cm_ep02_8f_protocol]] | prerequisite | 0.65 |
| [[p05_cm_ep07_git_intelligence]] | downstream | 0.58 |
| [[n00_course_module_manifest]] | related | 0.31 |
