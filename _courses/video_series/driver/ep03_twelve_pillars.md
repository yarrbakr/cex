---
id: ep03_driver_twelve_pillars
kind: course_module
pillar: P05
nucleus: n04
title: "12 Drawers for Everything -- The 12 Pillars"
version: 1.0.0
quality: null
tier: driver
language: en
module_number: 3
course: cexai_video_series
domain: twelve_pillars_organization
difficulty: beginner
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text]
bloom_levels: [Understand, Apply]
episode: 3
series: driver
concept: twelve_pillars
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
tldr: "Episode 3: The 12 Pillars are 12 fixed drawers for ALL AI output -- convention over configuration means the system decides where things go, not you."
learning_outcomes:
  - id: lo01
    verb: List
    bloom_level: Remember
    statement: "List at least 6 of the 12 pillars by name."
  - id: lo02
    verb: Explain
    bloom_level: Understand
    statement: "Explain the drawer analogy and why convention over configuration reduces cognitive load."
  - id: lo03
    verb: Classify
    bloom_level: Apply
    statement: "Classify 3 AI outputs into the correct pillar."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Remember
    outcome_ref: lo01
    prompt: "Which pillar holds AI agent definitions?"
    options: ["P01 Knowledge", "P02 Model", "P05 Output", "P12 Orchestration"]
    correct: [1]
  - id: a02
    type: short_answer
    bloom_level: Understand
    outcome_ref: lo02
    prompt: "Why does having fixed categories (pillars) make an AI brain more useful over time?"
  - id: a03
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo03
    prompt: "A pricing strategy document belongs in which pillar?"
    options: ["P01 Knowledge", "P06 Schema", "P11 Feedback", "P05 Output"]
    correct: [2]
tags: [course_module, video, roteiro, driver, twelve_pillars, organization, cexai]
related:
  - "[[p01_kc_8f_pipeline]]"
  - "[[p05_cm_ep01_driver_what_is_cexai]]"
  - "[[p05_cm_ep04_driver_kinds]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Episode 3, CEXAI Driver Series. Target: entrepreneur with an active AI habit, no filing
system for outputs. Episode 1 established what CEXAI is. This episode explains the
brain's internal organization: 12 fixed drawers, one per category of AI output.

## [0:00-0:30] HOOK

[VISUAL: Black screen. Text fades in: "What if every AI output had a perfect place to go -- and you could find it in seconds?"]
[Tone: quiet, deliberate. No music.]

Hundreds of AI outputs. Analyses. Strategies. Agent instructions. Pricing frameworks.
All in one folder called "AI stuff."

[VISUAL: Overflowing desk drawer.]

The junk drawer. It gets worse the smarter you get.

## [0:30-1:30] PROBLEM

[Tone: measured, building.]
[VISUAL: Three failure labels build on screen.]

**No retrieval.** You cannot find what you cannot categorize.

**No compounding.** March's analysis cannot inform October's if both live unnamed.

**No automation.** Tools cannot route outputs they cannot classify.

[VISUAL: "Organizations capture less than 20% of LLM value produced."]
[Speaker note: two-second pause. Callback to Episode 1 -- intentional.]

The missing layer is taxonomy. Twelve categories. That is the solution.

## [1:30-3:00] CONCEPT

[Tone: calm confidence. This is the reveal.]
[VISUAL: Title card: "12 Pillars. 12 Drawers. Every AI output fits in exactly one."]

Three analogies. Pick the one that clicks.

[VISUAL: Filing cabinet, 12 labeled drawers.]
**The Filing Cabinet.** Research goes in Knowledge. Agents go in Model. Prompts go
in Prompt. You do not decide -- the system decides. Convention over configuration.

[VISUAL: Car dashboard.]
**The Car.** P01 = GPS (Knowledge). P02 = engine (Model). P04 = fuel (Tools).
P05 = dashboard (Output). Twelve instruments. Ignore one and something fails.

[VISUAL: RPG inventory screen.]
**The Game.** P10 Memory = quest log. P12 Orchestration = active quest.
P07 Evaluation = stats screen. Everything sorted by type. Try playing without it.

