---
id: p06_schema_taxonomy
kind: schema
8f: F1_constrain
pillar: P06
title: "Taxonomy Contract"
version: 1.0.0
created: 2026-03-31
author: n07_orchestrator
domain: knowledge-management
quality: 9.0
tags: [schema, n04, taxonomy, classification, kind, pillar, domain]
tldr: "Classification rules: kind (from kinds_meta.json) × pillar (P01-P12) × domain. Decision tree for ambiguous cases."
keywords: [taxonomy contract, classification rules, from kinds_meta, schema, taxonomy, classification, three axes, classification decision tree, pillar quick reference, ambiguity rules]
density_score: 0.93
related:
  - p06_kind_cex_artifact_type
  - p08_pat_nucleus_fractal
  - bld_architecture_default
  - kind_tool_dependency_matrix
  - cex_llm_vocabulary_whitepaper
---

# Taxonomy Contract

## Three Axes

| Axis | Source of Truth | Count |
|------|----------------|-------|
| Kind | .cex/kinds_meta.json | 105 |
| Pillar | P01-P12 directories | 12 |
| Domain | KC domain field | Open (validated per nucleus) |

## Classification Decision Tree
```
1. What IS it? → kind (agent, workflow, schema, knowledge_card, ...)
2. WHERE does it live? → pillar (P01=knowledge, P02=identity, ...)
3. WHAT ABOUT? → domain (llm_patterns, operations, brand, ...)
```

## Pillar Quick Reference

| Pillar | Name | Kinds |
|--------|------|-------|
| P01 | Knowledge | knowledge_card, rag_source, embedding_config |
| P02 | Identity | agent, persona |
| P03 | Prompts | system_prompt, prompt_template |
| P04 | Tools | cli_tool, mcp_server, skill |
| P06 | Constraints | schema, constraint_spec |
| P07 | Quality | scoring_rubric |
| P08 | Patterns | pattern, axiom |
| P11 | Feedback | quality_gate |
| P12 | Orchestration | workflow, dag, dispatch_rule |

## Ambiguity Rules
- If it teaches HOW → knowledge_card (P01)
- If it validates WHAT → quality_gate (P11)
- If it sequences STEPS → workflow (P12)
- If it defines WHO → agent (P02)
- If it constrains FORMAT → schema (P06)

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_kind_cex_artifact_type]] | related | 0.31 |
| [[p08_pat_nucleus_fractal]] | downstream | 0.30 |
| [[bld_architecture_default]] | downstream | 0.29 |
| [[kind_tool_dependency_matrix]] | upstream | 0.27 |
| [[cex_llm_vocabulary_whitepaper]] | upstream | 0.24 |
