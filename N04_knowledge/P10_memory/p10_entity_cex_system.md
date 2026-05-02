---
id: p10_entity_cex_system
kind: entity_memory
8f: F3_inject
pillar: P10
title: "Entity Memory -- CEX System"
version: 1.2.0
created: 2026-04-07
updated: "2026-05-02"
author: n04_knowledge
domain: system-knowledge
quality: null
tags: [entity-memory, cex, system, architecture, metadata, snapshot]
tldr: "Persistent entity memory tracking CEX system facts: 301 kinds, 302 builders (12 ISOs each), 12 pillars, 8 nuclei, 156 tools, 3612 artifacts."
keywords: [entity memory, cex system, entity-memory, architecture, metadata, cex_sdk, entity profile, last verified, typed knowledge system, guided decision protocol, builder count, kind count]
density_score: null
related:
  - spec_nucleus_interconnection_map
  - p01_kc_cex_project_overview
  - mental_model_cex_architecture
  - bld_knowledge_card_nucleus_def
  - n00_readme
  - p10_bi_bm25_knowledge
  - rag_pipeline_memory
  - kc_knowledge_vocabulary
  - kc_concept_graph
  - taxonomy_contract
---

# Entity Memory -- CEX System

## Entity Profile

| Attribute | Value | Last Verified |
|-----------|-------|---------------|
| Entity name | CEXAI (Cognitive Exchange AI) | 2026-05-02 |
| Entity type | Software system / typed knowledge framework for LLM agents | 2026-05-02 |
| Kind count | 301 | 2026-05-02 (cex_doctor.py) |
| Pillar count | 12 (P01-P12) | 2026-05-02 |
| Nucleus count | 8 (N00-N07) | 2026-05-02 |
| Builder count | 302 (12 ISOs each = 3624 ISOs total) | 2026-05-02 |
| Tool count | 156 (_tools/*.py) | 2026-05-02 |
| Artifact count | 3612 | 2026-05-02 (doctor "Total files") |
| Avg density | 0.89 | 2026-05-02 (doctor) |
| Doctor pass rate | 301/301 builders OK | 2026-05-02 |
| Total size | 13,657.4 KB | 2026-05-02 |
| SDK | `cex_sdk/` -- 100+ .py modules across 12+ submodules | 2026-05-02 |
| Pipeline | 8F (F1 CONSTRAIN -> F8 COLLABORATE) | 2026-05-02 |
| Decision protocol | GDP (Guided Decision Protocol) | 2026-05-02 |
| Composable layer | WAVE8 (5 primitives: crew_template, role_assignment, capability_registry, nucleus_def, team_charter) | 2026-05-02 |
| Runtimes supported | Claude, Gemini, Codex, Ollama, LiteLLM | 2026-05-02 |

## Nucleus Registry

| ID | Name | Sin | Domain |
|----|------|-----|--------|
| N00 | Genesis | -- | Archetype / bootstrap; source of all builders |
| N01 | Intelligence | Analytical Envy | Research / analysis / competitive intel |
| N02 | Marketing | Creative Lust | Marketing / copy / brand voice |
| N03 | Engineering | Inventive Pride | Build / create / scaffold (only nucleus that BUILDS) |
| N04 | Knowledge | Knowledge Gluttony | RAG / docs / memory / taxonomy |
| N05 | Operations | Gating Wrath | Code / test / deploy / quality enforcement |
| N06 | Commercial | Strategic Greed | Brand / monetization / pricing |
| N07 | Orchestrator | Orchestrating Sloth | Dispatch / wave planning (NEVER builds) |

## Pillar Registry (current best estimate)

| ID | Name | Approximate Kind Count |
|----|------|-----------------------:|
| P01 | Knowledge | ~24 |
| P02 | Model | ~20 |
| P03 | Prompt | ~22 |
| P04 | Tools | ~26 |
| P05 | Output | ~28 |
| P06 | Schema | ~14 |
| P07 | Evaluation | ~20 |
| P08 | Architecture | ~18 |
| P09 | Config | ~38 |
| P10 | Memory | ~16 |
| P11 | Feedback | ~20 |
| P12 | Orchestration | ~25 |

> Total ~301; per-pillar counts approximated -- source of truth is `.cex/kinds_meta.json`.

## Key Relationships

| From | Relationship | To |
|------|-------------|-----|
| Kind | BELONGS_TO | Pillar (1:1) |
| Kind | BUILT_BY | Builder (12 ISOs each) |
| Kind | OWNED_BY | Nucleus (1:N) |
| Artifact | INSTANCE_OF | Kind |
| Nucleus | DISPATCHED_BY | N07 (orchestrator) |
| Builder | INHERITS | N00 Genesis schemas |
| crew_template | COMPOSED_OF | role_assignment[] (multi-role) |
| Builder ISO | MAPS_TO | one of 12 pillars (1:1) |

## Change Log (selected milestones)

| Date | Event | Impact |
|------|-------|--------|
| 2026-04-06 | All nuclei upgraded to Opus 4.6 (1M context) | Uniform model layer |
| 2026-04-07 | FULLGRID mission dispatched | 6 nuclei in parallel |
| 2026-04-07 | N04 AutoResearch bootstrap | 12 gaps identified, closure in progress |
| 2026-04-15 | Multi-runtime stress test | Claude/Codex/Gemini/Ollama validated |
| 2026-04-18 | HERMES assimilation (W1-W5) | 9 new kinds + 6 enrichments + 54 mirrors |
| 2026-04-18 | Open-source launch decision | Repo prep, EN-only policy |
| 2026-04-19 | ISO 13->12 refactor | ISOs mapped 1:1 to pillars |
| 2026-04-26 | Brand rebrand: CEX -> CEXAI | Cognitive Exchange AI; Artificial Sins canonical |
| 2026-04-27 | v1.1.0 / v1.2.0 / v1.3.0 shipped | CLI agent principles audit |
| 2026-04-28 | v1.5.0 -- 8F Decompose + STRESS_TEST + tier fix | Mode B (decomposed) |
| 2026-05-02 | N04 SELF_HYDRATION mission | Knowledge Gluttony depth pass |

## Cross-Pillar References

| Pillar | Artifact | Why it matters |
|--------|----------|----------------|
| P01 | [[kc_concept_graph]] | DAG of concept dependencies (mentor journey input) |
| P01 | [[kc_knowledge_vocabulary]] | N04 controlled vocabulary (loaded at F2b SPEAK) |
| P06 | [[taxonomy_contract]] | Source-of-truth contract for kind / pillar / domain |
| P10 | [[rag_pipeline_memory]] | Current N04 RAG runtime state |
| P10 | [[p10_bi_bm25_knowledge]] | BM25 index baseline |
| P08 | [[mental_model_cex_architecture]] | Mental model of CEX as enterprise brain |

## Cross-Pillar References

| Pillar | Artifact | Why it matters |
|--------|----------|----------------|
| P01 | [[kc_concept_graph]] | DAG of concept dependencies |
| P01 | [[kc_knowledge_vocabulary]] | N04 controlled vocabulary |
| P06 | [[taxonomy_contract]] | Source-of-truth contract for kind / pillar / domain |
| P10 | [[rag_pipeline_memory]] | Current N04 RAG runtime state |
| P10 | [[p10_bi_bm25_knowledge]] | BM25 index baseline |
| P08 | [[mental_model_cex_architecture]] | Mental model of CEX as enterprise brain |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_nucleus_interconnection_map]] | upstream | 0.40 |
| [[p01_kc_cex_project_overview]] | upstream | 0.40 |
| [[mental_model_cex_architecture]] | upstream | 0.38 |
| [[bld_knowledge_card_nucleus_def]] | upstream | 0.30 |
| [[n00_readme]] | upstream | 0.30 |
| [[p10_bi_bm25_knowledge]] | sibling | 0.32 |
| [[rag_pipeline_memory]] | sibling | 0.32 |
| [[kc_knowledge_vocabulary]] | related | 0.32 |
| [[kc_concept_graph]] | related | 0.30 |
| [[taxonomy_contract]] | upstream | 0.40 |
