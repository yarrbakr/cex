---
id: ep08_driver_exchange
kind: course_module
pillar: P05
nucleus: n04
title: "Trade Your AI's Knowledge -- The Exchange (the X)"
version: 1.0.0
quality: null
tier: driver
language: en
module_number: 8
course: cexai_video_series
domain: exchange_marketplace
difficulty: intermediate
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text]
bloom_levels: [Apply, Evaluate]
episode: 8
series: driver
concept: exchange
analogy_set: [car, bible, game]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 2
instructor_led: false
prerequisites: [ep07_driver_git_intelligence]
tldr: "Ep 8: The X = Exchange -- a marketplace for typed AI intelligence. Typed artifacts are tradeable; untyped text is worthless. Collective cognition compounds the network."
learning_outcomes:
  - id: lo01
    verb: Describe
    bloom_level: Apply
    statement: "Describe how to publish a typed artifact to the Exchange using git push and cexai exchange list."
  - id: lo02
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate why typed knowledge has market value but untyped text does not, citing schema, quality score, and version history."
  - id: lo03
    verb: Explain
    bloom_level: Apply
    statement: "Explain the collective cognition network effect -- how artifact N benefits from artifacts 1 through N-1 in a shared repository."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Which two steps are required to publish a typed artifact to the Exchange?"
    options: ["git push to a shared repo", "cexai exchange list", "Delete frontmatter", "Convert to plain text"]
    correct: [0, 1]
  - id: a02
    type: short_answer
    bloom_level: Evaluate
    outcome_ref: lo02
    prompt: "A competitor shares a ChatGPT export -- plain text, no schema, no quality score. You have a knowledge_card with quality 9.0. Which is more tradeable and why?"
  - id: a03
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo03
    prompt: "The collective cognition network effect means:"
    options: ["Each artifact gets slower as the repo grows", "Artifact N benefits from context built by artifacts 1 through N-1", "You need fewer artifacts over time", "Only the newest artifact has value"]
    correct: [1]
tags: [course_module, video, driver, exchange, marketplace, collective_cognition, typed_knowledge, cexai]
related:
  - "[[kc_collective_cognition_exchange]]"
  - "[[p11_cm_exchange_marketplace]]"
  - "[[p01_kc_cex_as_digital_asset]]"
  - "[[ep07_driver_git_intelligence]]"
  - "[[ep09_driver_multi_runtime]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Ep 8, CEXAI Driver Series. X = Exchange. Target: entrepreneur who has built
typed artifacts since Ep 1 and asks "who else benefits?" Prereq: Ep 7
(git as intelligence; git push is a knowledge operation).

## [0:00-0:30] HOOK

[VISUAL: Black screen. Text: "What if someone would PAY for your best AI analysis?"]

You built a competitive analysis last month. Typed. Quality 9.1. Validated.
Committed. Sitting in your repo. Someone else builds the same analysis today
-- from scratch, paying tokens, getting a worse result.

What if that knowledge could move?

## [0:30-1:30] PROBLEM

[VISUAL: Three words: ISOLATED. DUPLICATED. WASTED.]

Every brain builds in isolation. Your analysis stays in your repo. Someone
across the planet solved the same problem last week. Zero exchange. Every
organization re-invents the same compliance framework alone, every time.

There is no marketplace for AI intelligence. Yet. That changes with the X.

## [1:30-3:00] CONCEPT

[VISUAL: "The X in CEXAI = Exchange."]

**Car.** Used car market works because every car has a VIN, service history,
safety rating -- STRUCTURED. Raw AI output: no VIN, no history. Nobody buys
that. A knowledge_card with quality 9.0 and a schema is the VIN.

**Bible.** 66 books "in"; others "out". TYPED (gospel, epistle), REVIEWED
(councils), GOVERNED (consensus). The Exchange does this: kinds = genres,
quality gates = councils, repo = canon.

**Game.** Sell only IDENTIFIED, APPRAISED, TRADEABLE items. Raw output =
vendor trash. Typed KC with quality score = legendary item. CEXAI kinds =
identified items. Exchange = auction house.

[Speaker note: entrepreneurs -- car. Educators -- bible. Developers -- game.]

## [3:00-5:00] DEMO

[VISUAL: Terminal split -- Machine A / Machine B.]

Machine A: knowledge_card, quality 9.0. `git push origin main`. Three seconds.

Machine B: `git pull origin main`. File appears.
`python _tools/cex_doctor.py` -- "PASS. Quality 9.0. Schema valid."

That brain absorbed your competitive analysis. Not a PDF -- a typed, validated,
version-controlled asset that integrates immediately with their 8F pipeline.

[VISUAL: "Recorded consultation becomes reusable agent."]

Consultant records one hour with a domain expert. 8F converts transcript to
`knowledge_card` cluster + `workflow` + `system_prompt`. Expert knowledge:
typed. Tradeable. Consultation fee pays once. Asset earns indefinitely.

## [5:00-7:00] DEEP DIVE

Three properties make typed knowledge tradeable:

**Schema.** kind + pillar + domain declared. Any CEXAI instance imports
without integration. No schema: no trust. No market.

**Quality score.** Six hard gates + peer review. Score = provenance.
Raw text: no score, no way to distinguish brilliant from hallucinated.

**Version history.** Git commits = changelog. That is due diligence.

[VISUAL: Compound interest graph. Y: value. X: artifacts in repo.]

Collective cognition: artifact N injected into N+1's context. N+1 produces
better output than N could alone. N+1 enriches N+2. Exponential compounding.

Every `pull` absorbs upstream work. Every `push` contributes downstream.
More contributors = higher quality floor for everyone.

## [7:00-8:30] EXERCISE

[VISUAL: White slide.]

Stop the video. Think about one AI output from the last 90 days.

[VISUAL: Three questions. Two-second pause each.]

Does it have a kind? -- Typed or raw text?

Does it have a quality score? -- Validated or "looks good to me"?

Does it have a version history? -- Can someone trace how it evolved?

[Speaker note: silence after the third. Do not fill it.]

Yes to all three: you have an asset. Tradeable now.
No to any: knowledge evaporating when you close the tab.

[VISUAL: "Typed = asset. Untyped = liability."]

Exercise: take that output. Run 8F. Give it a kind, schema, quality gate.
First Exchange-ready artifact by end of this session.

## [8:30-9:30] RECAP

[VISUAL: Three bullets.]

**1.** The X = Exchange. AI knowledge moves between brains at git speed.

**2.** Types make knowledge tradeable. Scores make it trustworthy. History
makes it auditable. Remove any one: no market.

**3.** Collective cognition: every artifact you contribute raises the quality
floor for every connected brain. Compounds with every commit.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Ep 9: CEXAI brain on ANY AI provider. Claude today, Gemini tomorrow, local
model next week. Same artifacts. Zero lock-in. Open-source. Free. See you
in Episode 9.

## Accessibility Notes

- 4.5:1 contrast (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only signals (WCAG 1.4.1)
- Speaker notes: production-only

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a03 | Immediately after |
| L3 Behavior | "Published an artifact to shared repo?" check-in | 14 days |
| L4 Results | Cohort Exchange activity report | 90-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[kc_collective_cognition_exchange]] | upstream | 0.68 |
| [[p11_cm_exchange_marketplace]] | upstream | 0.60 |
| [[ep07_driver_git_intelligence]] | prerequisite | 0.55 |
| [[p01_kc_cex_as_digital_asset]] | related | 0.52 |
| [[ep09_driver_multi_runtime]] | downstream | 0.50 |
| [[n00_course_module_manifest]] | related | 0.31 |
