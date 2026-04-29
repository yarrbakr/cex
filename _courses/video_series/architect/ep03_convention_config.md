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
tldr: "12 pillars = Rails conventions for AI knowledge. Every artifact has a schema-declared home. Convention eliminates naming decisions, reduces onboarding friction, and scales team coordination without tribal knowledge."
learning_outcomes:
  - id: lo01
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze an AI team's file structure to quantify naming-decision overhead and identify pillar-mapping gaps."
  - id: lo02
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze how the 12-pillar convention reduces coordination cost as team headcount scales from 3 to 30."
  - id: lo03
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate whether a proposed AI knowledge architecture meets the convention-over-configuration threshold using the 12P compliance audit rubric."
  - id: lo04
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate onboarding time-to-productivity for new AI team members using a convention-first vs. ad-hoc structure."
assessment_items:
  - id: a01
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo01
    prompt: "Your AI team produces 40 artifacts per sprint. Estimate naming decisions per artifact (file name, folder, tag, label). What is the weekly decision overhead? Where does it compound?"
  - id: a02
    type: scenario
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "A team of 5 scales to 20. Without pillar conventions, coordination messages scale O(n^2). With 12P: each team member routes independently to the correct pillar. Estimate message reduction at n=20."
  - id: a03
    type: rubric_evaluation
    bloom_level: Evaluate
    outcome_ref: lo03
    prompt: "Audit your org's AI artifact storage against the 12-pillar rubric: (1) Does every artifact type have exactly one home? (2) Is pillar assignment schema-enforced or manual? (3) How long does a new hire take to find a specific artifact type? Score 0-3 per criterion."
  - id: a04
    type: case_analysis
    bloom_level: Evaluate
    outcome_ref: lo04
    prompt: "Compare two onboarding scenarios: (A) new hire given a flat folder of 800 AI files; (B) new hire given a 12P-structured repo with cex_doctor.py. Estimate time-to-first-contribution for each. What is the convention dividend?"
tags: [course_module, video, roteiro, architect, twelve_pillars, convention_over_configuration, cto, scaling, cexai]
related:
  - "[[ep03_driver_twelve_pillars]]"
  - "[[ep03_mechanic_twelve_pillar_model]]"
  - "[[ep01_architect_typed_knowledge_system]]"
  - "[[ep04_architect_kinds_at_scale]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Episode 3, CEXAI Architect Series. CTOs scaling AI teams. The driver tier explained
the 12 drawers. The mechanic tier showed schema contracts. This tier frames the
12-pillar system as a Rails-class convention: opinionated, enforced, cost-reducing at
scale. Decision fatigue is an O(n^2) coordination tax that compounds with headcount.

## [0:00-0:30] HOOK

[VISUAL: Slack thread. 27 messages: "Where should the agent spec go?"]

Your AI team made 50 naming decisions today. Where does the agent spec live -- model/,
agents/, specs/, ai/? Who decides?

[VISUAL: "50 decisions x 5 engineers = 250 micro-decisions/day"]

250 chances to diverge. Rails solved this in 2004. Spring Boot in 2014.
AI knowledge management has not been solved -- until now.

## [0:30-1:30] PROBLEM

[VISUAL: Three failure modes as incident retrospectives. Tone: clinical.]

**Naming Entropy.** Three engineers, three conventions: `agent-card.md`, `AgentSpec.yaml`,
`model_config.json`. Same concept, three locations. Retrieval precision: 0%.

**Onboarding Friction.** New senior hire, Day 1: "Where are prompt templates?"
Week 2: builds their own folder. You now have four conventions.

[VISUAL: Graph: "Convention count vs. team headcount." Exponential curve.]

**Coordination Tax.** Without shared taxonomy, coordination scales O(n^2):
every pair negotiates placement independently. n=10: 45 pairs. n=20: 190. n=30: 435.
The tax compounds until the system collapses into a search-dependent mess.

[SPEAKER NOTE: pause on 435. Let it land.]

## [1:30-3:00] CONCEPT

[Tone: confident, architectural.]

Rails (2004): stop configuring, start conforming. Controllers have one home. Learn it
once, never decide again. CEXAI applies the same principle to AI knowledge:

```
Rails                  CEXAI
app/controllers/  ==>  P02_model/    # agents
app/models/       ==>  P06_schema/   # data contracts
app/views/        ==>  P05_output/   # deliverables
config/           ==>  P09_config/   # settings
db/               ==>  P10_memory/   # persistence
```

Spring Boot equivalent: `kind:` in frontmatter declares pillar. `cex_doctor.py` enforces.
Declare intent; system routes. No meeting, no negotiation.

Microservice analogy: each pillar = bounded context + schema contract. Any runtime
(Claude, Gemini, Codex, Ollama) routes correctly -- convention is machine-readable,
not tribal knowledge.

12 pillars. One architectural decision. Zero artifact-time decisions.

## [3:00-5:00] DEMO

[VISUAL: New hire scenario. Day 1. Real terminal.]
[Tone: narrated walkthrough. Screen recording pace.]

Task: "Find all prompt templates for the sales pipeline." New hire, Day 1.

