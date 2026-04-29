---
id: ep05_architect_nucleus_architecture
kind: course_module
pillar: P05
nucleus: n04
title: "Nucleus Architecture -- AI Org Design for CTOs"
version: "1.0.0"
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
domain: nucleus_architecture
tier: architect
language: en
module_number: 5
course: cexai_video_series
format: video_10min
episode: 5
series: architect
concept: nuclei
analogy_set: [conways_law, microservice_teams, federated_governance]
difficulty: advanced
duration_minutes: 10
bloom_levels: [Analyze, Evaluate]
content_format: [video, text]
cohort_mode: self_paced
instructor_led: false
kirkpatrick_level: 3
scorm_version: "none"
xapi_enabled: false
wcag_level: AA
prerequisites: [p05_cm_ep04_architect_typed_knowledge_systems]
quality: null
tags: [course_module, video, architect, nuclei, conways_law, org_design, cexai, cto]
tldr: "7 nuclei as specialized AI teams with RACI + sin lenses -- Conway's Law for AI cognition."
learning_outcomes:
  - id: lo01
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze how Conway's Law predicts AI output quality from team structure."
  - id: lo02
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate an AI org chart against the RACI matrix to identify overlap and accountability violations."
  - id: lo03
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze the sin lens as an optimization contract replacing neutral generalism with domain-specialized bias."
  - id: lo04
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate which nucleus topology minimizes confirmation bias for a given CTO workflow."
assessment_items:
  - id: a01
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo01
    prompt: "One GPT-4 handles research, copy, and review. Apply Conway's Law to predict the structural failure."
  - id: a02
    type: case_analysis
    bloom_level: Evaluate
    outcome_ref: lo02
    prompt: "N07 is Accountable AND wants to review artifacts. Identify the RACI violation and its risk."
  - id: a03
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo03
    prompt: "Why does N06 Strategic Greed produce better pricing than neutral prompt engineering?"
  - id: a04
    type: decision_scenario
    bloom_level: Evaluate
    outcome_ref: lo04
    prompt: "5 nuclei review the same doc independently. Sequential, hierarchical, or consensus? Justify."
related:
  - "[[p05_cm_ep04_architect_typed_knowledge_systems]]"
  - "[[p05_cm_ep06_architect_cli_as_infrastructure]]"
  - "[[p05_cm_ep05_driver_nuclei]]"
  - "[[p05_cm_ep05_mechanic_multi_agent_sin_lenses]]"
  - "[[p01_kc_cex_orchestration_architecture]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Ep05 Architect. Audience: CTOs. Prerequisite: Ep04. Frames the 7-nucleus system
as organizational architecture: bounded contexts, federated governance, explicit
RACI. Thesis: Conway's Law applies to AI cognition.

## [0:00-0:30] HOOK

[VISUAL: "Your AI team has no org chart. Your AI agents shouldn't either."]

Every CTO who built microservices made one foundational decision: boundaries
before scale. One service does not own the database, UI, billing, and logs.
Your AI stack has no boundaries. One model, every domain. Architecture problem.

## [0:30-1:30] PROBLEM -- Monolithic AI in Org Terms

[VISUAL: Single "AI Agent" box. Every function routes to it.]

Three microservice antipatterns in AI:

**1. No bounded context.** One model writes research and marketing copy. Correct.
Bloodless. Converts no one.

**2. No adversarial review.** The model that designed the architecture approves it.
Confirmation bias is structural.

**3. No accountability.** When quality degrades, which team failed? No owner.
No gate. No postmortem. Conway's Law does not stop at the org chart edge.

## [1:30-3:00] CONCEPT -- Nucleus Architecture

[VISUAL: 7 bounded boxes with typed handoff arrows.]

7 specialized agents. Explicit domain ownership. RACI as hard dispatch contract.
Sin lenses: optimization functions, not personality traits.

| Nucleus | Domain | Sin Lens | Contract |
|---------|--------|----------|----------|
| N01 | Research | Analytical Envy | Never stops at 3 sources |
| N02 | Copy | Creative Lust | Rewrites until impossible to ignore |
| N03 | Artifact build | Inventive Pride | Refuses fragile; rebuilds |
| N04 | Docs, RAG | Knowledge Gluttony | Devours all context first |
| N05 | Quality gate | Gating Wrath | Gate does not negotiate |
| N06 | Pricing | Strategic Greed | Every asset monetized |
| N07 | Dispatch | Orchestrating Sloth | Delegates; never builds |

