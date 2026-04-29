---
id: kc_ep03_twelve_pillars
kind: knowledge_card
pillar: P01
nucleus: n04
title: "The 12 Pillars -- Domain Organization Model"
version: 1.0.0
created: "2026-04-29"
updated: "2026-04-29"
author: knowledge-card-builder
domain: architecture
course: cexai_video_series
quality: null
tags: [knowledge_card, video_series, companion, cexai, twelve_pillars]
tldr: "CEXAI's 12 pillars (P01-P12) are fixed taxonomic axes that every nucleus mirrors, every artifact lives in exactly one of, and every builder provides one instruction file per -- convention over configuration."
when_to_use: "After watching Ep03 -- to recall all 12 pillars, their domains, and why the fractal structure matters."
keywords: [twelve pillars, p01 p12, pillar taxonomy, fractal structure]
long_tails:
  - what are the 12 pillars in cexai and what do they mean
  - how does the fractal pillar structure work in cexai
axioms:
  - "ALWAYS route every artifact to exactly one pillar -- no artifact spans two pillars."
  - "NEVER add a 13th pillar without full taxonomy review -- composition gaps are not category gaps."
  - "IF unsure which pillar an artifact belongs to, use the P01-P12 domain table to disambiguate."
linked_artifacts:
  primary: null
  related: [kc_ep01_what_is_cexai, kc_ep04_kinds, kc_ep02_8f_pipeline]
density_score: 0.90
data_source: "docs/WHITEPAPER.md Section 4 (Pillars table)"
related:
  - kc_pillar_brief_p02_model_en
  - p01_faq_cex_common_questions
  - p06_kind_cex_artifact_type
  - mental_model_cex_architecture
  - bld_architecture_default
  - p06_schema_taxonomy
  - kc_pillar_brief_p01_knowledge_en
  - kc_pillar_brief_p03_prompt_en
  - spec_iso_defense_for_llms
  - system-prompt-builder
---

# The 12 Pillars -- Domain Organization Model

## Quick Reference

```yaml
topic: 12 pillars
scope: All P01-P12 domains, example kinds per pillar, fractal principle
owner: n04 (Knowledge) / N00 Genesis (source of truth)
criticality: high
episode: Ep03 -- The 12 Pillars
```

## The Drawer Analogy

Think of CEXAI as an AI filing cabinet with 12 drawers -- one per domain. Every artifact goes into exactly one drawer. The rules for what goes where never change. When you produce a knowledge article, it goes in P01. When you write a prompt template, it goes in P03. When you define a quality gate, it goes in P11. The drawer labels are fixed so that any agent, any model, and any team member always knows where to look -- and where to put things. Convention over configuration: the structure is uniform from the macro (the whole system) to the micro (a single builder instruction file).

## All 12 Pillars

| Pillar | Domain | Primary Question | Example Kinds |
|--------|--------|-----------------|---------------|
| **P01** | Knowledge | What do we know? | `knowledge_card`, `glossary_entry`, `citation`, `faq` |
| **P02** | Model | Who is doing the work? | `agent`, `personality`, `model_provider`, `nucleus_def` |
| **P03** | Prompt | How do we communicate with models? | `system_prompt`, `prompt_template`, `chain`, `tagline` |
| **P04** | Tools | What external capabilities do agents use? | `mcp_server`, `api_client`, `webhook`, `browser_tool` |
| **P05** | Output | What does the agent produce for humans? | `landing_page`, `course_module`, `formatter`, `parser` |
| **P06** | Schema | What are the contracts and types? | `input_schema`, `type_def`, `data_contract`, `interface` |
| **P07** | Evaluation | How do we measure quality? | `scoring_rubric`, `benchmark`, `llm_judge`, `curriculum_config` |
| **P08** | Architecture | How is the system designed? | `decision_record`, `diagram`, `component_map`, `agent_card` |
| **P09** | Config | What are the environment settings? | `env_config`, `feature_flag`, `rate_limit_config`, `secret_config` |
| **P10** | Memory | What should persist across sessions? | `entity_memory`, `knowledge_index`, `user_model`, `memory_summary` |
| **P11** | Feedback | How do we govern and improve? | `quality_gate`, `guardrail`, `content_monetization`, `audit_log` |
| **P12** | Orchestration | How do tasks flow between agents? | `workflow`, `pipeline_template`, `schedule`, `crew_template` |