[Speaker note: business owners -- cabinet. Ops-minded -- car. Creative/tech -- game.]

## [3:00-5:00] DEMO

[Tone: practical. Let the tools speak.]
[VISUAL: Terminal. 12 pillar folders in a CEXAI repo directory.]

[VISUAL: File `pricing_strategy.md` dropped into `P12_orchestration/`.]

Wrong drawer. Check it:

[VISUAL: `python _tools/cex_doctor.py pricing_strategy.md`]
[Output: "FAIL: pillar mismatch. kind=knowledge_card requires P01_knowledge/."]

[VISUAL: File moves to P01_knowledge/. Command reruns.]
[Output: "PASS. 94/100. p01_kc_pricing_strategy.md -- 3104 bytes, density 0.91"]

[Speaker note: the system knows. You do not decide.]

The doctor reads the kind. The kind declares the pillar. Convention, not configuration.

## [5:00-7:00] DEEP DIVE

[Tone: educational, never dry.]
[VISUAL: Pillar list builds one line at a time.]

P01 Knowledge -- research, facts. P02 Model -- agent definitions. P03 Prompt --
templates, system prompts. P04 Tools -- APIs, MCP servers. P05 Output --
deliverables. P06 Schema -- data contracts. P07 Evaluation -- quality rubrics.
P08 Architecture -- diagrams, decisions. P09 Config -- settings, flags.
P10 Memory -- entity memory, history. P11 Feedback -- quality gates.
P12 Orchestration -- workflows, coordination.

[VISUAL: Arrow from "8F pipeline" to "12 Pillars".]

Episode 2 showed HOW artifacts are built. The connection: 8F produces an artifact;
that artifact lands in one pillar. 8F is the factory. 12P is the warehouse.
F1 CONSTRAIN resolves the kind; the kind declares the pillar; the pillar is the drawer.

Episode 4: 300+ kinds -- the specific labels inside each drawer.

## [7:00-8:30] EXERCISE

[Tone: direct. Camera straight ahead.]
[VISUAL: White slide. Text appears as spoken.]

Open your last five AI conversations. For each output: which drawer?

[VISUAL: 12 pillar names as a plain list.]
[Speaker note: silence. Let them scan their memory.]

If you hesitate, that is the junk drawer revealing itself. When everything has a
type you never hesitate -- the system decides.

Most outputs cluster in three drawers: Knowledge, Output, Prompt. The other nine
are empty. Those nine are where compounding happens.

## [8:30-9:30] RECAP

[Tone: warm, confident.]
[VISUAL: Three bullets appear one at a time.]

**1.** 12 Pillars = 12 fixed categories for ALL AI output. Every artifact lives in
exactly one. No overlap, no gaps.

**2.** Convention over configuration. Kind declares pillar; system enforces it.
That is why retrieval works.

**3.** 8F builds it, 12P stores it. Pipeline and warehouse -- two halves of the same
brain. Episode 4: 300+ kinds, the labels inside each drawer.

## [9:30-10:00] CTA

[Tone: genuine. Not a pitch.]
[VISUAL: github.com/GatoaoCubo/cex]

If the filing cabinet clicked -- subscribe and hit the bell.

Episode 4: 300+ kinds. Five words map to an exact artifact type in under a second.
Open-source. Free. github.com/GatoaoCubo/cex -- in the description.
See you in Episode 4.

## Accessibility Notes

- 4.5:1 contrast on visual text (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only signals (WCAG 1.4.1)
- Pillar table requires text alternative for screen readers
- Speaker notes: production-only, never displayed

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a03 | Immediately after |
| L3 Behavior | "Classify 5 real outputs into pillars" check-in | 14 days post-watch |
| L4 Results | Cohort-level reporting | 90-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p05_cm_ep01_driver_what_is_cexai]] | upstream | 0.72 |
| [[p01_kc_8f_pipeline]] | related | 0.60 |
| [[p05_cm_ep04_driver_kinds]] | downstream | 0.58 |
| [[n00_course_module_manifest]] | related | 0.31 |
