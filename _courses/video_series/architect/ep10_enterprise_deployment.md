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
prerequisites:
  - ep01_architect_sovereignty_model
  - ep09_architect_certification_path
tldr: "Architect finale: pilot->team->dept->enterprise phases, 90-day governance roadmap, ADKAR change management, and ROI timeline for CTOs certifying CEXAI as organizational infrastructure."
learning_outcomes:
  - id: lo01
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate 85% AI project failure root causes against CEXAI governance model to identify which failure modes the typed artifact system structurally prevents."
  - id: lo02
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate a 90-day deployment roadmap by assessing milestone sequencing, governance checkpoint placement, and phase-transition risk exposure."
  - id: lo03
    verb: Create
    bloom_level: Create
    statement: "Create a change management plan identifying 3 organizational resistance vectors with ADKAR-mapped mitigation tactics."
  - id: lo04
    verb: Create
    bloom_level: Create
    statement: "Create an org-specific 90-day CEXAI deployment plan with 3 milestones, governance checkpoints, and ROI timeline anchored to measurable business metrics."
  - id: lo05
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate the Architect series as a complete knowledge asset by mapping each episode to a phase in a production CEXAI rollout."
assessment_items:
  - id: a01
    type: analysis
    bloom_level: Evaluate
    outcome_ref: lo01
    prompt: "3 failure modes from: no shared context, no governance gate, no version history, tool fragmentation, no rollback, no onboarding. For each: one sentence naming the CEXAI mechanism that prevents it + the artifact kind or pillar."
  - id: a02
    type: analysis
    bloom_level: Evaluate
    outcome_ref: lo02
    prompt: "Identify the highest-risk phase transition in the 90-day roadmap (pilot->team, team->dept, dept->enterprise). Justify in one paragraph. Propose one governance checkpoint that reduces it."
  - id: a03
    type: application_task
    bloom_level: Create
    outcome_ref: lo03
    prompt: "Map your org to ADKAR (Awareness, Desire, Knowledge, Ability, Reinforcement). For each stage: one resistance vector + one CEXAI artifact or process that addresses it. Min 3 stages."
  - id: a04
    type: application_task
    bloom_level: Create
    outcome_ref: lo04
    prompt: "Draft 90-day plan. Phase 1 (D1-30): pilot team size, target nucleus, success metric. Phase 2 (D31-60): dept scope, gate threshold, training artifact. Phase 3 (D61-90): rollout trigger, ROI method, certification milestone."
  - id: a05
    type: short_answer
    bloom_level: Evaluate
    outcome_ref: lo05
    prompt: "Board pitch: 3 sentences explaining why 10 committed episodes > 10 months of ad-hoc AI usage. Use N+1 inheritance argument + one ROI figure from the series."
tags: [course_module, video, architect, capstone, enterprise, deployment, governance, change_management, cexai, cto, roi]
related:
  - "[[ep01_architect_sovereignty_model]]"
  - "[[ep09_architect_certification_path]]"
  - "[[ep10_mechanic_zero_to_brain]]"
  - "[[ep10_driver_build_jarvis]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[p01_kc_cex_orchestration_architecture]]"
  - "[[n00_course_module_manifest]]"
  - "[[p05_cm_curriculum_video_series]]"
---

## Overview

Architect Series finale. Target: CTO or enterprise architect post-Mechanic tier,
ready for org-wide CEXAI deployment. No new system concepts -- this episode is
the deployment decision framework: phasing, governance, change management, ROI.
Kirkpatrick L4 target. Capstone gate: 90-day plan peer-reviewed by certified Architect.
Bloom: Evaluate (judge governance, phases, ROI) + Create (plan + change management).
4 concepts / 10 min: deployment phases, governance checkpoints, ADKAR, ROI timeline.

## [0:00-0:30] HOOK

[VISUAL: "85% of AI projects never reach production. Yours will."]
[Tone: board-room directness. No music.]

You've seen the system. Built with it. Certified your team.

[VISUAL: Org chart -- 3 nodes (pilot) expands to department, then enterprise.]

Now deploy it across your organization -- not as a tool, but as infrastructure.

## [0:30-1:30] PROBLEM

[VISUAL: Gartner stat. Board-ready slide format.]

Six documented failure modes: no shared context, no governance gate, no version
history, tool fragmentation, no rollback, no team onboarding.

[VISUAL: Each failure mode -> red X -> replaced by CEXAI kind:
knowledge_card, quality_gate, git commit, kinds_meta.json, nucleus_def, agent_card.]

CEXAI solves these structurally -- not with policy. Typed, gated, versioned, owned.
The architecture prevents the failure modes that kill 85% of AI initiatives.

## [1:30-3:00] CONCEPT

[VISUAL: 4-phase swimlane. Builds left to right.]

Four deployment phases, each a governance decision boundary:

**Phase 1 -- Pilot (Days 1-30):** One team. One nucleus. One use case.
Gate: first artifact quality >= 8.0. Do not skip. Skipping pilot starts the 85%.

**Phase 2 -- Team (Days 31-60):** 3-5 teams. 2-3 nuclei. Shared knowledge_cards
via git. Gate: cex_doctor.py 0 FAIL. Resistance appears here -- change management
begins now.

**Phase 3 -- Department (Days 61-90):** All 7 nuclei. Quality floor raised to 8.5.
ROI first measured. Certification path opens: Mechanic -> Architect.

