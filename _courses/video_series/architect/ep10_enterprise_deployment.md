---
id: ep10_architect_enterprise_deployment
kind: course_module
pillar: P05
nucleus: n04
title: "Enterprise Deployment -- From Evaluation to Organization-Wide AI Brain"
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
tldr: "Architect finale: pilot->team->dept->enterprise deployment phases, 90-day governance roadmap, change management playbook, and ROI timeline for CTOs certifying CEXAI as organizational infrastructure."
learning_outcomes:
  - id: lo01
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate 85% AI project failure root causes against CEXAI's governance model to determine which failure modes the typed artifact system structurally prevents."
  - id: lo02
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate a 90-day deployment roadmap by assessing milestone sequencing, governance checkpoint placement, and risk exposure at each phase transition."
  - id: lo03
    verb: Create
    bloom_level: Create
    statement: "Create a change management plan that identifies at least 3 organizational resistance vectors and maps a mitigation tactic to each using the ADKAR model."
  - id: lo04
    verb: Create
    bloom_level: Create
    statement: "Create an organization-specific 90-day CEXAI deployment plan with 3 milestones, governance checkpoints, and a projected ROI timeline anchored to measurable business metrics."
  - id: lo05
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate the 10-episode Architect series as a complete knowledge asset by mapping each episode concept to a deployment phase in a production CEXAI rollout."
assessment_items:
  - id: a01
    type: analysis
    bloom_level: Evaluate
    outcome_ref: lo01
    prompt: "Gartner reports 85% of AI projects fail before reaching production. Select 3 failure modes from the list (no shared context, no governance gate, no version history, tool fragmentation, no rollback, no team onboarding). For each, write one sentence explaining which CEXAI mechanism structurally prevents it and cite the relevant artifact kind or pillar."
  - id: a02
    type: analysis
    bloom_level: Evaluate
    outcome_ref: lo02
    prompt: "Review the 90-day deployment roadmap in the Demo section. Identify the highest-risk phase transition (pilot->team, team->department, or department->enterprise). Write a paragraph justifying your choice and propose one governance checkpoint that reduces the identified risk."
  - id: a03
    type: application_task
    bloom_level: Create
    outcome_ref: lo03
    prompt: "Map your organization to the ADKAR model (Awareness, Desire, Knowledge, Ability, Reinforcement). For each stage, identify one resistance vector specific to your team and one CEXAI artifact or process that addresses it. Minimum: 3 stages covered."
  - id: a04
    type: application_task
    bloom_level: Create
    outcome_ref: lo04
    prompt: "Draft your 90-day CEXAI deployment plan. Required fields: Phase 1 (Days 1-30): pilot team size, target nucleus, success metric. Phase 2 (Days 31-60): department scope, governance gate threshold, team training artifact. Phase 3 (Days 61-90): enterprise rollout trigger, ROI measurement method, certification milestone. Submit as a structured document, not bullet points."
  - id: a05
    type: short_answer
    bloom_level: Evaluate
    outcome_ref: lo05
    prompt: "You are presenting CEXAI to your board. In 3 sentences, explain why 10 episodes of structured knowledge (now committed to your repo) are more valuable than 10 months of ad-hoc AI tool usage. Use the N+1 inheritance argument and at least one ROI figure from the series."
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

Finale of the 10-episode CEXAI Architect Series. Target learner is a CTO or enterprise
architect who has completed the Driver and Mechanic tiers and is now ready to deploy
CEXAI across their organization. This episode does not introduce new system concepts --
it assembles the deployment decision framework CTOs need: phasing, governance, change
management, and ROI measurement.

Kirkpatrick target: L4 (Results). Success is not quiz completion -- it is a submitted
90-day deployment plan with named milestones and measurable business metrics. The
capstone gate for Architect certification is this plan, peer-reviewed by a certified
CEXAI Architect.

Bloom range: Evaluate (judge governance models, deployment phases, ROI arguments)
+ Create (produce the deployment plan, change management playbook).

Cognitive load: 4 concepts in 10 minutes (deployment phases, governance checkpoints,
change management framework, ROI timeline). Analogy density is minimal per curriculum
annealing -- CTOs at this tier engage with enterprise system patterns directly.

## [0:00-0:30] HOOK