N05 produces a binary: ship or block. Enforced in identity files and eval gates,
not prompts. Linter vs release manager.

## [3:00-5:00] DEMO -- RACI Matrix

[VISUAL: RACI matrix + prohibitions.]

| Action | R | A | Constraint |
|--------|---|---|------------|
| Build artifact | N03 | N07 | N07 never builds |
| Score quality | N05 | N07 | N05 never negotiates |
| Research | N01 | N07 | N01 skips no alternatives |
| Dispatch wave | N07 | N07 | Nuclei never self-spawn |
| Pricing | N06 | N07 | N06 requires N01 input |

N07 never builds. N03 never self-scores. N05 never negotiates. N01 always
produces 2+ alternatives. N06 never prices without N01 input.

Enforced at routing time. Dispatch rejects misrouted calls before LLM fires.

## [5:00-7:00] DEEP DIVE -- Conway's Law for AI

[VISUAL: "Organizations which design systems produce designs copying their
communication structures. -- Melvin Conway, 1967"]

Monolithic AI -> monolithic output averaged across all domains. Response:
federated governance. Three structural principles:

**1. Bounded context per nucleus.** N01 is a better researcher because identity,
memory, vocabulary, and eval gates enforce research discipline. The boundary holds
specialization. A longer prompt cannot replicate this.

**2. Typed handoff contracts.** N01 delivers a `knowledge_card` to N02. Schema
enforces what N02 receives -- a typed artifact, not raw markdown. API contract
for AI cognition.

**3. Adversarial review as topology.** The `consensus` crew assigns the same task
to multiple nuclei independently. They vote. Divergence above 0.3 blocks
publication. You architect for adversarial review -- you do not ask for it.

## [7:00-8:30] EXERCISE -- Map Your AI Workflows

[VISUAL: "Map your AI workflows to 7 domains. Where are the overlaps?"]

Open your last three AI workflows. Assign each to a nucleus:

- Competitor analysis -> N01. Stops at 3 sources if misrouted.
- Product copy -> N02. Reads like a spec if N03 writes it.
- Artifact build -> N03. Fragile if N07 touches it.
- Knowledge synthesis -> N04. Shallow without RAG gates.
- Quality check -> N05. Gate drifts if N07 reviews too.
- Pricing -> N06. Invented if N01 research skipped.
- Coordination -> N07. Breaks if orchestrator also builds.

Where is one agent doing two nuclei's jobs -- averaging both contracts into
mediocre output? Write the three highest-overlap points.

[Speaker note: 3-second pause.]

## [8:30-9:30] RECAP -- 3 Executive Bullets

**1. Conway's Law applies to AI.** Monolithic AI produces monolithic output.
Nucleus architecture enforces federated governance: 7 bounded contexts, RACI,
typed handoffs.

**2. Sin lenses are optimization contracts.** N05 Gating Wrath: gate does not
negotiate -- by design. Structural, not prompt-level.

**3. Overlap is technical debt.** One agent, two domains = two contracts averaged
into mediocre output. Decompose the overlap.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

RACI matrix, nucleus definitions, dispatch layer -- in the repository. MIT license.
Assessment graded. Link in description.

Episode 6: 150+ CLI tools. One command routes to the entire architecture.

## Accessibility Notes

- 4.5:1 contrast on all overlays (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only signals -- text + shape (WCAG 1.4.1)
- Keyboard navigation for assessments (WCAG 2.1.1)
- Speaker notes: production-only

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 | 3-question in-player survey | End of video |
| L2 | Assessment items a01-a04 | Immediately after |
| L3 | "Decomposed a monolithic AI workflow?" check-in | 14 days |
| L4 | CTO-reported output quality delta after nucleus routing | 90-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p05_cm_ep04_architect_typed_knowledge_systems]] | upstream prerequisite | 0.72 |
| [[p05_cm_ep06_architect_cli_as_infrastructure]] | downstream | 0.58 |
| [[p05_cm_ep05_driver_nuclei]] | sibling (Driver tier) | 0.65 |
| [[p05_cm_ep05_mechanic_multi_agent_sin_lenses]] | sibling (Mechanic tier) | 0.63 |
| [[p01_kc_cex_orchestration_architecture]] | related concept | 0.55 |
| [[n00_course_module_manifest]] | related | 0.31 |
