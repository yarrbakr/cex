---
id: p06_schema_taxonomy
kind: schema
8f: F1_constrain
pillar: P06
title: "Taxonomy Contract"
version: 1.1.0
created: 2026-03-31
updated: "2026-05-02"
author: n07_orchestrator
domain: knowledge-management
quality: null
tags: [schema, n04, taxonomy, classification, kind, pillar, domain, contract]
tldr: "Classification rules: kind (from kinds_meta.json) x pillar (P01-P12) x domain. Decision tree for ambiguous cases. Source of truth for the 301-kind / 12-pillar taxonomy."
keywords: [taxonomy contract, classification rules, kinds_meta, schema, taxonomy, classification, three axes, classification decision tree, pillar quick reference, ambiguity rules, kind index, pillar mapping, 5-question test]
density_score: null
related:
  - p06_kind_cex_artifact_type
  - p08_pat_nucleus_fractal
  - bld_architecture_default
  - kind_tool_dependency_matrix
  - cex_llm_vocabulary_whitepaper
  - p01_gl_taxonomy
  - kc_structure_contract
  - freshness_contract
  - export_format_contract
  - kc_knowledge_vocabulary
---

# Taxonomy Contract

## Three Axes

| Axis | Source of Truth | Count | Mutability |
|------|----------------|-------|------------|
| Kind | `.cex/kinds_meta.json` | 301 | Add via 5-question test (see below) |
| Pillar | P01-P12 directories | 12 | Frozen (architectural) |
| Nucleus | N00-N07 | 8 | New nuclei via `new-nucleus-bootstrap` rule |
| Domain | KC `domain` field | open (kebab-case) | Per-nucleus controlled vocab |
| Tags | KC `tags` field | open (3-10 per artifact) | Folksonomy; flat list |

## Classification Decision Tree

```
1. What IS it?           -> kind     (agent, workflow, schema, knowledge_card, ...)
2. WHERE does it live?   -> pillar   (P01=knowledge, P02=model, ...)
3. WHO owns it?          -> nucleus  (N04 owns P01 KCs, N05 owns P07 evals, ...)
4. WHAT ABOUT?           -> domain   (llm-patterns, operations, brand, ...)
5. SECONDARY tags?       -> tags     (cross-cutting, kebab-case, 3-10)
```

## Pillar Quick Reference (full table)

| Pillar | Name | Example Kinds | Owner nucleus (typical) |
|--------|------|---------------|--------------------------|
| P01 | Knowledge | knowledge_card, rag_source, embedding_config, glossary_entry | N04 |
| P02 | Model | agent, persona, model_provider, agent_card, nucleus_def | N03 / N04 |
| P03 | Prompt | system_prompt, prompt_template, chain, prompt_compiler | N03 |
| P04 | Tools | cli_tool, browser_tool, mcp_server, skill, api_client, webhook | N05 |
| P05 | Output | landing_page, formatter, parser, response_format, course_module | N02 / N06 |
| P06 | Schema | schema, type_def, input_schema, naming_rule, interface | N03 |
| P07 | Evaluation | scoring_rubric, benchmark, llm_judge, eval_dataset, audit_report | N05 |
| P08 | Architecture | diagram, decision_record, capability_registry, component_map | N03 |
| P09 | Config | env_config, secret_config, rate_limit_config, feature_flag, sandbox | N05 |
| P10 | Memory | entity_memory, knowledge_index, memory_summary, user_model | N04 |
| P11 | Feedback | quality_gate, guardrail, scoring_rubric, learning_record | N05 / N03 |
| P12 | Orchestration | workflow, pipeline_template, dispatch_rule, schedule, crew_template | N07 / N03 |

## Ambiguity Rules

| Symptom | Heuristic | Resolves to |
|---------|-----------|-------------|
| It teaches HOW | -> knowledge_card | P01 |
| It validates WHAT | -> quality_gate | P11 |
| It sequences STEPS | -> workflow | P12 |
| It defines WHO | -> agent OR persona | P02 |
| It constrains FORMAT | -> schema OR input_schema | P06 |
| It scores | -> scoring_rubric OR llm_judge | P07 |
| It dispatches | -> dispatch_rule | P12 |
| It runs continuously | -> daemon OR scheduler | P12 |
| It captures a fact | -> entity_memory OR knowledge_card | P10 / P01 |
| It is a fixed rule | -> guardrail OR runtime_rule | P11 / P09 |
| It is a multi-role team | -> crew_template + role_assignment | P12 / P02 |

## 5-Question Test (before proposing a new kind)

Before adding to `kinds_meta.json`, the proposed kind must satisfy ALL five:

1. **Atomicity**: Is it irreducibly one concept (not 2-in-1)?
2. **Pillar fit**: Does exactly one of the 12 pillars own it?
3. **No overlap**: Is there no existing kind that already covers this?
4. **Reuse-worthy**: Will it be reused >= 3 times across the system?
5. **Builder-buildable**: Can a 12-ISO builder be authored for it?

If any answer is NO, the gap is a **composition** gap, not a category gap.
Compose existing kinds instead. (See `.claude/rules/composable-crew.md`.)

## Tag Conventions

| Rule | Example | Anti-example |
|------|---------|--------------|
| kebab-case, lowercase | `vector-search` | `VectorSearch` |
| 3-10 tags per artifact | `[rag, embedding, retrieval]` | `[rag]` (too few) |
| max 3 words per tag | `cross-pillar-audit` | `audit-of-cross-pillar-references` |
| no duplication of `kind` | (omit `knowledge_card` from tags) | `tags: [knowledge_card, ...]` |
| no duplication of `pillar` | (omit `P01` from tags) | `tags: [P01, ...]` |

<<<<<<< HEAD
## Domain Conventions

Domain is per-nucleus controlled vocabulary. Each nucleus declares its allowed
domains in `kc_{domain}_vocabulary.md`. Examples:

| Nucleus | Allowed Domains (sample) |
|---------|--------------------------|
| N01 | competitive-intelligence, market-research, benchmark, analyst-brief |
| N02 | brand-voice, copywriting, ad-creative, campaign |
| N04 | knowledge-management, knowledge-infrastructure, taxonomy, rag-pipeline |
| N05 | operations, devops, ci-cd, quality-assurance, sre |

=======
>>>>>>> mission/self_hydration_n04
## Validation Tools

| Tool | What it checks | On fail |
|------|----------------|---------|
| `cex_doctor.py` | kind exists in registry, pillar matches dir | BLOCKING |
| `cex_compile.py` | YAML parses, kind+pillar mandatory | BLOCKING |
| `cex_index.py` | tags are kebab-case | WARN |
| `cex_evolve.py` | domain matches nucleus vocab | MEDIUM |
| `kc_validator.py` | 5-question test on proposed new kinds | manual review |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_kind_cex_artifact_type]] | related | 0.40 |
| [[p08_pat_nucleus_fractal]] | downstream | 0.32 |
| [[bld_architecture_default]] | downstream | 0.30 |
| [[kind_tool_dependency_matrix]] | upstream | 0.30 |
| [[cex_llm_vocabulary_whitepaper]] | upstream | 0.28 |
| [[p01_gl_taxonomy]] | upstream | 0.50 |
| [[kc_structure_contract]] | sibling | 0.40 |
| [[freshness_contract]] | sibling | 0.30 |
| [[export_format_contract]] | sibling | 0.28 |
| [[kc_knowledge_vocabulary]] | related | 0.32 |
