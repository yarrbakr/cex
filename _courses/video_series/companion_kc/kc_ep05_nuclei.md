---
id: kc_ep05_nuclei
kind: knowledge_card
pillar: P01
nucleus: n04
title: "7 Nuclei -- Specialized AI Agents with Sin Lenses"
version: 1.0.0
created: "2026-04-29"
updated: "2026-04-29"
author: knowledge-card-builder
domain: nucleus_architecture
course: cexai_video_series
quality: null
tags: [knowledge_card, video_series, companion, cexai, nuclei, seven_sins]
tldr: "CEXAI's 7 nuclei (N01-N07) are specialized AI departments, each with a domain, an optimization bias (sin lens), and a RACI role -- 7 specialists outperform 1 generalist through diverse cognitive biases."
when_to_use: "After watching Ep05 -- to recall all 7 nuclei, their sin lenses, domains, and the RACI matrix for who does what."
keywords: [nuclei seven sins, sin lens, n01 n07, specialist agent departments]
long_tails:
  - what are the 7 nuclei in cexai and what is a sin lens
  - how does the raci matrix work across cexai nuclei
axioms:
  - "ALWAYS route tasks to the nucleus whose sin lens aligns with the optimization goal -- N01 for depth, N06 for revenue, N05 for enforcement."
  - "NEVER build artifacts as N07 -- N07 orchestrates only; building is N03's domain."
  - "IF two nuclei could handle a task, the sin lens breaks the tie: pick the nucleus whose bias serves the task best."
linked_artifacts:
  primary: null
  related: [kc_ep01_what_is_cexai, kc_ep04_kinds, kc_ep03_twelve_pillars]
density_score: 0.91
data_source: "docs/WHITEPAPER.md Section 4 (Nuclei) + CLAUDE.md nucleus table"
related:
  - spec_nucleus_interconnection_map
  - mental_model_cex_architecture
  - kc_artificial_sins
  - n00_readme
  - p12_ct_cex_full_grid
  - kc_contributor_nucleus_standard
  - bld_knowledge_card_nucleus_def
  - n01_intelligence
  - p01_kc_cex_project_overview
  - p02_agent_admin_orchestrator
---

# 7 Nuclei -- Specialized AI Agents with Sin Lenses

## Quick Reference

```yaml
topic: 7 nuclei and sin lenses
scope: All N01-N07 departments, sin lenses, RACI, routing rules
owner: n04 (Knowledge) / n07 (Orchestrator)
criticality: high
episode: Ep05 -- Nuclei / 7 Sins
```

## All 7 Nuclei

| Nucleus | Department | Sin Lens | Optimization Bias | Primary Kinds |
|---------|-----------|----------|------------------|---------------|
| **N01** | Intelligence | Analytical Envy | Research depth, exhaustive sourcing, benchmarking | `knowledge_card`, `citation`, `benchmark` |
| **N02** | Marketing | Creative Lust | Persuasion, aesthetic impact, audience resonance | `landing_page`, `tagline`, `prompt_template` |
| **N03** | Engineering | Inventive Pride | Technical precision, structural correctness, clean architecture | `agent`, `workflow`, `diagram`, `system_prompt` |
| **N04** | Knowledge | Knowledge Gluttony | Completeness, coverage, documentation density | `knowledge_card`, `glossary_entry`, `faq`, `course_module` |
| **N05** | Operations | Gating Wrath | Quality enforcement, testing rigor, gate discipline | `scoring_rubric`, `quality_gate`, `benchmark`, `guardrail` |
| **N06** | Commercial | Strategic Greed | Revenue optimization, monetization leverage, pricing | `content_monetization`, `pricing`, `sales_funnel` |
| **N07** | Orchestrator | Orchestrating Sloth | Efficient delegation, minimal waste, maximum throughput | `workflow`, `schedule`, `pipeline_template` |

## What Is a Sin Lens

A **sin lens** is a decision heuristic -- not a personality trait. When a nucleus faces ambiguity (incomplete data, multiple valid approaches, conflicting tradeoffs), the sin lens determines which direction it leans. This is an architectural choice:

| Ambiguity Situation | N01 (Envy) decides... | N06 (Greed) decides... | N05 (Wrath) decides... |
|--------------------|----------------------|----------------------|----------------------|
| "Should I cite one source or find more?" | Find more. Two sources are not enough. | Cite the source that validates the premium price. | Reject if <2 verifiable sources. Gate fails. |
| "Is this artifact good enough?" | What do competitors produce? Benchmark it. | Will this drive conversion? Maximize value signal. | Block it. If doubt exists, the gate fails. |
| "Should I simplify or go deep?" | Go deeper. Analytical Envy wants exhaustive coverage. | Simplify where it maximizes revenue clarity. | Depth required by spec; enforce it. |

