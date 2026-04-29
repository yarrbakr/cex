---
id: kc_ep04_kinds
kind: knowledge_card
pillar: P01
nucleus: n04
title: "300+ Kinds -- The Artifact Type Taxonomy"
version: 1.0.0
created: "2026-04-29"
updated: "2026-04-29"
author: knowledge-card-builder
domain: taxonomy
course: cexai_video_series
quality: null
tags: [knowledge_card, video_series, companion, cexai, kinds_taxonomy]
tldr: "CEXAI defines 300+ artifact kinds registered in kinds_meta.json -- each with a pillar, builder (12 ISOs), and schema; kinds enable typed search, composition, and zero-token structural validation."
when_to_use: "After watching Ep04 -- to recall what a kind is, see 10 example kinds, and understand why types enable quality governance."
keywords: [artifact kinds, kind taxonomy, knowledge_card agent workflow, kinds_meta]
long_tails:
  - what is a kind in cexai and how many are there
  - how do kinds enable quality governance in cexai
axioms:
  - "ALWAYS declare the kind in frontmatter before generating an artifact -- the kind determines the builder, schema, and validation gates."
  - "NEVER invent a new kind without checking kinds_meta.json first -- composition gaps are not category gaps."
  - "IF a concept fits two kinds, use composition: produce both and link them via wikilinks."
linked_artifacts:
  primary: null
  related: [kc_ep03_twelve_pillars, kc_ep01_what_is_cexai, kc_ep02_8f_pipeline]
density_score: 0.90
data_source: "docs/WHITEPAPER.md Section 2.1 + .cex/kinds_meta.json"
related:
  - p06_kind_cex_artifact_type
  - bld_architecture_kind
  - kind-builder
  - p01_faq_cex_common_questions
  - bld_collaboration_kind
  - bld_instruction_kind
  - bld_knowledge_card_kind
  - bld_architecture_default
  - bld_schema_kind
  - spec_iso_defense_for_llms
---

# 300+ Kinds -- The Artifact Type Taxonomy

## Quick Reference

```yaml
topic: kinds taxonomy
scope: What a kind is, 10 examples, kind structure, why types matter
owner: N00 Genesis (kind registry) / n04 (Knowledge)
criticality: high
episode: Ep04 -- Kinds (300+)
```

## What Is a Kind

A **kind** is a typed category of AI work product. Every artifact in CEXAI belongs to exactly one kind. The kind determines:
- **which builder** to load (12 ISO instruction files)
- **which schema** to validate against (`P{XX}/_schema.yaml`)
- **which pillar** directory to save to
- **what byte cap** applies
- **what hard gates** must pass before publication

The kind registry lives in `.cex/kinds_meta.json` (301 kinds as of v1.5.0). F1 CONSTRAIN resolves the kind from user intent before any generation begins.

## Four Structural Components of Every Kind

| Component | Where It Lives | Purpose |
|-----------|---------------|---------|
| **YAML frontmatter** | Top of every `.md` artifact | Machine-readable identity: id, kind, pillar, version, quality, tags |
| **Builder** | `archetypes/builders/{kind}-builder/` (12 ISO files) | Specifies exactly what the artifact must contain, per pillar |
| **Schema** | `P{XX}/_schema.yaml` | Constrains allowed fields; validated by `cex_doctor.py` |
| **Validation gates** | H01-H06 universal + H07+ kind-specific | Hard gates that block publication on failure |

## 10 Example Kinds

| Kind | Pillar | Builder | What It Contains | Byte Cap |
|------|--------|---------|-----------------|---------|
| `knowledge_card` | P01 | knowledge-card-builder | Atomic, searchable fact -- density >= 0.8 | 5120B |
| `agent` | P02 | agent-builder | Agent identity, capabilities, tools, fallback chain | 5120B |
| `prompt_template` | P03 | prompt-template-builder | Reusable prompt with variables, context slots, output spec | 4096B |
| `landing_page` | P05 | landing-page-builder | Full HTML page: responsive, SEO, accessibility, CTA | 32768B |
| `workflow` | P12 | workflow-builder | Step-by-step process: pre/step/post/error/fallback | 8192B |
| `benchmark` | P07 | benchmark-builder | Performance test: criteria, baseline, pass threshold | 4096B |
| `guardrail` | P11 | guardrail-builder | Safety constraint: trigger, action, escalation path | 4096B |
| `mcp_server` | P04 | mcp-server-builder | Tool definition: endpoint, auth, input/output schema | 6144B |
| `scoring_rubric` | P07 | scoring-rubric-builder | Evaluation dimensions, weights, 0-10 scale | 4096B |
| `diagram` | P08 | diagram-builder | Architecture or flow diagram in ASCII or Mermaid | 8192B |

