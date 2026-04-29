---
id: ep03_architect_convention_config
kind: course_module
pillar: P05
nucleus: n04
title: "Episode 03 Architect: Convention Over Configuration"
version: 1.0.0
quality: null
tier: architect
language: en
module_number: 3
course: cexai_video_series
domain: twelve_pillars_convention
difficulty: advanced
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text]
episode: 3
series: architect
concept: twelve_pillars
analogy_set: [rails_conventions, spring_boot, microservice_namespaces]
bloom_levels: [Analyze, Evaluate]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 3
instructor_led: false
prerequisites: [ep01_architect_typed_knowledge_system]
tldr: "12 pillars = Rails conventions for AI knowledge. Convention eliminates naming decisions, reduces onboarding friction, scales team coordination without tribal knowledge."
learning_outcomes:
  - id: lo01
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze an AI team's file structure to quantify naming-decision overhead and identify pillar-mapping gaps."
  - id: lo02
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze how 12P convention reduces coordination cost as team scales from 3 to 30."
  - id: lo03
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate a proposed AI knowledge architecture against the convention-over-configuration threshold using the 12P audit rubric."
  - id: lo04
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate onboarding time-to-productivity: convention-first vs. ad-hoc structure."
assessment_items:
  - id: a01
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo01
    prompt: "40 artifacts/sprint. Estimate naming decisions per artifact (file name, folder, tag). What is weekly overhead? Where does it compound?"
  - id: a02
    type: scenario
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "Team of 5 scales to 20. Without 12P, coordination scales O(n^2). Estimate pair-count reduction at n=20 with convention."
  - id: a03
    type: rubric_evaluation
    bloom_level: Evaluate
    outcome_ref: lo03
    prompt: "Audit your AI storage: (1) one home per artifact type? (2) schema-enforced or manual? (3) time-to-find for non-creator? Score 0-3 per criterion."
  - id: a04
    type: case_analysis
    bloom_level: Evaluate
    outcome_ref: lo04
    prompt: "Scenario A: flat 800-file folder. Scenario B: 12P repo + cex_doctor.py. Estimate time-to-first-contribution each. What is the convention dividend?"
tags: [course_module, video, roteiro, architect, twelve_pillars, convention_over_configuration, cto, scaling, cexai]
related:
  - "[[ep03_driver_twelve_pillars]]"
  - "[[ep03_mechanic_twelve_pillar_model]]"
  - "[[ep01_architect_typed_knowledge_system]]"
  - "[[ep04_architect_kinds_at_scale]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Ep3, CEXAI Architect. CTOs scaling AI teams. Driver tier = 12 drawers concept.
Mechanic tier = schema contracts. Architect tier = Rails-class convention: opinionated,
enforced, cost-reducing at scale. Decision fatigue is O(n^2). Convention is O(1).

## [0:00-0:30] HOOK

[VISUAL: Slack thread, 27 messages: "Where should the agent spec go?"]

Your team made 50 naming decisions today. model/, agents/, specs/, ai/ -- who decides?

[VISUAL: 50 decisions x 5 engineers = 250 micro-decisions/day]

Rails solved this in 2004. Spring Boot in 2014. AI knowledge management: now.

## [0:30-1:30] PROBLEM

**Naming Entropy.** Three engineers, three conventions: `agent-card.md`, `AgentSpec.yaml`,
`model_config.json`. Same concept, three locations. Retrieval: 0%.

**Onboarding Friction.** Day 1: "Where are prompt templates?" Week 2: builds own folder.
Four conventions now.

**Coordination Tax.** O(n^2): every pair negotiates placement. n=10: 45 pairs.
n=20: 190. n=30: 435. [SPEAKER NOTE: pause on 435.]

## [1:30-3:00] CONCEPT

Rails (2004): stop configuring, start conforming. One home per artifact type. CEXAI maps:

```
Rails                  CEXAI
app/controllers/  ==>  P02_model/    # agents
app/models/       ==>  P06_schema/   # data contracts
app/views/        ==>  P05_output/   # deliverables
config/           ==>  P09_config/   # settings
db/               ==>  P10_memory/   # persistence
```

