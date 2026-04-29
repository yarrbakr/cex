---
id: ep10_mechanic_zero_to_brain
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
  - ep01_mechanic_typed_knowledge_layer
  - ep02_mechanic_8f_every_time
tldr: "Mechanic capstone: clone -> validate -> bootstrap -> first build -> first crew. Every command reproducible. You leave with a running CEXAI instance and a committed artifact."
learning_outcomes:
  - id: lo01
    verb: Apply
    bloom_level: Apply
    statement: "Apply cex_setup_validator.py to audit a fresh environment and resolve all FAIL items before first CEXAI run."
  - id: lo02
    verb: Apply
    bloom_level: Apply
    statement: "Apply cex_bootstrap.py to configure brand identity and verify propagation across 7 nuclei via --check flag."
  - id: lo03
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze the 8F trace output from cex_run.py to identify which stage produced the artifact and what quality score F7 GOVERN assigned."
  - id: lo04
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate a 3-nucleus crew run by inspecting git log and .cex/runtime/signals/ to confirm the handoff chain completed."
  - id: lo05
    verb: Create
    bloom_level: Create
    statement: "Create a CEXAI instance with >= 1 committed artifact and >= 1 verified crew signal, producing git log as evidence."
assessment_items:
  - id: a01
    type: code_challenge
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Run `python _tools/cex_setup_validator.py`. How many FAIL items? Run --fix and re-run to confirm all resolve to OK."
  - id: a02
    type: code_challenge
    bloom_level: Apply
    outcome_ref: lo02
    prompt: "Run `python _tools/cex_bootstrap.py --check`. If exit 1, complete bootstrap. Re-run --check and confirm exit 0."
  - id: a03
    type: analysis
    bloom_level: Analyze
    outcome_ref: lo03
    prompt: "Run `python _tools/cex_run.py 'competitive analysis for my market' --dry-run`. What score does F7 GOVERN project? Which gates pass?"
  - id: a04
    type: analysis
    bloom_level: Evaluate
    outcome_ref: lo04
    prompt: "After the crew run, check `git log --oneline -5` and `ls .cex/runtime/signals/`. How many signals? What is the status field in each?"
  - id: a05
    type: application_task
    bloom_level: Create
    outcome_ref: lo05
    prompt: "Run /mission on a real problem in your domain. Paste `git log --oneline -3` showing >= 1 commit with quality score."
tags: [course_module, video, mechanic, capstone, jarvis, build, cexai, devops, full_lifecycle, crew]
related:
  - "[[ep01_mechanic_typed_knowledge_layer]]"
  - "[[ep02_mechanic_8f_every_time]]"
  - "[[ep10_driver_build_jarvis]]"
  - "[[ex_lifecycle_engineer_mode]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Mechanic capstone. Driver ep10 covered WHY (compound intelligence, JARVIS). This
episode covers HOW: every command, every flag, every output, reproducible on any
machine. Think DevOps pipeline: validate runtime, apply config, deploy first service,
run integration test. Kirkpatrick L3 -- success is a git log showing >= 1 artifact
and >= 1 crew signal, not quiz recall.

## [0:00-0:30] HOOK

[VISUAL: Split terminal. Left: empty repo. Right: `git log --oneline`, 4 commits.]

In 10 minutes that left terminal becomes the right one. Five commands:

```bash
git clone https://github.com/GatoaoCubo/cex.git && cd cex
python _tools/cex_setup_validator.py
python _tools/cex_bootstrap.py
python _tools/cex_run.py "build a competitive analysis for my market"
python _tools/cex_crew.py run competitive_scan --execute
```

Not a tutorial. A deployment script. Let's run it.

## [0:30-1:30] PROBLEM

[VISUAL: Dependency graph: 10 apps, 5 API keys, 0 shared memory.]

The fragmented AI stack is a known infrastructure failure. Copilot, ChatGPT,
Perplexity, Notion AI -- each stateless, each isolated. The fix is the pattern
you already know: single source of truth, typed interfaces, version control, CI gates.

[VISUAL: IaC analogy -- Terraform state file <-> CEXAI git repo.]

Infrastructure as Code solved "where does config live?" CEXAI solves "where does
AI knowledge live?" Same answer: version control, schema, lint step.

## [1:30-3:00] CONCEPT

[VISUAL: 4-layer stack diagram.]

The CEXAI stack:

| Layer | Component | DevOps analog |
|-------|-----------|---------------|
| Schema (P06) | 301 kinds in kinds_meta.json | Type system / Protobuf |
| Pipeline (8F) | F1->F8, F7 gate >= 8.0 | CI/CD with lint gate |
| Agents (N01-N07) | 7 nuclei, sin lenses | Microservices + service mesh |
| Persistence (git) | Every artifact committed | Deployment history |

N+1 artifact reads git history of 1..N. Context compounds. Day 90 != Day 1.

## [3:00-5:00] DEMO -- Clone to First Build

[VISUAL: Full-screen terminal. Commands typed live.]

**Step 1: Clone + inspect**
```bash
git clone https://github.com/GatoaoCubo/cex.git && cd cex
ls -d N0*/   # 7 nuclei, 12 pillars each -- 84 directories
```

**Step 2: Validate prerequisites**
```bash
python _tools/cex_setup_validator.py
# [OK] python >= 3.11  [OK] git >= 2.40  [OK] pyyaml
# [FAIL] ANTHROPIC_API_KEY not set
export ANTHROPIC_API_KEY="sk-ant-..."
python _tools/cex_setup_validator.py  # All OK
```

