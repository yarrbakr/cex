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
tldr: "7 nuclei as specialized AI teams with RACI boundaries and sin lenses -- Conway's Law applied to AI cognition. Org structure shapes AI output structure."
learning_outcomes:
  - id: lo01
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze how Conway's Law predicts AI output quality from team structure, using the monolithic-vs-federated comparison."
  - id: lo02
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate a proposed AI org chart against the RACI matrix to identify overlap, gap, and accountability violations."
  - id: lo03
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze the sin lens mechanism as an optimization contract that replaces neutral generalism with domain-specialized bias."
  - id: lo04
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate which nucleus topology (sequential, hierarchical, consensus) minimizes confirmation bias for a given CTO workflow."
assessment_items:
  - id: a01
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo01
    prompt: "A CTO runs one GPT-4 instance for research, copy, and code review. Applying Conway's Law, predict the structural failure mode. Cite the law."
  - id: a02
    type: case_analysis
    bloom_level: Evaluate
    outcome_ref: lo02
    prompt: "RACI: N03=Responsible for build, N07=Accountable, N05=score quality. A team wants N07 to also review artifacts. Identify the violation and its risk."
  - id: a03
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo03
    prompt: "N06 (Strategic Greed) prices a product. N01 (Analytical Envy) researches a competitor. Explain why the sin lens produces better output than neutral prompt engineering."
  - id: a04
    type: decision_scenario
    bloom_level: Evaluate
    outcome_ref: lo04
    prompt: "5 nuclei must review the same architecture doc independently before approval. Sequential, hierarchical, or consensus topology? Justify with bounded-context reasoning."
related:
  - "[[p05_cm_ep04_architect_typed_knowledge_systems]]"
  - "[[p05_cm_ep06_architect_cli_as_infrastructure]]"
  - "[[p05_cm_ep05_driver_nuclei]]"
  - "[[p05_cm_ep05_mechanic_multi_agent_sin_lenses]]"
  - "[[p01_kc_cex_orchestration_architecture]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Ep05 Architect Series. Audience: CTOs designing or auditing AI team structure.
Prerequisite: Ep04 Architect. Frames the 7-nucleus system as organizational
architecture -- bounded contexts, federated governance, explicit RACI. Central
thesis: Conway's Law applies to AI cognition. Your AI team structure determines
your AI output structure.

---

## [0:00-0:30] HOOK

[VISUAL: Black screen. Line fades in: "Your AI team has no org chart."]
[Beat. Second line:] "Your AI agents shouldn't either."

Every CTO who built microservices made one foundational decision: boundaries
before scale. One service does not own the database, the UI, the billing, and
the logs. Your AI stack has no boundaries. One model, every domain.
That is not a chatbot problem. That is an architecture problem.

---

## [0:30-1:30] PROBLEM -- Monolithic AI in Org Terms

[VISUAL: Org chart. One box: "AI Agent." Every function routes to it.]

Three antipatterns you already know from microservices:

**1. No bounded context.** One model handles research and writes marketing copy.
The analyst writes the ad. Correct. Bloodless. Converts no one.

**2. No adversarial review.** The model that designed the architecture approves
it. Confirmation bias is structural, not accidental.

**3. No accountability surface.** When quality degrades, which team failed?
No owner. No gate. No postmortem. No service boundary.

[VISUAL: Three red marks. Tone: matter-of-fact.]

This is an organizational failure before it is a technical one.
Conway's Law does not stop at the org chart edge.

---

## [1:30-3:00] CONCEPT -- Nucleus Architecture

[VISUAL: 7 bounded boxes. Arrows show typed handoffs between them.]

7 specialized agents. Explicit domain ownership. RACI as hard dispatch contract.
Sin lenses as optimization functions -- not personality traits.

| Nucleus | Domain | Sin Lens | Optimization Contract |
|---------|--------|----------|-----------------------|
| N01 Intelligence | Research | Analytical Envy | Never stops at 3 sources |
| N02 Marketing | Copy + campaign | Creative Lust | Rewrites until unconvertible to ignore |
| N03 Engineering | Artifact construction | Inventive Pride | Refuses fragile; rebuilds |
| N04 Knowledge | Documentation, RAG | Knowledge Gluttony | Devours all context before answering |
| N05 Operations | Quality gating | Gating Wrath | Gate does not negotiate |
| N06 Commercial | Pricing, monetization | Strategic Greed | Every asset monetized |
| N07 Orchestrator | Dispatch, mission | Orchestrating Sloth | Delegates perfectly; builds nothing |

Sin lenses are enforced in each nucleus's identity files and evaluation gates.
N05's gate produces a binary: ship or block. Not a recommendation.
That is the difference between a linter and a release manager.

---

## [3:00-5:00] DEMO -- RACI Matrix Walkthrough

[VISUAL: RACI matrix. Explicit prohibitions highlighted.]

| Action | Responsible | Accountable | Constraint |
|--------|-------------|-------------|------------|
| Build artifact | N03 | N07 | N07 never builds |
| Score quality | N05 | N07 | N05 never negotiates |
| Research | N01 | N07 | N01 never skips alternatives |
| Dispatch wave | N07 | N07 | Nuclei never self-spawn |
| Pricing | N06 | N07 | N06 requires N01 research input |

