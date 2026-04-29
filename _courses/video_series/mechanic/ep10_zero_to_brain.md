---
id: p05_cm_ep10_mechanic_zero_to_brain
kind: course_module
pillar: P05
nucleus: n04
title: "From Zero to AI Brain -- Full Setup Walkthrough"
version: 1.0.0
quality: null
tier: mechanic
language: en
module_number: 10
course: cexai_video_series
domain: build_jarvis
difficulty: intermediate
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, code, text]
bloom_levels: [Apply, Analyze, Evaluate, Create]
episode: 10
series: mechanic
concept: build_jarvis
analogy_set: [full_stack, iac, devops_pipeline]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 3
instructor_led: false
prerequisites:
  - p05_cm_ep01_mechanic_typed_knowledge_layer
  - p05_cm_ep02_mechanic_8f_every_time
tldr: "Mechanic capstone: clone -> validate -> bootstrap -> first build -> first crew. Every command reproducible. You leave with a running CEXAI instance and a committed artifact."
learning_outcomes:
  - id: lo01
    verb: Apply
    bloom_level: Apply
    statement: "Apply cex_setup_validator.py to resolve all FAIL items in a fresh environment."
  - id: lo02
    verb: Apply
    bloom_level: Apply
    statement: "Apply cex_bootstrap.py to configure brand and verify propagation via --check exit 0."
  - id: lo03
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze the 8F trace from cex_run.py to identify F7 GOVERN stage output and quality score."
  - id: lo04
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate a 3-nucleus crew run using git log and .cex/runtime/signals/ to confirm handoff chain."
  - id: lo05
    verb: Create
    bloom_level: Create
    statement: "Create a running CEXAI instance with >= 1 committed artifact and >= 1 crew signal as evidence."
assessment_items:
  - id: a01
    type: code_challenge
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Run cex_setup_validator.py --fix. Confirm all OK."
  - id: a02
    type: code_challenge
    bloom_level: Apply
    outcome_ref: lo02
    prompt: "Run cex_bootstrap.py --check. Confirm exit 0."
  - id: a03
    type: analysis
    bloom_level: Analyze
    outcome_ref: lo03
    prompt: "Run cex_run.py --dry-run. What score does F7 GOVERN project?"
  - id: a04
    type: analysis
    bloom_level: Evaluate
    outcome_ref: lo04
    prompt: "After crew run: git log -4 + ls signals/. How many signals? Status field?"
  - id: a05
    type: application_task
    bloom_level: Create
    outcome_ref: lo05
    prompt: "Run /mission on real problem. Paste git log -3 with >= 1 commit + score."
tags: [course_module, mechanic, capstone, jarvis, devops, full_lifecycle, crew]
related:
  - "[[ep01_mechanic_typed_knowledge_layer]]"
  - "[[ep10_driver_build_jarvis]]"
  - "[[ex_lifecycle_engineer_mode]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Mechanic capstone. Driver ep10 covered WHY; this episode covers HOW. Every command
is reproducible. Analogy: DevOps pipeline -- validate runtime, apply config, deploy
first service, run integration test. Kirkpatrick L3: success = git log >= 1 artifact
+ >= 1 crew signal, not quiz recall.

## [0:00-0:30] HOOK

[VISUAL: Split terminal. Left: empty repo. Right: git log --oneline, 4 commits.]

In 10 minutes that left terminal becomes the right one.

```bash
git clone https://github.com/GatoaoCubo/cex.git && cd cex
python _tools/cex_setup_validator.py && python _tools/cex_bootstrap.py
python _tools/cex_run.py "build a competitive analysis for my market"
python _tools/cex_crew.py run competitive_scan --execute
```

Not a tutorial. A deployment script. Let's run it.

## [0:30-1:30] PROBLEM

[VISUAL: 10 apps, 5 API keys, 0 shared memory.]

Fragmented AI stack: Copilot, ChatGPT, Perplexity -- each stateless, each forgetting.
Infrastructure as Code solved "where does config live?" CEXAI solves "where does AI
knowledge live?" Same answer: version control + typed interfaces + lint gate.

## [1:30-3:00] CONCEPT

[VISUAL: 4-layer stack. Each layer = one DevOps analog.]

| Layer | CEXAI | DevOps analog |
|-------|-------|---------------|
| Schema | 301 kinds, kinds_meta.json | Type system / Protobuf |
| Pipeline | 8F, F7 gate >= 8.0 | CI/CD lint gate |
| Agents | N01-N07, 7 sin lenses | Microservices mesh |
| Persistence | git commits per artifact | Deployment history |