**Phase 4 -- Enterprise (Day 90+):** nucleus_models.yaml tuned per division.
Exchange contributions published. Sovereignty policy active. Infrastructure, not tool.

[Speaker note: phases are decision boundaries, not deadlines. 45 days for Phase 1
is correct behavior for large orgs.]

## [3:00-5:00] DEMO

[VISUAL: Deployment roadmap table -- board-ready, not terminal.]

| Day | Milestone | Governance Checkpoint | Signal |
|-----|-----------|----------------------|--------|
| 1 | Repo cloned + validator passes | cex_setup_validator.py OK | Exit 0 |
| 7 | Pilot artifact committed | quality >= 8.0 | git log + score |
| 14 | 10 artifacts committed | cex_doctor.py 0 FAIL | doctor report |
| 30 | Pilot review gate | Architect review | Gate pass/fail |
| 45 | 3 teams onboarded | Shared knowledge_card in P01 | Cross-team log |
| 60 | Dept knowledge graph live | cex_index.py coverage > 60% | Index report |
| 75 | First Exchange contribution | Published artifact, peer score | Exchange entry |
| 90 | Enterprise governance live | sovereignty_policy.yaml active | Policy file |

Every milestone: named owner, validating tool, machine-verifiable signal.
Day 30 Pilot Gate is the critical gate. Fail it -> do not proceed. Architecture rule.

## [5:00-7:00] DEEP DIVE

[VISUAL: ADKAR 5-step staircase. Each step labeled.]
[Tone: the section most deployment guides skip.]

AI deployments fail at the human layer. CEXAI architecture is sound.
The failure vector is adoption.

| ADKAR Stage | CEXAI Response |
|-------------|----------------|
| Awareness | Driver series ep01-ep10 (this series) |
| Desire | /mentor ROI calculator per role |
| Knowledge | Mechanic tier certification path |
| Ability | quality_gate + cex_doctor.py feedback loop |
| Reinforcement | git log: compounding curve visible daily |

Reinforcement is CEXAI's structural advantage: teams see N+1 is richer than N.
The system rewards continued use with accelerating returns. Not policy -- architecture.

**3 Resistance Vectors + Structural Mitigations:**

1. "Another tool to learn" -- 10 x 10-min videos. One afternoon. No consultants.
   No licenses. The repo is the course.

2. "AI quality is unpredictable" -- F7 GOVERN gate. No artifact below 8.0 ships.
   Quality is a system property, not a prompt skill.

3. "We lose knowledge when people leave" -- git is permanent. Every knowledge_card
   survives turnover. The brain stays when the person leaves. [Pause here.]

## [7:00-8:30] EXERCISE

[VISUAL: 3-panel deployment plan template.]

Pause. Draft your 90-day CEXAI deployment plan now.

**Milestone 1 (Day 30 -- Pilot Gate):**
Team size / target nucleus / success metric / governance checkpoint

**Milestone 2 (Day 60 -- Department Gate):**
Department scope / knowledge graph target / training artifact / quality floor

**Milestone 3 (Day 90 -- Enterprise Gate):**
Rollout trigger / ROI measurement method / first Architect-certified name /
sovereignty_policy.yaml committed to main

Submit as Architect capstone. Peer-reviewed by certified CEXAI Architect.
Score >= 8.0: certification issued. One revision allowed, then tutor review.

## [8:30-9:30] RECAP

[VISUAL: All 10 episode titles light sequentially on a timeline.]

**Driver tier:** 8F pipeline, 12 pillars, 300+ kinds. How a typed AI brain thinks.
**Mechanic tier:** clone, validate, bootstrap, build, crew. How to operate it.
**Architect tier:** phased rollout, governance, ADKAR, ROI, certification. How to
deploy it as organizational infrastructure -- not a personal tool.

N+1 artifact inherits context of 1 through N. Day 90 is when compounding
becomes irreversible.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex -- all 3 tier badges lit.]

Get certified. Star the repo. Build your organization's AI brain.

Submit your 90-day plan. Earn Architect certification.
Share your first Exchange contribution.

Open source. Methodology yours. Brain sovereign.

github.com/GatoaoCubo/cex

## Accessibility Notes

- 4.5:1 contrast on all text overlays (WCAG 2.2 AA, SC 1.4.3)
- Closed captions on all segments (WCAG 1.2.2)
- Swimlane + roadmap table: text-equivalent tables provided (WCAG 1.1.1, 1.3.1)
- ADKAR staircase: text labels, not color-only (WCAG 1.4.1)
- Compounding curve: axis labels + data table alternative (WCAG 1.4.5)

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a05 | Immediately after |
| L3 Behavior | 90-day plan draft submitted | Within 7 days |
| L4 Results | Cohort avg quality score at Day 30 vs Day 90 (target +0.5) | Phase gates |

Capstone: plan peer-reviewed by certified CEXAI Architect. Score >= 8.0 = certified.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ep01_architect_sovereignty_model]] | upstream prerequisite | 0.75 |
| [[ep09_architect_certification_path]] | upstream prerequisite | 0.80 |
| [[ep10_mechanic_zero_to_brain]] | mechanic sibling | 0.85 |
| [[ep10_driver_build_jarvis]] | driver sibling | 0.82 |
| [[p01_kc_8f_pipeline]] | concept reference | 0.55 |
| [[p01_kc_cex_orchestration_architecture]] | concept reference | 0.50 |
| [[n00_course_module_manifest]] | registry | 0.31 |
| [[p05_cm_curriculum_video_series]] | series registry | 0.45 |