## The Fractal Principle

The same 12-pillar structure repeats at every level of the system:

```text
System level:    N00 Genesis defines P01-P12 schema (source of truth)
Nucleus level:   N01-N07 each mirror all 12 pillars (N01/P01, N01/P02 ... N07/P12)
Builder level:   Each kind has 12 ISO files -- one instruction file per pillar
Artifact level:  Every artifact lives in exactly 1 pillar directory
```

This means: you always know where a thing lives. You always know how to find the instruction for building it. You always know what schema it must satisfy.

## Convention Over Configuration

| Principle | What It Means in Practice |
|-----------|--------------------------|
| Fixed pillar names | P01-P12 never renamed; community verticals (N08+) mirror the same 12 |
| One artifact, one pillar | No artifact lives in two pillars; routing is deterministic |
| Schema per pillar | Each `P{XX}/_schema.yaml` defines allowed fields; `cex_doctor.py` validates |
| Builder ISO per pillar | Each builder produces one instruction file per pillar (12 total) |
| Fractal repetition | Same structure at system, nucleus, builder, and artifact levels |

## Pillar Routing Quick Guide

| If the artifact is about... | Route to |
|-----------------------------|---------|
| Facts, definitions, research | P01 Knowledge |
| Agent identity, model config | P02 Model |
| Prompts, instructions to LLMs | P03 Prompt |
| External tools, APIs, MCP | P04 Tools |
| What users see / consume | P05 Output |
| Type definitions, contracts | P06 Schema |
| Tests, benchmarks, rubrics | P07 Evaluation |
| System design, decisions | P08 Architecture |
| Settings, flags, secrets | P09 Config |
| Persistent state, user data | P10 Memory |
| Quality gates, monetization | P11 Feedback |
| Workflows, schedules, crews | P12 Orchestration |

## Key Terms

| Term | Meaning |
|------|---------|
| pillar | One of 12 fixed taxonomic axes (P01-P12); every artifact lives in exactly one |
| fractal | Same 12-pillar structure repeats at system, nucleus, builder, and artifact levels |
| ISO file | One builder instruction file per pillar (12 per kind, 12-pillar coverage) |
| `_schema.yaml` | Pillar-level field contract validated by `cex_doctor.py` |
| convention over config | Fixed structure eliminates ambiguity; routing is deterministic |

## Further Reading

| Artifact | Why |
|----------|-----|
| [[kc_ep01_what_is_cexai]] | CEXAI overview and the composable property |
| [[kc_ep02_8f_pipeline]] | How F1 CONSTRAIN uses pillars to route every task |
| [[kc_ep04_kinds]] | The 300+ kinds that live inside these 12 pillars |
| [[kc_ep05_nuclei]] | How each nucleus mirrors the 12 pillars |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[kc_pillar_brief_p02_model_en]] | sibling | 0.35 |
| [[p01_faq_cex_common_questions]] | related | 0.34 |
| [[p06_kind_cex_artifact_type]] | downstream | 0.33 |
| [[mental_model_cex_architecture]] | related | 0.31 |
| [[bld_architecture_default]] | downstream | 0.31 |
| [[p06_schema_taxonomy]] | downstream | 0.29 |
| [[kc_pillar_brief_p01_knowledge_en]] | sibling | 0.29 |
| [[kc_pillar_brief_p03_prompt_en]] | sibling | 0.29 |
| [[spec_iso_defense_for_llms]] | downstream | 0.28 |
| [[system-prompt-builder]] | downstream | 0.28 |