[VISUAL: Black screen. Single line of text fades in: "85% of AI projects never
reach production. Yours will."]
[Tone: quiet, direct. No music. Board-room confidence.]

You've seen the system. You've built with it. You've certified your technical team.

[VISUAL: Org chart fades in. 3 nodes lit: Pilot team. Then it expands: department,
then enterprise. Nodes light progressively.]

Now let's deploy it across your organization -- not as a tool, but as infrastructure.

## [0:30-1:30] PROBLEM

[VISUAL: Gartner stat rendered in board-room slide format. "85% of AI projects:
piloted but never producted."]
[Tone: grounded in enterprise data, not fear.]

The failure modes are well-documented. Gartner, McKinsey, MIT Sloan have named them:

[VISUAL: 6 failure modes, one per line, building as spoken.]

No shared context. No governance gate. No version history. Tool fragmentation.
No rollback. No team onboarding.

[VISUAL: Each failure mode gets a red X. Then each X replaced by a green CEXAI
artifact kind: knowledge_card, quality_gate, git commit, kinds_meta.json,
nucleus_def, agent_card.]

CEXAI does not solve these with policy. It solves them structurally. Every artifact
is typed, gated, versioned, and owned by a named nucleus. The architecture prevents
the failure modes that kill 85% of AI initiatives -- before your teams even start.

## [1:30-3:00] CONCEPT

[Tone: enterprise architecture clarity. Four phases, each a decision boundary.]

Four deployment phases. Each is a governance checkpoint, not just a calendar milestone.

[VISUAL: 4-phase swimlane. Builds left to right as spoken.]

**Phase 1: Pilot (Days 1-30)**
One team. One nucleus. One use case. Measure: first committed artifact with quality
score >= 8.0. Goal: prove the pipeline runs in YOUR environment with YOUR data.
Do not skip. Skipping pilot is how 85% begins.

**Phase 2: Team (Days 31-60)**
3-5 teams. 2-3 nuclei. Cross-team knowledge_card sharing via git. Governance gate:
cex_doctor.py exits 0 on all artifacts. Goal: shared memory compounds across teams.
Change management begins here -- this is where resistance appears first.

**Phase 3: Department (Days 61-90)**
Full department. All 7 nuclei. Quality gate floor raised to 8.5. ROI first measured.
Certification path open: Mechanic -> Architect. Goal: department operates as a single
AI brain with governed knowledge exchange.

**Phase 4: Enterprise (Day 90+)**
Full organization. nucleus_models.yaml tuned per division. exchange contributions
published. Sovereignty policy active. The AI brain is organizational infrastructure --
not a vendor dependency.

[Speaker note: frame each phase as a decision boundary, not a time deadline. Some
organizations take 45 days for Phase 1. That is correct behavior.]

## [3:00-5:00] DEMO

[Tone: CTO-level. No syntax tutorial. The demo is the governance artifact itself.]
[VISUAL: A deployment roadmap document -- not a terminal. Board-ready.]

**The 90-Day CEXAI Deployment Roadmap**

| Day | Milestone | Governance Checkpoint | Success Signal |
|-----|-----------|----------------------|----------------|
| 1 | Repo cloned, validator passes | cex_setup_validator.py all OK | Exit 0 |
| 7 | Pilot artifact committed | quality score >= 8.0 | git log + score |
| 14 | 10 artifacts committed | cex_doctor.py 0 FAIL | doctor report |
| 30 | Pilot review gate | Architect review of 10 artifacts | Gate decision |
| 45 | 3 teams onboarded | Shared knowledge_card in P01 | Cross-team git log |
| 60 | Department knowledge graph | cex_index.py coverage > 60% | Index report |
| 75 | First Exchange contribution | Published artifact, peer score | Exchange entry |
| 90 | Enterprise governance live | sovereignty_policy.yaml active | Policy file |

[VISUAL: Milestone markers on timeline. Phase boundaries visible at Day 30, 60, 90.]

Each milestone has: a named owner, a tool that validates it, and a signal that
confirms it. Nothing is subjective. The governance checkpoints are machine-verifiable.

[Speaker note: the Day 30 Pilot Review Gate is the most important. Most failed
enterprise AI rollouts skipped the equivalent step. If the pilot does not pass,
you do not proceed. This is not a soft recommendation -- it is the architecture.]

## [5:00-7:00] DEEP DIVE

[Tone: the part most deployment guides skip. Change management is the actual work.]
[VISUAL: ADKAR model rendered as a 5-step staircase. Each step labeled.]

Technology deployments fail at the human layer, not the technical layer. The
CEXAI system architecture is sound -- the failure vector is adoption.

**ADKAR in a CEXAI Deployment**

| Stage | What It Means Here | CEXAI Artifact That Helps |
|-------|-------------------|--------------------------|
| Awareness | Why does typed AI knowledge matter? | ep01-ep10 video series (this series) |
| Desire | What is the personal benefit for each team? | /mentor command: ROI calculator per role |
| Knowledge | How do we use 8F + kinds + nuclei day-to-day? | Mechanic tier certification path |
| Ability | Can teams actually produce quality artifacts? | quality_gate + cex_doctor.py feedback loop |
| Reinforcement | What sustains the behavior after month 1? | git history: compounding curve is visible |

[VISUAL: Two lines. Flat: "Tool adoption without reinforcement." Exponential:
"CEXAI with git-compounding reinforcement."]

The reinforcement stage is where CEXAI has structural advantage over traditional
AI tool rollouts: the compounding curve is visible in git log. Teams see artifact
N+1 is richer than N. The system rewards continued use with accelerating returns.
That is not a policy -- it is the architecture.

[VISUAL: Three resistance vectors rendered as blockers on the swimlane.]

**The 3 Resistance Vectors (and their structural mitigations)**

1. **"Another tool to learn"** -- Mitigation: driver series is 10 x 10-min videos.
   Onboarding fits one afternoon. No consultants. No licenses. The repo is the course.

2. **"AI quality is unpredictable"** -- Mitigation: F7 GOVERN gate. Every artifact
   gets a score. No artifact below 8.0 ships. Teams see the gate, not the AI model.
   Quality becomes a property of the system, not the individual prompt.

3. **"We will lose institutional knowledge when people leave"** -- Mitigation:
   git is permanent. Every committed knowledge_card survives team turnover. The
   brain stays when the person leaves. This argument resonates most with CTOs.

[Speaker note: the third resistance vector closes most enterprise objections.
Present it last. Let it land.]

## [7:00-8:30] EXERCISE

[Tone: the deliverable that earns certification. Not optional.]
[VISUAL: Three-panel document form. Each panel corresponds to one phase.]

Right now. Pause the video.

Draft your 90-day CEXAI deployment plan. Three milestones required:

**Milestone 1 (Day 30 -- Pilot Gate)**
- Team size: [your pilot team]
- Target nucleus: [N01 / N03 / N04 -- pick one]
- Success metric: [artifact count + minimum quality score]
- Governance checkpoint: [who reviews? what tool?]

**Milestone 2 (Day 60 -- Department Gate)**
- Department scope: [which division goes next?]
- Knowledge graph target: [which kinds will dominate P01?]
- Training artifact: [Mechanic certification path or internal workshop?]
- Gate threshold: [quality floor you commit to]

**Milestone 3 (Day 90 -- Enterprise Gate)**
- Rollout trigger: [what event authorizes full-org deployment?]
- ROI measurement: [cost per knowledge artifact vs. previous AI spend]
- Certification milestone: [first Architect-certified team member named]
- Sovereignty declaration: [sovereignty_policy.yaml committed to main branch]

Submit this plan as your Architect capstone artifact. It will be peer-reviewed
by a certified CEXAI Architect. Rubric minimum: 8.0. Plan accepted: certification
issued. Plan returned: one revision cycle allowed, then tutor review.

[Speaker note: this is not homework. This IS the certification. The plan is the
evidence that the learner can operate at Architect tier.]

## [8:30-9:30] RECAP

[Tone: earned. Series complete. Ten episodes, one system, one organization.]
[VISUAL: All 10 episode titles render as a timeline. Each lights up as mentioned.]

Ten episodes. One system. Your organization's competitive advantage.

[VISUAL: Driver tier badge lights. Three key concepts: 8F, 12P, 300+ kinds.]

**Driver tier** taught you the language: 8F pipeline, 12 pillars, 300+ typed
artifact kinds. You learned how a typed AI brain thinks.

[VISUAL: Mechanic tier badge lights. Three key concepts: clone, build, crew.]

**Mechanic tier** taught you the tooling: clone, validate, bootstrap, build,
crew. You learned how to operate a running CEXAI instance.

[VISUAL: Architect tier badge lights. Three key concepts: governance, deployment, sovereignty.]

**Architect tier** taught you the deployment decision framework: phased rollout,
governance checkpoints, change management, ROI measurement, certification path.
You learned how to make CEXAI organizational infrastructure -- not a personal tool.

[VISUAL: Single line. "N+1 artifact inherits context of 1 through N."]

Every artifact your organization commits becomes infrastructure for the next.
Day 90 is not the end. Day 90 is when the compounding curve becomes irreversible.

## [9:30-10:00] CTA

[Tone: open-source generosity. One concrete next step. No pitch.]
[VISUAL: github.com/GatoaoCubo/cex -- Architect certification badge.]

Get certified. Star the repo. Build your organization's AI brain.

[VISUAL: Three tier badges, all three lit: Driver (complete), Mechanic (complete),
Architect (complete for those submitting today).]

Submit your 90-day plan. Earn your Architect certification.
Share your first Exchange contribution.

The system is open source. The methodology is yours. The brain you build is
your organization's sovereign AI infrastructure -- not a vendor dependency,
not a subscription risk. Yours.

github.com/GatoaoCubo/cex

## Accessibility Notes

- 4.5:1 contrast on all slide and overlay text (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required on all segments (WCAG 1.2.2)
- Swimlane diagrams: text-equivalent table provided (WCAG 1.1.1)
- ADKAR staircase: labeled with text, not color-only (WCAG 1.4.1)
- Compounding curve chart: axis labels + data table alternative (WCAG 1.4.5)
- 90-day roadmap table: column headers declared (WCAG 1.3.1)

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a05 | Immediately after |
| L3 Behavior | 90-day plan draft submitted | Within 7 days |
| L4 Results | Cohort artifact count + quality scores at Day 30, 60, 90 | Phase gates |

Capstone gate: 90-day deployment plan reviewed by certified CEXAI Architect.
Score >= 8.0 issues Architect certification. Max 1 revision before tutor review.
L4 measurement: compare organization's artifact quality score average at Day 30
vs. Day 90 (target: >= +0.5 average quality improvement across the cohort).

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