## Why Types Enable Quality Governance

```text
Without types (raw LLM):
  output = string
  validation = manual review
  search = keyword grep
  composition = copy-paste
  quality = unknown

With kinds (CEXAI):
  output = typed artifact (kind=knowledge_card, pillar=P01)
  validation = cex_doctor.py (deterministic, 0 tokens)
  search = cex_retriever.py (TF-IDF, 0 tokens)
  composition = wikilinks + F3 INJECT
  quality = structural score + peer review
```

## The kind -> builder -> artifact Chain

```text
User: "document React patterns"
        |
F1 CONSTRAIN: kind=knowledge_card, pillar=P01
        |
F2 BECOME: loads archetypes/builders/knowledge-card-builder/ (12 ISOs)
        |
F6 PRODUCE: generates p01_kc_react_patterns.md with frontmatter + body
        |
F7 GOVERN: cex_doctor.py validates H01-H06 + density >= 0.8
        |
F8 COLLABORATE: saved to P01_knowledge/, compiled, committed, indexed
```

## Kind Categories by Pillar (Sample)

| Pillar | Kind Count (approx) | Core Kinds |
|--------|-------------------|------------|
| P01 Knowledge | ~30 | knowledge_card, glossary_entry, faq, citation |
| P02 Model | ~25 | agent, personality, nucleus_def, model_provider |
| P03 Prompt | ~20 | system_prompt, prompt_template, chain, tagline |
| P05 Output | ~35 | landing_page, course_module, formatter, report |
| P07 Evaluation | ~20 | scoring_rubric, benchmark, llm_judge, quality_gate |
| P12 Orchestration | ~25 | workflow, pipeline_template, crew_template, schedule |

## Taxonomy Hygiene Rule

Before proposing a new kind, answer:
1. Does an existing kind cover this? (check kinds_meta.json)
2. Is this a composition of two existing kinds?
3. Does this need its own builder (12 ISOs) and schema?
4. Is this a pillar gap or a domain gap?
5. Will this kind be produced at least 10 times?

If 3+ answers are "no" -- use composition, not a new kind.

## Key Terms

| Term | Meaning |
|------|---------|
| kind | Typed category of AI artifact; determines builder, schema, validation, byte cap |
| kinds_meta.json | Central registry of 301 kinds with metadata |
| builder ISO | One instruction file per pillar (12 per kind); loaded at F2 BECOME |
| frontmatter | YAML header declaring id, kind, pillar, version, quality, tags |
| `quality: null` | Design invariant: artifacts never self-score |

## Further Reading

| Artifact | Why |
|----------|-----|
| [[kc_ep03_twelve_pillars]] | The 12 pillars kinds live inside |
| [[kc_ep02_8f_pipeline]] | How F1 CONSTRAIN resolves the kind from user intent |
| [[kc_ep05_nuclei]] | Which nucleus produces which kinds |
| [[kc_ep01_what_is_cexai]] | CEXAI overview and why types matter |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_kind_cex_artifact_type]] | downstream | 0.49 |
| [[bld_architecture_kind]] | downstream | 0.43 |
| [[kind-builder]] | downstream | 0.34 |
| [[p01_faq_cex_common_questions]] | related | 0.34 |
| [[bld_collaboration_kind]] | downstream | 0.31 |
| [[bld_instruction_kind]] | downstream | 0.30 |
| [[bld_knowledge_card_kind]] | sibling | 0.30 |
| [[bld_architecture_default]] | downstream | 0.29 |
| [[bld_schema_kind]] | downstream | 0.29 |
| [[spec_iso_defense_for_llms]] | downstream | 0.27 |
