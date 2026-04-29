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
tldr: "Episode 6: 150+ CLI tools run locally at zero token cost -- the instrument panel of your AI brain, handling validation, search, and compilation without burning your API budget."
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

Episode 6 of the CEXAI Driver Series. Target: entrepreneur or creator using AI daily
who pays for every API call and wonders where the money goes. No prior CLI experience
required. This episode reveals the zero-token layer -- 150+ tools that handle the
clerical work for free, so your AI budget goes only to genuine reasoning and creation.

## [0:00-0:30] HOOK

[VISUAL: Dark terminal. Cursor blinks. Text types: "python _tools/cex_doctor.py"]
[VISUAL: Output floods the screen. Green. Fast. No loading spinner.]

That ran in 0.3 seconds. No API call. No cost. It just checked your entire AI brain
for structural problems -- 6 hard gates, 10 quality checks -- for free.

[VISUAL: Cost counter: $0.00.]

What if most of your AI work cost nothing?

## [0:30-1:30] PROBLEM

[Tone: measured. Each cost lands.]
[VISUAL: Token counter ticking upward.]

Every time you ask an AI to check something -- "is this valid?" -- you pay. Every
search: tokens. Every format conversion: tokens. Every "did I write this correctly?":
tokens. Infrastructure questions are eating your creative budget.

[VISUAL: Pie chart. "40% of token spend on validation, routing, and retrieval."]

Most AI frameworks route everything through the model. Validation: LLM call. Routing:
LLM call. Searching for similar work: LLM call. You are paying reasoning prices for
clerical work.

[VISUAL: Invoice. Long. Expensive.]
[Speaker note: two-second pause on the invoice. Let the cost register.]

The clerical work should cost zero. CEXAI makes it so.

## [1:30-3:00] CONCEPT

[Tone: calm reveal.]
[VISUAL: Title card: "150+ CLI tools. Zero tokens. Zero API calls."]

Three analogies. Pick the one that clicks.

[VISUAL: Car dashboard.] **The Car.** The speedometer does not burn fuel to tell you
your speed. The gauges just read what is already there. CEXAI tools work the same way:
cex_doctor.py reads your files. cex_retriever.py searches your corpus.
cex_compile.py converts your markdown. None of them touch the engine. Zero fuel.

[VISUAL: Bible concordance.] **The Bible.** At the back of many Bibles is a concordance
-- an index of every word and verse. It did not write the scripture. It helps you find
it instantly. cex_retriever.py is the concordance for your AI brain. Free to consult,
infinite times.

[VISUAL: RPG HUD -- health bar, minimap, inventory.] **The Game.** Your RPG shows
health, mana, and inventory without pausing the game. That is the HUD: always on,
zero cost to run. cex_doctor.py is the health bar. cex_retriever.py is the minimap.
The game keeps running. You keep building.

[Speaker note: car = business owners. Bible = educators. Game = developers.]

## [3:00-5:00] DEMO

[Tone: practical. Terminal center stage.]
[VISUAL: Full-screen terminal. Three commands, live.]

**Command 1: The Health Check.**
```
python _tools/cex_doctor.py
```
[VISUAL: "H01 PASS... H04 FAIL: id mismatch... Score: 8.4"]

Your entire AI brain scanned. Structural errors surfaced. Quality scored. Zero tokens.

**Command 2: The Printing Press.**
```
python _tools/cex_compile.py _courses/video_series/driver/ep01_what_is_cexai.md
```
[VISUAL: "Compiled: ep01_what_is_cexai.yaml -- wikilinks resolved -- index updated."]

Markdown became deployable YAML. Wikilinks validated. Search index updated. No LLM.

**Command 3: The Librarian.**
```
python _tools/cex_retriever.py "8F pipeline"
```
[VISUAL: "Top 3 -- p01_kc_8f_pipeline (0.94), ep02_8f_protocol (0.88), cm_driver_01 (0.81)"]

Corpus searched. Best matches ranked. Milliseconds. The AI never had to look.

[Speaker note: let each output breathe. Real infrastructure, not a chat wrapper.]

## [5:00-7:00] DEEP DIVE

[Tone: educational. Connect to what the learner already knows.]

You saw the 8F pipeline in Episode 2. Of its 8 functions: F4 REASON and F6 PRODUCE
need the LLM -- those are the creative steps. Everything else -- F1, F2, F3, F5, F7,
F8 -- is handled by tools. Zero tokens. The pipeline is mostly free.

[VISUAL: 8F diagram. F4 and F6 glow. All others: "tool, 0 tokens".]

From Episode 3: each CLI tool knows its pillar. cex_doctor.py validates P06 schema
rules. cex_retriever.py searches all 12 pillars. cex_compile.py writes to the correct
pillar directory. The tools speak the same taxonomy as the knowledge.

Here is the math. Producing 30 artifacts without CEXAI costs roughly 500,000 tokens:
generation plus LLM-as-judge validation plus LLM routing plus LLM retrieval. With CEXAI
Mode A, all infrastructure drops to zero: 300,000 tokens, 40% cheaper. With Mode B,
planning is separated from generation and validation stays at zero: 150,000 tokens,
70% cheaper.

[VISUAL: Three-bar chart. "Without CEXAI: 500K. Mode A: 300K. Mode B: 150K."]

The tools are not a feature. They are the architecture. Every tool that replaces an LLM
call saves tokens permanently, on every run, for every user.

## [7:00-8:30] EXERCISE

[Tone: direct. Camera center.]
[VISUAL: White slide. Text appears as spoken.]

Three wishes. Do any of these sound familiar?

"I wish I could check if my work is structurally correct" -- cex_doctor.py.

"I wish I could find similar work I have already done" -- cex_retriever.py.

"I wish I could convert my work to another platform without rewriting it" --
cex_compile.py.

[VISUAL: Three wishes. Three tools. Side by side.]
[Speaker note: pause after each pairing. Let them match the frustration to the tool.]

CEXAI gives you all three. For free. Right now. If you have cloned the repo, open your
terminal and run: python _tools/cex_doctor.py

You will see your AI brain's health score in under a second.

## [8:30-9:30] RECAP

[Tone: warm, confident.]
[VISUAL: Three bullets appear one at a time.]

**1.** 150+ CLI tools run locally at zero token cost. Validation, search, compilation --
free, instant, yours.

**2.** Infrastructure should not compete with your creative AI budget. Tools handle the
clerical work. The LLM handles the creative. That separation is the cost advantage.

**3.** Episode 7: every time you save, your AI brain gets smarter. Git is not version
control. It is intelligence persistence.

## [9:30-10:00] CTA

[Tone: genuine. Not a pitch.]
[VISUAL: github.com/GatoaoCubo/cex]

If zero-cost infrastructure sounds like something your AI workspace is missing --
subscribe and hit the bell.

Episode 7: how git turns every save into permanent intelligence. Open-source. Free.
github.com/GatoaoCubo/cex -- in the description.

See you in Episode 7.

## Accessibility Notes

- 4.5:1 contrast on visual text (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only signals (WCAG 1.4.1)
- Terminal output: screen-reader-friendly line-by-line progression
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
