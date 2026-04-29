---
id: ep05_mechanic_multi_agent_sin_lenses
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
  - id: lo01
    verb: Apply
    bloom_level: Apply
    statement: "Apply cex_crew.py CLI to list, inspect, and dry-run a composable crew."
  - id: lo02
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze the 3 crew topologies and select the correct one for a given task profile."
  - id: lo03
    verb: Apply
    bloom_level: Apply
    statement: "Apply the RACI matrix to assign nucleus responsibilities without role overlap."
  - id: lo04
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze a product_launch crew plan to trace artifact handoffs across 4 roles."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Which command shows the resolved crew plan without executing LLM calls?"
    options:
      - "cex_crew.py run product_launch --execute"
      - "cex_crew.py show product_launch"
      - "cex_crew.py list"
      - "dispatch.sh solo n02 product_launch"
    correct: [1]
  - id: a02
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "4 roles where each strictly needs the prior role's artifact. Which topology? Justify."
  - id: a03
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo03
    prompt: "The task is 'build artifact'. Which nucleus is Responsible per RACI?"
    options: [N01, N02, N03, N07]
    correct: [2]
  - id: a04
    type: code_trace
    bloom_level: Analyze
    outcome_ref: lo04
    prompt: "In product_launch (research->copy->design->qa), what does the copy role receive? What does it produce?"
tags: [course_module, video, mechanic, nuclei, multi_agent, crew, dispatch, cexai]
related:
  - "[[p05_cm_ep04_mechanic_typed_artifacts_at_scale]]"
  - "[[p05_cm_ep06_mechanic_150_cli_commands]]"
  - "[[p05_cm_ep05_driver_nuclei]]"
  - "[[p12_ct_product_launch]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Episode 5, CEXAI Mechanic Series. Audience: developers building multi-agent
systems. Prerequisite: Ep04 Mechanic. Moves from "7 specialists exist" (Driver)
to "how do you wire, dispatch, and trace artifact flow." Core objects:
`crew_template`, `role_assignment`, `team_charter`, `dispatch.sh`.

## [0:00-0:30] HOOK

[VISUAL: Terminal. crew_template.md expands into 4 role_assignment files linked by arrows.]

7 agents. Each biased differently. On purpose.

Sin lenses are optimization functions baked into each nucleus's system prompt.
N01 never stops at 3 sources. N05 never negotiates the quality gate.
The question: how do you compose them into a coherent pipeline?

## [0:30-1:30] PROBLEM

[VISUAL: Solo builder loop -- 1 prompt, 1 output, manual paste, repeat. Clock visible.]

Single-agent systems hit three ceilings developers know well:

**No specialization.** A generalist averages across every domain.
Marketing copy reads like an engineering RFC. Average output.

**No adversarial check.** The model that wrote the spec approves the spec.
No adversarial role. Confirmation bias by design.

**No handoff contract.** Research output feeds copy as raw markdown.
The copy role reinterprets instead of consuming a typed artifact.

Unix philosophy: do one thing well. Microservices: bounded context, explicit
API contract. Ant colony: 3 castes, none does everything.

Multi-agent systems are that pattern. CEXAI operationalizes it.

## [1:30-3:00] CONCEPT

[VISUAL: Two columns -- 7 nucleus dirs on left, crew primitives table on right.]

5 WAVE8 primitives for multi-agent composition:

| Primitive | Kind | Pillar | Function |
|-----------|------|--------|----------|
| `crew_template` | crew_template | P12 | Recipe: roles + topology + handoff protocol |
| `role_assignment` | role_assignment | P02 | Binds role_name to agent_id + goal + tools |
| `capability_registry` | capability_registry | P08 | Index of 282 spawnable agents |
| `nucleus_def` | nucleus_def | P02 | Machine-readable nucleus identity |
| `team_charter` | team_charter | P12 | Instance contract: mission + budget + gate |

3 dispatch topologies:

| Topology | Contract | When |
|----------|----------|------|
| `sequential` | Role N waits for Role N-1 artifact | Strict dependency chain |
| `hierarchical` | Manager coordinates workers | >= 5 roles |
| `consensus` | All roles parallel, vote on final | Audit / adversarial review |

Dispatch modes stack: solo -> crew -> grid -> grid-of-crews.

## [3:00-5:00] DEMO

[VISUAL: Real terminal, real commands.]

```bash
# Discover crews in the repo
python _tools/cex_crew.py list
# -> product_launch  process: sequential  roles: 4

# Inspect resolved plan -- no LLM calls
python _tools/cex_crew.py show product_launch
# -> Role 1: researcher  nucleus=N01  output=knowledge_card
# -> Role 2: copywriter  nucleus=N02  input=knowledge_card  output=landing_page
# -> Role 3: designer    nucleus=N03  input=landing_page    output=formatter
# -> Role 4: qa_gate     nucleus=N05  input=formatter       gate: quality >= 8.0

# Dry-run (generates prompt packages, no execution)
python _tools/cex_crew.py run product_launch \
    --charter N02_marketing/P12_orchestration/team_charter_launch_demo.md

# Execute -- real LLM calls + artifacts written
python _tools/cex_crew.py run product_launch \
    --charter N02_marketing/P12_orchestration/team_charter_launch_demo.md \
    --execute
```

