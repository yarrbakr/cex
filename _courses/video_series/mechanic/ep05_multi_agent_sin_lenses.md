---
id: p05_cm_ep05_mechanic_multi_agent_sin_lenses
kind: course_module
pillar: P05
nucleus: n04
title: "Multi-Agent Sin Lenses -- Ep05 Mechanic"
version: 1.0.0
quality: null
tier: mechanic
language: en
module_number: 5
course: cexai_video_series
domain: multi_agent_orchestration
difficulty: intermediate
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text, code]
episode: 5
series: mechanic
concept: nuclei
analogy_set: [microservices, unix_philosophy, ant_colony]
bloom_levels: [Apply, Analyze]
kirkpatrick_level: 2
scorm_version: "none"
xapi_enabled: false
wcag_level: AA
instructor_led: false
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
prerequisites: [p05_cm_ep04_mechanic_typed_artifacts_at_scale]
tldr: "Ep05 Mechanic: crew system, dispatch protocol, 7 nuclei compose into multi-agent workflows via crew_template + role_assignment + team_charter."
learning_outcomes:
  - {id: lo01, verb: Apply, bloom_level: Apply, statement: "Apply cex_crew.py to list, inspect, and dry-run a composable crew."}
  - {id: lo02, verb: Analyze, bloom_level: Analyze, statement: "Analyze 3 crew topologies and select the correct one for a task profile."}
  - {id: lo03, verb: Apply, bloom_level: Apply, statement: "Apply RACI matrix to assign nucleus responsibilities without overlap."}
  - {id: lo04, verb: Analyze, bloom_level: Analyze, statement: "Analyze a product_launch crew to trace artifact handoffs across 4 roles."}
assessment_items:
  - {id: a01, type: multiple_choice, bloom_level: Apply, outcome_ref: lo01, prompt: "Which command shows resolved crew plan without LLM calls?", options: ["run --execute", "show product_launch", "list", "dispatch.sh solo"], correct: [1]}
  - {id: a02, type: short_answer, bloom_level: Analyze, outcome_ref: lo02, prompt: "4 roles, each needing prior output. Which topology? Justify."}
  - {id: a03, type: multiple_choice, bloom_level: Apply, outcome_ref: lo03, prompt: "Task: 'build artifact'. Responsible nucleus per RACI?", options: [N01, N02, N03, N07], correct: [2]}
  - {id: a04, type: code_trace, bloom_level: Analyze, outcome_ref: lo04, prompt: "product_launch: what does copywriter receive? What does it produce?"}
tags: [course_module, mechanic, nuclei, crew, dispatch, cexai]
related:
  - "[[p05_cm_ep04_mechanic_typed_artifacts_at_scale]]"
  - "[[p05_cm_ep06_mechanic_150_cli_commands]]"
  - "[[p12_ct_product_launch]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Ep05 Mechanic. Audience: developers. Prerequisite: Ep04 Mechanic. Moves from
"7 specialists exist" (Driver) to "how do you wire, dispatch, trace flow."
Core objects: `crew_template`, `role_assignment`, `team_charter`, `dispatch.sh`.

## [0:00-0:30] HOOK

[VISUAL: Terminal. crew_template.md expands into 4 role_assignment files with arrows.]

7 agents. Each biased differently. On purpose.

Sin lenses are optimization functions baked into each nucleus's system prompt.
N01 never stops at 3 sources. N05 never negotiates the quality gate.
Question: how do you compose them into a coherent pipeline?

## [0:30-1:30] PROBLEM

[VISUAL: Solo builder loop -- 1 prompt, 1 output, manual paste, repeat.]

Three ceilings developers hit with single-agent systems:

**No specialization.** A generalist averages all domains.
Copy reads like an RFC. Average by design.

**No adversarial check.** The model that wrote the spec approves it.
Confirmation bias baked in.

**No handoff contract.** Research feeds copy as raw markdown.
The consumer reinterprets instead of consuming a typed artifact.

Unix: do one thing well. Microservices: bounded context, explicit API contract.
Ant colony: 3 castes, none does everything. CEXAI operationalizes that.

## [1:30-3:00] CONCEPT

[VISUAL: Two columns -- 7 nucleus dirs on left, crew primitives table on right.]

5 WAVE8 primitives: `crew_template` (P12) + `role_assignment` (P02) +
`capability_registry` (P08, 282 agents) + `nucleus_def` (P02) + `team_charter` (P12).

3 dispatch topologies:

| Topology | When |
|----------|------|
| `sequential` | Each role needs prior role's artifact |
| `hierarchical` | Manager coordinates workers (>= 5 roles) |
| `consensus` | All roles parallel, vote on final (adversarial review) |

Dispatch stack: solo -> crew -> grid -> grid-of-crews

## [3:00-5:00] DEMO

[VISUAL: Real terminal, real commands.]

```bash
python _tools/cex_crew.py list
# product_launch  process: sequential  roles: 4

python _tools/cex_crew.py show product_launch
# Role 1: researcher  nucleus=N01  output=knowledge_card
# Role 2: copywriter  nucleus=N02  input=knowledge_card  output=landing_page
# Role 3: designer    nucleus=N03  input=landing_page    output=formatter
# Role 4: qa_gate     nucleus=N05  input=formatter  gate: quality >= 8.0

python _tools/cex_crew.py run product_launch \
    --charter N02_marketing/P12_orchestration/team_charter_launch_demo.md

python _tools/cex_crew.py run product_launch \
    --charter N02_marketing/P12_orchestration/team_charter_launch_demo.md \
    --execute
```

[N05 as qa_gate: does not negotiate. sequential = 1 LLM call active per crew.]

```bash
bash _spawn/dispatch.sh grid LAUNCH_GRID
# 3 crews x sequential = 3 LLM in flight
# switch to consensus: 3 x 4 roles = 12 LLM in flight
```

## [5:00-7:00] DEEP DIVE

[VISUAL: 3 files side by side -- crew_template, role_assignment, team_charter.]

**crew_template:** `crew_name`, `process`, `roles[]`. **role_assignment:** `role_name`,
`agent_id`, `nucleus`, `goal`, `tools[]`. **team_charter:** `mission`, `budget_tokens`,
`deadline`, `quality_gate`.

RACI as hard dispatch contract:

| Action | R | A | Constraint |
|--------|---|---|------------|
| Build artifact | N03 | N07 | N07 never builds |
| Score quality | N05 | N07 | N05 never negotiates |
| Research | N01 | N07 | N01 never skips alternatives |
| Dispatch wave | N07 | N07 | Nuclei never self-spawn |

[Ant colony: workers (N01-N06) carry typed artifacts. N07 sets mission, never carries.]

N07 achieves scale by never touching an artifact.

8F: crew run = F6 PRODUCE x N roles. Each role runs F1..F8. Crew adds:
F3 INJECT augmentation, F7 charter gate, F8 a2a Task signals.

## [7:00-8:30] EXERCISE

```bash
python _tools/cex_crew.py list
python _tools/cex_crew.py show product_launch
```

Answer before Ep06:

1. What artifact does the copywriter role receive as input?
2. What happens if qa_gate scores quality < 8.0?
3. Topology `consensus`, 4 roles -- how many LLM calls run in parallel?
4. One task profile where `hierarchical` beats `sequential`. Why?

[Pause 4s after Q4. Topology is a design decision, not aesthetic.]

## [8:30-9:30] RECAP

**1. Sin lenses = optimization functions.** Schema-enforced via `nucleus_def`.
7 biased specialists > 1 neutral generalist.

**2. 5 primitives + 1 topology.** Sequential for dependency chains. Consensus
for adversarial review. Hierarchical for >= 5 roles.

**3. N07 dispatches, never builds.** RACI is hard wiring. An orchestrator that
builds artifacts violates its bounded context.

## [9:30-10:00] CTA

Run `cex_crew.py show product_launch`. Trace 4 arrows. Find the role where
your system has no adversarial check. That is where N05 goes.

Episode 6: 150+ CLI commands. One entry point into the entire brain.
github.com/GatoaoCubo/cex

## Accessibility Notes

- 4.5:1 contrast on terminal overlay text (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2); no color-only signals (WCAG 1.4.1)
- Speaker notes: production-only

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 | In-player survey (3Q) | End of video |
| L2 | Assessment a01-a04 | Immediately after |
| L3 | "Ran cex_crew.py show on own crew?" | 14 days |
| L4 | Multi-agent adoption + quality delta | 90d |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p05_cm_ep04_mechanic_typed_artifacts_at_scale]] | upstream | 0.72 |
| [[p05_cm_ep06_mechanic_150_cli_commands]] | downstream | 0.58 |
| [[p12_ct_product_launch]] | example | 0.61 |
| [[p01_kc_8f_pipeline]] | related | 0.55 |
| [[n00_course_module_manifest]] | related | 0.31 |