N+1 artifact reads history of 1..N via F3 INJECT. Context compounds. Day 90 != Day 1.

## [3:00-5:00] DEMO -- Clone to First Build

[VISUAL: Full-screen terminal. Real output, no cuts.]

```bash
git clone https://github.com/GatoaoCubo/cex.git && cd cex
python _tools/cex_setup_validator.py
# Fix FAIL: export ANTHROPIC_API_KEY="sk-ant-..."

python _tools/cex_bootstrap.py   # interactive: brand, one-liner, values, tone
python _tools/cex_bootstrap.py --check  # exit 0 = live

python _tools/cex_run.py "build a competitive analysis for my market"
# F1 CONSTRAIN: kind=knowledge_card, pillar=P01, max=5120B
# F7 GOVERN:    9.1/10. Gates: 7/7
# F8 COLLABORATE: saved. Compiled. Committed.
git log --oneline -1
# a1b2c3d [N01] knowledge_card: competitive analysis -- 9.1
```

[Pause. Artifact 1 of N. Compounding starts now.]

## [5:00-7:00] DEEP DIVE -- First Crew Run

[VISUAL: crew run = integration test for the full stack.]

```bash
python _tools/cex_crew.py run competitive_scan --execute
# [crew] researcher -> [OK] knowledge_card (9.0)
# [crew] analyst    -> [OK] scoring_rubric (8.8)
# [crew] reporter   -> [OK] knowledge_card (9.1)
# [crew] COMPLETE -- 3 artifacts, gate passed (actual 9.0)

git log --oneline -4 && ls .cex/runtime/signals/
# 3 commits (N01, N05, N01) + 3 signal files
```

3 nuclei. 3 artifacts. 3 signals. Future artifacts inherit this history via F3 INJECT.

## [7:00-8:30] EXERCISE

[VISUAL: Checklist. Pause video and run each block.]

```bash
# Validate + Bootstrap (2 min)
python _tools/cex_setup_validator.py --fix
python _tools/cex_bootstrap.py --check   # exit 0 required

# Build (3 min) -- replace with your domain
python _tools/cex_run.py "build a [YOUR TOPIC] analysis"
git log --oneline -1

# Crew (5 min)
python _tools/cex_crew.py run competitive_scan --execute
git log --oneline -4 && ls .cex/runtime/signals/
```

Success: validator all OK + bootstrap exit 0 + >= 1 commit + >= 1 signal.
Capstone gate: submit git log + signals listing to unlock Architect tier.

## [8:30-9:30] RECAP

| Layer | Deployed | DevOps analog |
|-------|----------|---------------|
| Schema | 301 kinds | type system |
| Pipeline | 8F, F7 >= 8.0 | CI lint gate |
| Agents | N01+N05 | microservices |
| Persistence | git commits | deploy history |

N+1 artifact reads 1..N via F3 INJECT. Context compounds. Mechanic complete.
Architect tier: custom nucleus + Exchange contribution.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex + tier badges (Driver done, Mechanic done, Architect next).]

Star. Fork. Push. Repo is open source. Methodology is free. Brain is yours.

github.com/GatoaoCubo/cex -- Build your JARVIS. See you in Tier 3.

## Accessibility Notes

- 4.5:1 contrast on terminal overlays (WCAG 2.2 AA, SC 1.4.3)
- Closed captions + transcript alternative for all recordings (WCAG 1.2.1-1.2.2)
- [OK]/[FAIL] text labels alongside color (no color-only signals, WCAG 1.4.1)

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 | 3-question in-player survey | End of video |
| L2 | Assessment items a01-a05 | Immediately after |
| L3 | Submit git log + signals listing | 48h post-watch |
| L4 | Cohort artifact count at Day 30 (target >= 20) | 30-day close |

Gate: >= 1 artifact commit + >= 1 signal unlocks Architect tier. Max 2 attempts.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ep01_mechanic_typed_knowledge_layer]] | upstream prerequisite | 0.72 |
| [[ep02_mechanic_8f_every_time]] | upstream prerequisite | 0.70 |
| [[ep10_driver_build_jarvis]] | driver sibling | 0.85 |
| [[ex_lifecycle_engineer_mode]] | concept reference | 0.68 |
| [[p01_kc_8f_pipeline]] | concept reference | 0.55 |
| [[n00_course_module_manifest]] | registry | 0.31 |