**Explicit prohibitions:**

- N07 NEVER builds. Routes to N03. Accountability without execution.
- N03 NEVER scores its own work. Author cannot be reviewer.
- N05 NEVER negotiates the quality threshold. Gate is gate.
- N01 NEVER skips at-least-2 alternatives. Breadth is the contract.
- N06 NEVER prices without N01 dependency. Market data is required input.

[Tone: structural. These are wiring rules, not guidelines.]

This is enforced at routing time -- not review time. The dispatch layer
rejects misrouted calls before an LLM fires. You cannot route
"build artifact" to N07.

---

## [5:00-7:00] DEEP DIVE -- Conway's Law for AI

[VISUAL: Quote card: "Organizations which design systems are constrained to
produce designs which are copies of the communication structures of those
organizations. -- Melvin Conway, 1967"]

Prediction: monolithic AI communication structure produces monolithic output.
Undifferentiated. Averaged across all domains. The architectural response is
the same as in microservices: federated governance.

**Three structural principles:**

**1. Bounded context per nucleus.** N01 is a better researcher not because of
a smarter prompt, but because its identity, memory, vocabulary, and eval gates
all enforce research discipline. The boundary holds the specialization.

**2. Typed handoff contracts.** When N01 delivers to N02, the `knowledge_card`
schema enforces what N02 receives. N02 consumes a typed artifact -- not raw
markdown. This is the API contract equivalent for AI cognition.

**3. Adversarial review as topology.** The `consensus` crew assigns the same
task to multiple nuclei independently. They vote. Divergence above 0.3 blocks
publication. You do not ask the system to be adversarial. You architect for it.

[VISUAL: Federated governance diagram. Each nucleus with its own 12-pillar
directory, F7 quality gate, and typed artifact API.]

---

## [7:00-8:30] EXERCISE -- Map Your AI Workflows

[VISUAL: White slide. Domain list builds line by line.]

Open your last three AI-assisted workflows. For each, ask: which nucleus
domain does this belong to?

- Competitor analysis -> N01 (Analytical Envy). Stops at 3 sources if misrouted.
- Product copy -> N02 (Creative Lust). Reads like a spec if N03 writes it.
- Artifact construction -> N03. Fragile if N07 touches it.
- Knowledge synthesis -> N04. Shallow if no RAG grounding enforced.
- Quality verification -> N05. Gate drifts if N07 is also reviewer.
- Pricing -> N06. Invented if N01 research is skipped.
- Coordination -> N07. Breaks if orchestrator also builds.

[VISUAL: "Where are the overlaps in your current setup?"]

The question is not which nucleus to use. It is where your single-agent
setup is doing two nuclei's jobs simultaneously -- and averaging both.
That overlap is architectural debt. Write down your top three.

[Speaker note: 3-second pause. Do not fill it.]

---

## [8:30-9:30] RECAP -- 3 Executive Bullets

[VISUAL: Bullets appear one at a time, 3 seconds each.]

**1. Conway's Law applies to AI.** Monolithic AI produces monolithic output.
Nucleus architecture enforces federated governance: 7 bounded contexts,
explicit RACI, typed handoffs.

**2. Sin lenses are optimization contracts.** N05's Gating Wrath means the
gate does not negotiate -- by design. You cannot replicate this with a longer
system prompt. Specialization is structural.

**3. Overlap is technical debt.** Wherever one agent owns two domains, you
have averaged two optimization contracts into mediocre output.
Decompose the overlap. That is the org redesign.

---

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

RACI matrix, nucleus definitions, and dispatch layer -- all in the repository.
Open source, MIT license. Assessment items for this episode are graded.
Link in description.

Episode 6: 150+ CLI tools. One command routes to the entire nucleus architecture.
github.com/GatoaoCubo/cex -- See you in Episode 6.

---

## Accessibility Notes

- 4.5:1 contrast on all visual text including RACI overlays (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only signals -- nucleus labels use text + shape (WCAG 1.4.1)
- Keyboard navigation for interactive assessments (WCAG 2.1.1)
- Speaker notes: production-only, never displayed

---

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a04 (Bloom Analyze + Evaluate) | Immediately after |
| L3 Behavior | "Decomposed one monolithic AI workflow into nucleus domains?" | 14 days post-watch |
| L4 Results | CTO-reported output quality delta after nucleus routing adoption | 90-day close |

---

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p05_cm_ep04_architect_typed_knowledge_systems]] | upstream prerequisite | 0.72 |
| [[p05_cm_ep06_architect_cli_as_infrastructure]] | downstream | 0.58 |
| [[p05_cm_ep05_driver_nuclei]] | sibling (Driver tier) | 0.65 |
| [[p05_cm_ep05_mechanic_multi_agent_sin_lenses]] | sibling (Mechanic tier) | 0.63 |
| [[p01_kc_cex_orchestration_architecture]] | related concept | 0.55 |
| [[n00_course_module_manifest]] | related | 0.31 |