## The RACI Matrix

| Action | N01 | N02 | N03 | N04 | N05 | N06 | N07 |
|--------|-----|-----|-----|-----|-----|-----|-----|
| Build artifact | C | C | **R** | C | C | C | A |
| Dispatch wave | C | C | E | C | C | C | **R/A** |
| Score quality | I | I | E | E | **R** | I | A |
| Deploy / ship | I | I | E | I | **R** | I | A |
| Brand decisions | I | E | I | I | I | **R** | A |
| Research / analyze | **R** | I | I | C | I | I | A |
| Document / KC | I | C | C | **R** | I | I | A |
| Audit / govern | C | I | C | C | E | I | **R/A** |

Legend: **R** = Responsible, **A** = Accountable, **C** = Consulted, **I** = Informed, **E** = Executes

## Why 7 Specialists Beat 1 Generalist

```text
Generalist model (no nucleus):
  Same optimization for marketing copy as for quality enforcement
  Same depth target for quick summaries as for research briefs
  Sycophancy: agrees with everything, enforces nothing
  Result: mediocre output, no specialization, no quality floor

7-nucleus system:
  N02 Creative Lust: maximizes persuasive impact in copy
  N05 Gating Wrath: blocks copy that fails brand or legal gates
  N01 Analytical Envy: researches competitors before copy is written
  Result: copy that is persuasive, compliant, and informed
```

Diverse optimization biases produce robust, well-rounded outputs. A monoculture (every nucleus optimizing for the same thing) produces mediocrity.

## Nucleus Routing Quick Guide

| Task type | Route to | Why |
|-----------|----------|-----|
| Research, analysis, competitive intel | N01 | Analytical Envy drives source depth |
| Ad copy, campaigns, brand voice | N02 | Creative Lust drives persuasion |
| Build artifact, scaffold code | N03 | Inventive Pride drives structural precision |
| Document, KC, indexing, RAG | N04 | Knowledge Gluttony drives completeness |
| Test, validate, deploy, CI/CD | N05 | Gating Wrath enforces quality floors |
| Pricing, sales, monetization | N06 | Strategic Greed maximizes revenue |
| Orchestrate, dispatch, plan waves | N07 | Orchestrating Sloth delegates efficiently |

## N00 Genesis and Community Verticals

**N00 Genesis** is the base archetype -- the source of truth for 12-pillar schemas, builder architecture, and canonical vocabulary. N00 is never deployed as a runtime nucleus.

**Community verticals (N08+)** extend the system into new domains:
- N08 Healthcare: `knowledge_gluttony` lens for clinical data completeness (FHIR/HL7)
- N09 FinTech: `strategic_greed` lens for revenue optimization (PCI-DSS, payments)
- Each vertical clones N00's 12-pillar structure and assigns a sin lens

## Explicit Prohibitions

| Nucleus | NEVER |
|---------|-------|
| N07 | Build artifacts directly (route to N03) |
| N03 | Score its own work (peer review = N05) |
| N04 | Overwrite memory facts without versioning |
| N05 | Negotiate quality criteria (gate is gate) |
| N02 | Fabricate customer data (sources required) |
| N06 | Price without market research (N01 dependency) |

## Key Terms

| Term | Meaning |
|------|---------|
| nucleus | Specialized AI department (N01-N07) with domain, sin lens, and RACI role |
| sin lens | Decision heuristic that determines which direction a nucleus leans under ambiguity |
| RACI | Responsible / Accountable / Consulted / Informed -- role boundaries across nuclei |
| N00 Genesis | Base archetype (never deployed); source of truth for 12-pillar structure |
| dispatch | N07 routing a task to a nucleus via handoff file + `dispatch.sh` |

## Further Reading

| Artifact | Why |
|----------|-----|
| [[kc_ep01_what_is_cexai]] | CEXAI overview and the 7 nuclei summary |
| [[kc_ep02_8f_pipeline]] | Each nucleus runs the same 8F pipeline |
| [[kc_ep03_twelve_pillars]] | Each nucleus mirrors all 12 pillars |
| [[kc_ep04_kinds]] | Which kinds each nucleus produces |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_nucleus_interconnection_map]] | related | 0.41 |
| [[mental_model_cex_architecture]] | related | 0.35 |
| [[kc_artificial_sins]] | sibling | 0.34 |
| [[n00_readme]] | related | 0.34 |
| [[p12_ct_cex_full_grid]] | downstream | 0.33 |
| [[kc_contributor_nucleus_standard]] | sibling | 0.33 |
| [[bld_knowledge_card_nucleus_def]] | sibling | 0.33 |
| [[n01_intelligence]] | downstream | 0.30 |
| [[p01_kc_cex_project_overview]] | sibling | 0.28 |
| [[p02_agent_admin_orchestrator]] | downstream | 0.28 |
