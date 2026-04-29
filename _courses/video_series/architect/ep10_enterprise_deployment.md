---
id: ep10_architect_enterprise_deployment
kind: course_module
pillar: P05
nucleus: n04
title: "Enterprise Deployment -- From Evaluation to Org-Wide AI Brain"
version: 1.0.0
quality: null
tier: architect
language: en
module_number: 10
course: cexai_video_series
domain: build_jarvis
difficulty: advanced
duration_minutes: 10
format: video_10min
cohort_mode: cohort_based
content_format: [video, text, interactive]
bloom_levels: [Evaluate, Create]
episode: 10
series: architect
concept: build_jarvis
analogy_set: [enterprise_rollout, change_management, digital_transformation]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 4
instructor_led: false
prerequisites: [ep09_architect_runtime_sovereignty]
tldr: "Architect finale: 4-phase deployment, 90-day governance roadmap, ADKAR change management, ROI timeline for CTOs."
learning_outcomes:
  - id: lo01
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate a 90-day deployment roadmap by assessing milestone sequencing, governance checkpoints, and phase-transition risk."
  - id: lo02
    verb: Create
    bloom_level: Create
    statement: "Create a change management plan with 3 resistance vectors and ADKAR-mapped mitigations."
  - id: lo03
    verb: Create
    bloom_level: Create
    statement: "Create an org-specific 90-day CEXAI deployment plan with milestones, governance checkpoints, and ROI timeline."
assessment_items:
  - id: a01
    type: analysis
    bloom_level: Evaluate
    outcome_ref: lo01
    prompt: "Identify the highest-risk phase transition in the 90-day roadmap. Justify and propose one governance checkpoint."
  - id: a02
    type: application_task
    bloom_level: Create
    outcome_ref: lo02
    prompt: "Map your org to ADKAR. For 3 stages: one resistance vector + one CEXAI artifact that addresses it."
  - id: a03
    type: application_task
    bloom_level: Create
    outcome_ref: lo03
    prompt: "Draft 90-day plan. Phase 1: pilot team, nucleus, metric. Phase 2: dept scope, gate. Phase 3: rollout trigger, ROI method."
tags: [course_module, video, architect, capstone, enterprise, deployment, governance, cexai]
related:
  - "[[ep09_architect_runtime_sovereignty]]"
  - "[[ep10_mechanic_zero_to_brain]]"
  - "[[ep10_driver_build_jarvis]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Architect finale. Target: CTO ready for org-wide deployment. No new concepts
-- this is the decision framework: phasing, governance, change management, ROI.

## [0:00-0:30] HOOK

[VISUAL: "85% of AI projects never reach production. Yours will."]

You've seen the system. Built with it. Now deploy it as infrastructure.

## [0:30-1:30] PROBLEM

[VISUAL: Six failure modes -> each replaced by a CEXAI kind.]

No shared context -> knowledge_card. No governance -> quality_gate. No version
history -> git commit. Tool fragmentation -> kinds_meta.json. No rollback ->
git revert. No onboarding -> agent_card.

CEXAI solves these structurally. Typed, gated, versioned, owned.

## [1:30-3:00] CONCEPT

[VISUAL: 4-phase swimlane.]

**Phase 1 -- Pilot (D1-30):** One team, one nucleus, one use case.
Gate: first artifact quality >= 8.0. Skipping pilot starts the 85%.

**Phase 2 -- Team (D31-60):** 3-5 teams, 2-3 nuclei. Shared knowledge_cards.
Gate: cex_doctor.py 0 FAIL. Resistance appears here -- ADKAR begins.

**Phase 3 -- Department (D61-90):** All 7 nuclei. Quality floor 8.5.
ROI first measured. Certification path: Mechanic -> Architect.

**Phase 4 -- Enterprise (D90+):** Config tuned per division. Exchange
contributions published. Sovereignty active. Infrastructure, not tool.

## [3:00-5:00] DEMO

[VISUAL: Deployment roadmap table.]

| Day | Milestone | Checkpoint | Signal |
|-----|-----------|-----------|--------|
| 7 | Pilot artifact committed | quality >= 8.0 | git log |
| 14 | 10 artifacts | cex_doctor 0 FAIL | report |
| 30 | Pilot gate | Architect review | pass/fail |
| 45 | 3 teams onboarded | Shared KC in P01 | cross-team log |
| 60 | Dept graph live | cex_index > 60% | index report |
| 90 | Enterprise governance | sovereignty_policy active | policy file |

Every milestone: named owner, validating tool, machine-verifiable signal.
Day 30 is the critical gate. Fail -> do not proceed.

## [5:00-7:00] DEEP DIVE

[VISUAL: ADKAR staircase.]

| ADKAR Stage | CEXAI Response |
|-------------|----------------|
| Awareness | Driver series (this series) |
| Desire | /mentor ROI calculator |
| Knowledge | Mechanic certification |
| Ability | quality_gate feedback loop |
| Reinforcement | git log: compounding visible daily |

**3 Resistance Vectors:**

1. "Another tool" -- 10 x 10-min videos. One afternoon. No consultants.

2. "AI quality unpredictable" -- F7 gate. Nothing below 8.0 ships.

3. "Knowledge leaves with people" -- git is permanent. Brain stays.

## [7:00-8:30] EXERCISE

[VISUAL: 3-panel plan template.]

Draft your 90-day plan now.

**M1 (Day 30):** Team size / target nucleus / success metric

**M2 (Day 60):** Dept scope / quality floor / training artifact

**M3 (Day 90):** Rollout trigger / ROI method / first certified name

Submit as capstone. Peer-reviewed. Score >= 8.0: Architect certified.

## [8:30-9:30] RECAP

**Driver:** How a typed AI brain thinks.
**Mechanic:** How to build and operate it.
**Architect:** How to deploy it as organizational infrastructure.

N+1 inherits 1 through N. Day 90: compounding becomes irreversible.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Get certified. Star the repo. Build your organization's AI brain.
Open source. Methodology yours. Brain sovereign.

## Accessibility Notes

- 4.5:1 contrast (WCAG 2.2 AA). Captions required (WCAG 1.2.2).
- Tables have text equivalents (WCAG 1.1.1). No color-only signals.

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|---|---|---|
| L1 | 3-question survey | End of video |
| L2 | Items a01-a03 | After video |
| L3 | 90-day plan submitted | 7 days |
| L4 | Quality score D30 vs D90 | Phase gates |

## Related Artifacts

| Artifact | Relationship | Score |
|---|---|---|
| [[ep09_architect_runtime_sovereignty]] | prerequisite | 0.80 |
| [[ep10_mechanic_zero_to_brain]] | sibling | 0.85 |
| [[ep10_driver_build_jarvis]] | sibling | 0.82 |
| [[p01_kc_8f_pipeline]] | related | 0.55 |
| [[n00_course_module_manifest]] | related | 0.31 |
