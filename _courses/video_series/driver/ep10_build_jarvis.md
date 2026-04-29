---
id: ep10_driver_build_jarvis
kind: course_module
pillar: P05
nucleus: n04
title: "Your AI, Your Rules -- Build Your JARVIS"
version: 1.0.0
quality: null
tier: driver
language: en
module_number: 10
course: cexai_video_series
domain: build_jarvis
difficulty: intermediate
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text, code]
bloom_levels: [Analyze, Create, Evaluate]
episode: 10
series: driver
concept: build_jarvis
analogy_set: [car, bible, game]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 3
instructor_led: false
prerequisites: [ep09_driver_multi_runtime]
tldr: "Capstone: all 9 blocks assemble into JARVIS -- clone, create your first typed artifact, start the 90-day compounding curve."
learning_outcomes:
  - id: lo01
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze how 9 CEXAI building blocks compose into a complete AI brain."
  - id: lo02
    verb: Create
    bloom_level: Create
    statement: "Clone the repo and create your first typed artifact via /mission."
  - id: lo03
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate compounding value of 500 commits vs 90 days of disposable AI conversations."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Analyze
    outcome_ref: lo01
    prompt: "What changes when you wire 8F + 12P + 300 kinds together?"
    options:
      - "You get a faster ChatGPT"
      - "Each artifact inherits context from all prior artifacts"
      - "You need a different model per pillar"
      - "8F runs once per session"
    correct: [1]
  - id: a02
    type: application_task
    bloom_level: Create
    outcome_ref: lo02
    prompt: "Clone the repo. Run /mission 'competitive analysis for my market'. Paste git log output."
  - id: a03
    type: short_answer
    bloom_level: Evaluate
    outcome_ref: lo03
    prompt: "Colleague says 'ChatGPT is free.' Using N+1 inheritance, explain why artifact 500 beats conversation 500."
tags: [course_module, video, driver, capstone, jarvis, cexai]
related:
  - "[[ep01_driver_what_is_cexai]]"
  - "[[ep07_driver_git_intelligence]]"
  - "[[ep09_driver_multi_runtime]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Capstone. All 9 prior concepts are prerequisites. No new theory -- the
payload is assembly. Target: learner who understands the parts and needs
to start the engine.

## [0:00-0:30] HOOK

[VISUAL: "What if you could build your OWN AI -- not rent someone else's?"]

You know how it thinks (8F), stores (12P), creates (kinds), who works (nuclei),
how to check (CLI), how it remembers (git), shares (Exchange), runs (runtimes).

[VISUAL: 9 icons converge into one shape.]

Today you assemble them. Your JARVIS. Not rented. Yours.

## [0:30-1:30] PROBLEM

[VISUAL: Canyon. Left: "Using ChatGPT". Right: "Having your own AI".]

The gap feels like a canyon. Developers spend months building custom agents.
Non-technical people feel locked out.

[VISUAL: Canyon narrows. Nine bridges -- one per episode.]

You built 9 bridges. JARVIS is assembly, not invention.

## [1:30-3:00] CONCEPT

**Car.** Nine systems: engine (8F), transmission (12P), steering (kinds),
crew (nuclei), panel (CLI), navigation (git), road (Exchange), fuel (runtimes),
gauge (gates). Now drive. First trip: YOURS, not perfect.

**Bible.** Nine books studied. Now LIVE them. Your brain shapes how your
business thinks. One artifact per week = 52 decisions remembered.

**Game.** Leveled up 9 times. Final boss is not a monster -- it is starting.
Clone. One command. One commit. Boss defeated.

## [3:00-5:00] DEMO

[VISUAL: Full-screen terminal.]

Step 1. Clone.

```
git clone https://github.com/GatoaoCubo/cex.git && cd cex
```

[VISUAL: Directory tree. Seven nuclei. Twelve pillars each.]

Step 2. Mission.

```
/mission "build a competitive analysis for my market"
```

[VISUAL: 8F trace.]
F1 CONSTRAIN: kind=knowledge_card, pillar=P01
F6 PRODUCE: 2847 bytes, density 0.91
F7 GOVERN: 9.2/10. Gates: 6/6.
F8 COLLABORATE: committed.

Step 3. Verify.

```
git log --oneline
```

[VISUAL: `a1b2c3d [N01] knowledge_card: competitive analysis -- 9.2`]

One commit. Typed. Governed. Permanent. Artifact 2 inherits. Artifact 500
stands on top of.

## [5:00-7:00] DEEP DIVE

[VISUAL: Compounding curve.]

Day 1: 1 artifact. Week 1: 20. Month 1: 100 -- each inherits context of
the 99 before. Month 3: 500 commits. 500 quality gates passed.

[VISUAL: Two lines. A = flat: "ChatGPT (Day 501 resets)".
B = exponential: "CEXAI (Day 501 inherits 500 days)".]

Git commits are permanent memory. Each is a deposit earning compound
interest. The interest is context. N+1 is cheaper, faster, higher quality.

Value(artifact_N) = f(N x context_density)

You are building an appreciating asset. Disposable AI pays full price daily.

## [7:00-8:30] EXERCISE

[VISUAL: Three lines.]

Right now. Not after the video.

1. `git clone https://github.com/GatoaoCubo/cex.git`
2. Run one /mission on a real business problem.
3. `git log --oneline` -- your first commit is there.

[Speaker note: pause after "irreversible". Do not fill.]

Capstone gate: `git log` showing >= 1 commit. Score >= 8.0 unlocks Mechanic.

## [8:30-9:30] RECAP

[VISUAL: Three bullets.]

**1.** JARVIS is assembly, not invention. Nine episodes. Nine bridges. Done.

**2.** 1 artifact today becomes 500 in 90 days. N+1 inherits 1 through N.

**3.** Driver complete. Mechanic: wire 8F + nuclei end-to-end. Architect:
design sovereignty, certify, publish to the Exchange.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

The repo is open source. The methodology is free. The brain you build is
YOURS. Build your JARVIS. See you in Tier 2.

## Accessibility Notes

- 4.5:1 contrast (WCAG 2.2 AA). Captions required (WCAG 1.2.2).
- No color-only signals (WCAG 1.4.1). Terminal: transcript alternative.

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|---|---|---|
| L1 | 3-question survey | End of video |
| L2 | Items a01-a03 | After video |
| L3 | "Show your first git log" | 48 hours |
| L4 | Cohort artifact count | 30 + 90 days |

## Related Artifacts

| Artifact | Relationship | Score |
|---|---|---|
| [[ep01_driver_what_is_cexai]] | prerequisite | 0.72 |
| [[ep07_driver_git_intelligence]] | upstream | 0.68 |
| [[ep09_driver_multi_runtime]] | prerequisite | 0.62 |
| [[p01_kc_8f_pipeline]] | related | 0.55 |
| [[n00_course_module_manifest]] | related | 0.31 |