Spring Boot: `kind:` in frontmatter declares pillar. `cex_doctor.py` enforces at
compile time. Declare intent; system routes. No meeting.

Microservice: each pillar = bounded context + schema contract. Any runtime routes
correctly. Convention is machine-readable, not tribal.

## [3:00-5:00] DEMO

Task: "Find sales prompt templates." New hire, Day 1.

Convention-first: `ls N02_marketing/P03_prompt/` -> 3 files. Elapsed: 12 sec.
Ad-hoc: `find . -name "*prompt*" | grep -i sales` -> 847 results, 23 dirs. Elapsed: 47 min.

Convention dividend: 47 min/query x 8-12 queries/week = 6-10 hrs senior time/hire.

```
python _tools/cex_doctor.py
PASS  p03/p03_pt_sales_qualification.md  kind=prompt_template  pillar=P03
FAIL  root/agent_config.yaml             kind=agent  requires P02_model/
```
FAIL = system arbitrates. No meeting.

## [5:00-7:00] DEEP DIVE

**Coordination Cost**

| Team | Ad-hoc pairs | 12P pairs | Hrs saved/sprint |
|------|-------------|-----------|-----------------|
| 3 | 3 | 0 | +3 |
| 10 | 45 | 0 | +45 |
| 20 | 190 | 0 | +190 |

[Each pair = ~1hr/sprint taxonomy negotiation. Convention = zero. That is the ROI.]

**Three Dividends:**
- **Retrieval.** Typed namespace. Precision scales with corpus; ad-hoc degrades.
- **Automation.** `cex_doctor.py`/`cex_compile.py`/`cex_evolve.py` know the schema. No LLM calls.
- **Portability.** N01+N02 share `P01_knowledge/`. Namespace = integration contract.

301 kinds, 12 pillars, 7 nuclei. Same namespace. Convention = interoperability.

## [7:00-8:30] EXERCISE

**Convention Audit. 15 minutes.**

Q1 -- Naming entropy: count naming variants for "agent definition", "prompt template",
"knowledge doc" in your storage.

Q2 -- Placement confidence: ask a team member to find an artifact they did not create.
Under 60 sec = convention exists. Over 5 min = does not exist.

Q3 -- Onboarding tax: count week-1 orientation questions from your last new hire.
Each = a missing written convention.

| Score | Diagnosis |
|-------|-----------|
| 3/3 | Convention-first. Ready to scale. |
| 2/3 | Partial. Onboarding debt accumulating. |
| 1/3 | Ad-hoc. Tax compounding now. |
| 0/3 | Scaling will break this. |

## [8:30-9:30] RECAP

**1.** Convention eliminates O(n^2) coordination tax. 12 pillars, decided once,
eliminate 250 micro-decisions/engineer/day.

**2.** Machine-readable convention enables zero-LLM automation. `kind:` routes.
`cex_doctor.py` enforces. O(1) retrieval vs O(n) search.

**3.** Convention is your scaling contract. At 3: optional. At 10: expensive to add.
At 20: migration required. Adopt before the curve steepens.

## [9:30-10:00] CTA

Scored below 2: repo is open source, tool is free, migration = directory restructure.

Ep4: 301 typed kinds. 5 words -> exact schema in under 1 second.
github.com/GatoaoCubo/cex -- in the description.

## Accessibility Notes

- 4.5:1 contrast on slides + terminal overlays (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only encoding in tables or rubric (WCAG 1.4.1)
- Code blocks: alt-text required in production

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 | In-player survey (clarity, relevance, action intent) | End of video |
| L2 | Assessment items a01-a04 | Immediately after |
| L3 | Convention audit submitted to cohort channel | 7 days |
| L4 | Onboarding time-to-first-contribution (cohort) | 30 days |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ep03_driver_twelve_pillars]] | sibling (driver) | 0.82 |
| [[ep03_mechanic_twelve_pillar_model]] | sibling (mechanic) | 0.80 |
| [[ep01_architect_typed_knowledge_system]] | upstream | 0.71 |
| [[ep04_architect_kinds_at_scale]] | downstream | 0.68 |
| [[n00_course_module_manifest]] | related | 0.31 |