**Step 3: Bootstrap**
```bash
python _tools/cex_bootstrap.py
# Prompts: brand name, one-liner, 3 values, personality
# [OK] brand_config.yaml written  [OK] 7 nuclei propagated
python _tools/cex_bootstrap.py --check  # exit 0 = live
```

**Step 4: First build**
```bash
python _tools/cex_run.py "build a competitive analysis for my market"
# F1 CONSTRAIN: kind=knowledge_card, pillar=P01, max=5120B
# F2 BECOME:    knowledge-card-builder (12 ISOs)
# F6 PRODUCE:   3847 bytes, density=0.89
# F7 GOVERN:    9.1/10. Gates: 7/7
# F8 COLLABORATE: saved. Compiled. Committed.
git log --oneline -1
# a1b2c3d [N01] knowledge_card: competitive analysis -- 9.1
```

[Speaker note: pause at git log. Artifact 1 of N. Compounding starts now.]

## [5:00-7:00] DEEP DIVE -- First Crew Run

[VISUAL: Terminal continues.]

```bash
python _tools/cex_crew.py list
# competitive_scan  (3 roles: researcher, analyst, reporter)
python _tools/cex_crew.py show competitive_scan
# Process: sequential. Handoff: a2a Task signal.
```

```bash
python _tools/cex_crew.py run competitive_scan --execute
# [crew] researcher -> [OK] knowledge_card committed (9.0)
# [crew] analyst    <- handoff received
# [crew] analyst    -> [OK] scoring_rubric committed (8.8)
# [crew] reporter   <- handoff received
# [crew] reporter   -> [OK] knowledge_card committed (9.1)
# [crew] COMPLETE -- 3 artifacts, gate passed (min 8.0, actual 9.0)
```

Verify the integration test:
```bash
git log --oneline -4
# 3e2f1a0 [N05] scoring_rubric: competitive scan -- 8.8
# b4c3d2e [N01] knowledge_card: scan report -- 9.1
# a1b2c3d [N01] knowledge_card: researcher output -- 9.0
# 0f9e8d7 [N01] knowledge_card: initial analysis -- 9.1
ls .cex/runtime/signals/
# signal_n01_*.json  signal_n05_*.json  signal_n01_report_*.json
```

Three nuclei. Three artifacts. Three signals. One crew. One git history that all
future artifacts will inherit via F3 INJECT.

## [7:00-8:30] EXERCISE

[VISUAL: Three-column checklist.]

Run now. Pause video if needed. Commands are reproducible.

**Validate (2 min)**
```bash
python _tools/cex_setup_validator.py --fix
python _tools/cex_bootstrap.py --check  # must exit 0
```

**Build (3 min)**
```bash
python _tools/cex_run.py "build a [YOUR TOPIC] analysis"
git log --oneline -1  # one commit = success
```

**Crew (5 min)**
```bash
python _tools/cex_crew.py run competitive_scan --execute
git log --oneline -4
ls .cex/runtime/signals/
```

Success criteria: all validator items OK + exit 0 bootstrap + >= 1 artifact commit +
>= 1 signal file. Capstone gate: submit git log + signals listing.

## [8:30-9:30] RECAP

| Layer | Deployed | Verified by |
|-------|----------|-------------|
| Schema | 301 kinds | cex_setup_validator.py |
| Pipeline | 8F, F7 gate | F7 GOVERN output |
| Agents | N01+N05 active | crew run log |
| Persistence | git commits | git log --oneline |

DevOps parallel: `cex_setup_validator.py` = `terraform validate`,
`cex_bootstrap.py` = `terraform apply`, F7 GOVERN = CI lint gate (blocks < 8.0).

Each new artifact inherits context from all prior commits via F3 INJECT.
Artifact 100 is 100x richer than artifact 1. Not metaphor -- it is the N+1
inheritance model. Mechanic tier complete.

Architect tier: design a custom nucleus, define its sin lens, wire to N07,
publish first Exchange contribution.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex + three tier badges.]

```
git star   -- github.com/GatoaoCubo/cex
git fork   -- add your nucleus, your kinds
git push   -- contribute to the Exchange
```

Repo is open source. Methodology is free. The brain you just deployed is yours.
Build your JARVIS. See you in Tier 3.

## Accessibility Notes

- 4.5:1 contrast on terminal overlays (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- Terminal recordings: transcript alternative required (WCAG 1.2.1)
- [OK]/[FAIL] text labels used alongside color (no color-only signals)

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a05 | Immediately after |
| L3 Behavior | Submit git log + signals listing | 48h post-watch |
| L4 Results | Cohort artifact count at Day 30 (target >= 20) | 30-day close |

Capstone gate: >= 1 artifact commit + >= 1 signal file unlocks Architect tier.
Max 2 attempts; tutor review on third.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ep01_mechanic_typed_knowledge_layer]] | upstream prerequisite | 0.72 |
| [[ep02_mechanic_8f_every_time]] | upstream prerequisite | 0.70 |
| [[ep10_driver_build_jarvis]] | driver sibling | 0.85 |
| [[ex_lifecycle_engineer_mode]] | concept reference | 0.68 |
| [[p01_kc_8f_pipeline]] | concept reference | 0.55 |
| [[n00_course_module_manifest]] | registry | 0.31 |
