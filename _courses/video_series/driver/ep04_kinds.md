---
id: ep04_driver_kinds
kind: course_module
pillar: P05
nucleus: n04
title: "Labels That Make AI Smart -- Kinds (300+)"
version: 1.0.0
quality: null
tier: driver
language: en
module_number: 4
course: cexai_video_series
domain: kinds_taxonomy
difficulty: beginner
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text]
bloom_levels: [Remember, Analyze]
episode: 4
series: driver
concept: kinds
analogy_set: [car, bible, game]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 2
instructor_led: false
prerequisites: [ep01_driver_what_is_cexai]
tldr: "Ep 4: CEXAI kinds are typed labels for AI output -- 300+ types with schemas, builders, and quality gates -- turning untyped text into governed knowledge assets."
learning_outcomes:
  - id: lo01
    verb: Recall
    bloom_level: Remember
    statement: "Name 5 different CEXAI kinds from memory."
  - id: lo02
    verb: Explain
    bloom_level: Understand
    statement: "Explain why typed AI output is more valuable than untyped text."
  - id: lo03
    verb: Analyze
    bloom_level: Analyze
    statement: "Given 3 AI outputs, identify the most appropriate kind for each."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Remember
    outcome_ref: lo01
    prompt: "Which of these is a valid CEXAI kind?"
    options: ["smart_note", "knowledge_card", "ai_document", "brain_file"]
    correct: [1]
  - id: a02
    type: short_answer
    bloom_level: Understand
    outcome_ref: lo02
    prompt: "In the library analogy: what happens when books have blank spines?"
  - id: a03
    type: multiple_choice
    bloom_level: Analyze
    outcome_ref: lo03
    prompt: "An AI-generated competitive analysis belongs to which kind?"
    options: ["prompt_template", "knowledge_card", "agent", "landing_page"]
    correct: [1]
tags: [course_module, video, driver, kinds, taxonomy, cexai]
related:
  - "[[ep01_driver_what_is_cexai]]"
  - "[[ep03_driver_twelve_pillars]]"
  - "[[ep05_driver_nuclei]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Ep 4, CEXAI Driver Series. Builds on Ep 1-3. Introduces kinds -- 300+ typed
labels making AI output machine-readable, searchable, composable. Target:
entrepreneur with months of unorganized ChatGPT output.

## [0:00-0:30] HOOK

[VISUAL: Text: "What if every AI output had a label that told any system
exactly what it is?"]

You have generated hundreds of AI outputs. Business plans. Analyses. Emails.

[VISUAL: Files cascade in -- all named "Untitled" or "output_final_v3".]

Where are they now? The problem is not memory. The problem is labels.

## [0:30-1:30] PROBLEM

[VISUAL: List builds on screen.]

**Untyped AI output is invisible.** A "business plan" in ChatGPT is just text.
No label. No structure. No machine knows what it is.

**Invisible output cannot be searched.** No type = no filter. Just a folder
of files with timestamps.

**Invisible output cannot compose.** Typed output feeds other artifacts
automatically. Untyped means manual paste -- every time.

[VISUAL: Library aisle. Every spine blank.]
[Speaker note: pause on blank spines. Do not fill the silence.]

A library where every book has a blank spine. CEXAI gives every book a spine.

## [1:30-3:00] CONCEPT

[VISUAL: "Kinds -- typed labels for every AI output."]

**Car.** Every component has a part number. The alternator is part 12345 with
exact specs. Kinds are part numbers for AI output. `knowledge_card`. `agent`.
`landing_page`. Exact. Findable. Composable.

**Bible.** A Psalm is not a Proverb is not a Gospel. Each has structure and
reading protocol. Kinds give AI output the same precision. A `scoring_rubric`
has different fields than a `system_prompt`. Both typed. Both readable.

**Game.** Inventory is typed. Sword (damage). Potion (effect). Scroll (spell).
You never confuse them because each has defined properties. Kinds are the
item classification for your AI inventory. 300+ types with stats.

[Speaker note: car for business. Bible for educators. Game for everyone else.]

## [3:00-5:00] DEMO

[VISUAL: Terminal. `kinds_meta.json` scrolling.]

This is the kind registry. 300 entries. Three examples:

`knowledge_card` -- P01 (Knowledge). Research briefs, competitive analyses.
Builder: 12 instruction files. Max: 4096 bytes. Required: id, kind, pillar.

`landing_page` -- P05 (Output). Product pages, opt-in pages. Different
builder, optimized for conversion. Max: 8192 bytes.

`agent` -- P02 (Model). The AI specialist itself. Purpose, tools, constraints.

[VISUAL: `python _tools/cex_doctor.py` on a knowledge_card.]
[Output: "H01-H06: PASS. 2847 bytes."]

Same type system. Different kinds. Same quality gates.

## [5:00-7:00] DEEP DIVE

[VISUAL: Triangle: 8F (HOW) + 12P (WHERE) + Kinds (WHAT).]

The CEXAI triad. **8F** = HOW every artifact gets built. **12 Pillars** =
WHERE every artifact lives. **Kinds** = WHAT it is.

Every artifact: built by 8F, living in a pillar, labeled by a kind.

A `system_prompt` lives in P03. A `quality_gate` in P11. A `workflow` in P12.
Pillar = domain. Kind = type. Together: zero ambiguity.

Kinds compose. A `knowledge_card` feeds a `system_prompt`. A `scoring_rubric`
governs a `quality_gate`. The system is a typed graph. Every edge is a known
relationship. That is the X in CEXAI -- Exchange.

## [7:00-8:30] EXERCISE

[VISUAL: White slide.]

Think about the last five AI outputs you generated this week.

[VISUAL: Table builds.]

Competitive analysis? `knowledge_card`. Instructions for AI tone? `system_prompt`.
Reusable post template? `prompt_template`. Content workflow? `workflow`.
Opt-in page? `landing_page`.

Five outputs. Five kinds. Now imagine each has a quality score, required
fields, and a builder that produces it better next time.

[Speaker note: pause after each label. Let them match their own work.]

With kinds: searchable, composable, governed. Every time.

## [8:30-9:30] RECAP

[VISUAL: Three bullets.]

**1.** Kinds are typed labels. 300+ types with schema, builder, quality gates.

**2.** Types enable search, composition, governance. Typed compounds. Untyped
evaporates. The label is the entire value.

**3.** The CEXAI triad: 8F builds it. 12P organizes it. Kinds label it.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Open `.cex/kinds_meta.json`. Pick five kinds that match your business.
Ep 5: the 7 specialists who build these kinds -- each driven by a sin.

## Accessibility Notes

- 4.5:1 contrast (WCAG 2.2 AA). Captions required (WCAG 1.2.2).
- No color-only signals (WCAG 1.4.1). Speaker notes: production-only.

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|---|---|---|
| L1 | 3-question survey | End of video |
| L2 | Items a01-a03 | After video |
| L3 | "Named 5 outputs with kinds?" | 14 days |
| L4 | Cohort reporting | 90 days |

## Related Artifacts

| Artifact | Relationship | Score |
|---|---|---|
| [[ep01_driver_what_is_cexai]] | upstream | 0.71 |
| [[ep03_driver_twelve_pillars]] | upstream | 0.66 |
| [[ep05_driver_nuclei]] | downstream | 0.62 |
| [[p01_kc_8f_pipeline]] | related | 0.44 |
| [[n00_course_module_manifest]] | related | 0.31 |