[Speaker note: trace each arrow. N05 as qa_gate does not negotiate.]

N07 dispatch protocol underneath:

```bash
bash _spawn/dispatch.sh solo n02 "run product_launch crew"   # one crew
bash _spawn/dispatch.sh grid LAUNCH_GRID                     # parallel crews
# grid-of-crews: 3 crews x sequential = 3 LLM calls in flight
# switch to consensus: 3 x 4 roles = 12 LLM calls in flight
```

## [5:00-7:00] DEEP DIVE

[VISUAL: 3 files side by side -- crew_template, role_assignment, team_charter.]

**crew_template key fields:** `crew_name`, `process`, `roles[]` (each with
`role_name` + `agent_ref`).

**role_assignment key fields:** `role_name`, `agent_id`, `nucleus`, `goal`,
`tools[]`, `delegation` (bool).

**team_charter key fields:** `mission`, `budget_tokens`, `deadline`,
`quality_gate`.

RACI as hard dispatch contract:

| Action | Responsible | Accountable | Key Constraint |
|--------|-------------|-------------|----------------|
| Build artifact | N03 | N07 | N07 NEVER builds directly |
| Score quality | N05 | N07 | N05 never negotiates threshold |
| Research | N01 | N07 | N01 never skips >= 2 alternatives |
| Dispatch wave | N07 | N07 | Nuclei never self-spawn |

[VISUAL: Ant colony overlay -- workers (N01-N06) carry typed artifacts along
pheromone trails. N07 sets mission, never carries.]

N07 (Orchestrating Sloth) achieves scale by never touching an artifact.
An orchestrator that builds has no bandwidth to orchestrate.

8F integration: crew run = F6 PRODUCE expanded into N sub-F6 runs.
Each role still runs F1..F8. Crew layer adds: F3 INJECT augmentation
(upstream artifact injected), F7 charter-level gate, F8 a2a Task signals.

## [7:00-8:30] EXERCISE

[VISUAL: Two commands. Four questions below.]

```bash
python _tools/cex_crew.py list
python _tools/cex_crew.py show product_launch
```

Answer before watching Ep06:

1. What artifact does the copywriter role receive as input?
2. What happens if the qa_gate role scores quality < 8.0?
3. Switching topology to `consensus` with 4 roles -- how many LLM calls run
   in parallel?
4. Name one task profile where `hierarchical` beats `sequential`. Why?

[Speaker note: 4-second pause after Q4. Topology choice is a design decision,
not aesthetic.]

## [8:30-9:30] RECAP

[VISUAL: 3 developer bullets, one at a time.]

**1. Sin lenses = optimization functions.** Each nucleus's bias is
schema-enforced via `nucleus_def`. 7 biased specialists > 1 neutral generalist.

**2. 5 primitives + 1 topology choice.** `crew_template` + `role_assignment` +
`team_charter` + `capability_registry` + `nucleus_def`. Sequential for
dependency chains. Consensus for adversarial review. Hierarchical for >= 5 roles.

**3. N07 dispatches, never builds.** RACI is hard wiring. An orchestrator that
builds artifacts violates its own bounded context.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Run `cex_crew.py show product_launch`. Trace 4 arrows. Find the role where
your system has no adversarial check. That is where N05 (Gating Wrath) goes.

Episode 6: 150+ CLI commands. One entry point into the entire brain.
github.com/GatoaoCubo/cex

## Accessibility Notes

- 4.5:1 contrast on all terminal overlay text (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required for all spoken content (WCAG 1.2.2)
- Code blocks: syntax highlighted, no color-only differentiation (WCAG 1.4.1)
- Speaker notes: production-only, never displayed to learner

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a04 | Immediately after |
| L3 Behavior | "Ran cex_crew.py show on your own crew?" check-in | 14 days post-watch |
| L4 Results | Multi-agent adoption + artifact quality delta | 90-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p05_cm_ep04_mechanic_typed_artifacts_at_scale]] | upstream prerequisite | 0.72 |
| [[p05_cm_ep06_mechanic_150_cli_commands]] | downstream | 0.58 |
| [[p05_cm_ep05_driver_nuclei]] | sibling (Driver tier) | 0.65 |
| [[p12_ct_product_launch]] | referenced example | 0.61 |
| [[p01_kc_8f_pipeline]] | related concept | 0.55 |
| [[n00_course_module_manifest]] | related | 0.31 |