Convention-first (12P):
```bash
ls N02_marketing/P03_prompt/
# p03_pt_sales_qualification.md  p03_pt_discovery_call.md
```
[VISUAL: Elapsed: 12 seconds.]

Ad-hoc:
```bash
find . -name "*prompt*" -o -name "*template*" | grep -i sales
# 847 results, 23 directories, 3 naming conventions. Confidence: 0%.
```
[VISUAL: Elapsed: 47 minutes. Slack: "Anyone know where...?"]

Convention dividend: 47 min recovered per onboarding query. New hires ask
8-12 orientation questions in week 1 -- that is 6-10 hours of senior time, at current rates.

```bash
python _tools/cex_doctor.py
# PASS  p03/p03_pt_sales_qualification.md  kind=prompt_template  pillar=P03
# FAIL  root/agent_config.yaml             kind=agent  requires P02_model/
```

[SPEAKER NOTE: FAIL = system arbitrates. No meeting needed.]

## [5:00-7:00] DEEP DIVE

[VISUAL: Scaling cost table builds row by row.]
[Tone: analytical. Let the numbers do the work.]

**Coordination Cost: O(n^2) ad-hoc vs. O(1) with convention**

| Team | Ad-hoc pairs | With 12P | Hrs saved/sprint |
|------|-------------|----------|-----------------|
| 3 | 3 | 0 | +3 |
| 10 | 45 | 0 | +45 |
| 20 | 190 | 0 | +190 |

[SPEAKER NOTE: each pair = ~1hr/sprint of taxonomy negotiation. Convention = zero. That IS the ROI.]

**Three Convention Dividends:**

**Retrieval.** Knowledge cards in `P01_knowledge/` -- typed namespace. Precision scales
with corpus. Ad-hoc precision degrades with corpus.

**Automation.** `cex_doctor.py`, `cex_compile.py`, `cex_evolve.py` operate against
pillar conventions. They do not discover -- they know. No LLM calls to navigate.

**Cross-team portability.** N01_intelligence and N02_marketing both use `P01_knowledge/`.
A marketing knowledge card is retrievable by the intelligence nucleus, no migration.
The namespace IS the integration contract -- schema-first API design.

[VISUAL: Fractal diagram: N00_genesis center, N01-N07 mirroring 12 pillars.]

301 kinds. 12 pillars. 7 nuclei. Same namespace. Convention = system-level interoperability.

## [7:00-8:30] EXERCISE

[VISUAL: White slide. Executive audit prompt appears.]
[Tone: direct. One minute of silence after the question.]

**The Convention Audit. 15 minutes. Three questions.**

Open your org's AI artifact storage.

**Q1 -- Naming entropy:** How many naming conventions exist for the same concept?
(agent definition, prompt template, knowledge doc -- count variants)

**Q2 -- Placement confidence:** Ask a team member to find a specific artifact they did not create.
Under 60 sec = convention exists. Over 5 min = convention does not exist.

**Q3 -- Onboarding tax:** How many orientation questions does a new AI hire ask in week 1?
Each question is a convention missing from writing.

| Score | Diagnosis |
|-------|-----------|
| 3/3 | Convention-first. Ready to scale. |
| 2/3 | Partial. High onboarding debt. |
| 1/3 | Ad-hoc. Tax compounding now. |
| 0/3 | Deficit. Scaling will break this. |

[SPEAKER NOTE: silence after rubric. Let them score themselves.]

## [8:30-9:30] RECAP

[VISUAL: Three executive bullets appear one at a time. Pace: deliberate.]
[Tone: authoritative. This is the board-meeting version.]

**1. Convention eliminates O(n^2) coordination tax.**
Naming decisions scale quadratically without shared taxonomy.
Rails proved it at the framework level. 12 pillars, decided once, eliminate
250 micro-decisions per engineer per day.

**2. Machine-readable convention enables zero-LLM automation.**
`kind:` routes every artifact. `cex_doctor.py` enforces at compile time.
Tools that know the schema index, score, and evolve without LLM calls.
O(1) retrieval vs. O(n) search.

**3. Convention is your scaling contract.**
At 3 engineers: optional. At 10: expensive to add. At 20: migration required.
Adopt before the quadratic curve steepens. Cost: one repo restructure + one
`cex_doctor.py` run.

## [9:30-10:00] CTA

[Tone: CTO to CTO. Peer framing.]

Scored below 2 on the audit: repo is open source, tool is free, migration is a
directory restructure.

Episode 4: 301 typed kinds. How 5 words resolve to an exact schema in under
one second, and why that matters at 50 artifacts per sprint.

github.com/GatoaoCubo/cex -- in the description.

## Accessibility Notes

- 4.5:1 contrast on slides and terminal overlays (WCAG 2.2 AA, SC 1.4.3)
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
| [[ep03_driver_twelve_pillars]] | sibling (driver tier) | 0.82 |
| [[ep03_mechanic_twelve_pillar_model]] | sibling (mechanic tier) | 0.80 |
| [[ep01_architect_typed_knowledge_system]] | upstream | 0.71 |
| [[ep04_architect_kinds_at_scale]] | downstream | 0.68 |
| [[n00_course_module_manifest]] | related | 0.31 |
