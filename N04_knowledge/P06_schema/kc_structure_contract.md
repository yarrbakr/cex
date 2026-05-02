---
id: p06_schema_kc_structure
kind: schema
8f: F1_constrain
pillar: P06
title: "KC Structure Contract"
version: 1.1.0
created: 2026-03-31
updated: "2026-05-02"
author: n07_orchestrator
domain: knowledge-management
quality: null
tags: [schema, n04, kc, structure, frontmatter, format, contract]
tldr: "Standard KC format: required frontmatter, section order, density rules, anti-patterns. Every knowledge_card artifact must comply."
keywords: [kc structure contract, standard kc format, required frontmatter, section order, density rules, schema, structure, frontmatter, format, quality null, anti-patterns, density score]
density_score: null
<<<<<<< HEAD
updated: "2026-05-02"
=======
>>>>>>> mission/self_hydration_n04
related:
  - bld_schema_model_registry
  - bld_schema_experiment_tracker
  - bld_schema_dataset_card
  - bld_schema_integration_guide
  - bld_schema_multimodal_prompt
  - freshness_contract
  - taxonomy_contract
  - embedding_contract
  - export_format_contract
  - quality_gate_knowledge
  - kc_knowledge_vocabulary
---

# KC Structure Contract

## Required Frontmatter

| Field | Type | Example | Required by |
|-------|------|---------|-------------|
| id | string (snake_case) | p01_kc_chain_of_thought | cex_doctor.py |
| kind | literal: knowledge_card | knowledge_card | cex_doctor.py |
| type | enum: kind\|domain\|platform\|infrastructure | domain | cex_evolve.py |
| pillar | enum: P01-P12 | P01 | cex_doctor.py |
| title | string (5-80 chars) | "Chain-of-Thought Prompting" | cex_doctor.py |
| version | semver | 1.0.0 | cex_compile.py |
| created | date (ISO-8601) | 2026-03-31 | cex_doctor.py |
| author | string | n04_knowledge | cex_doctor.py |
| domain | string (kebab-case) | llm-patterns | cex_evolve.py |
| quality | null or float | null (on creation) | F7 GOVERN |
| tags | list[string] (3-10) | [cot, reasoning, llm] | cex_doctor.py |
| tldr | string (20-200 chars) | "Step-by-step reasoning..." | cex_index.py |
| keywords | list[string] (3-8) | [chain-of-thought, cot] | cex_retriever.py |
| density_score | float 0-1 (or null) | 0.92 | cex_evolve.py |
| updated | date | 2026-05-02 | freshness_contract |
| related | list[string] | [related_id1, related_id2] | cex_index.py |

## Optional but Recommended

| Field | Purpose | Example |
|-------|---------|---------|
| `subdomain` | Sub-domain narrowing | `vector-search` |
| `when_to_use` | Trigger context | "Use when query is fuzzy or unstructured" |
| `axioms` | Inviolable rules list | `["Never strip wikilinks"]` |
| `kc_type` | Sub-type of knowledge_card | `meta_kc`, `vocabulary`, `pillar_brief` |
| `frozen` | Lifecycle exemption | `true` (skips freshness audit) |
| `requires_external_context` | Preflight signal | `true` (web sources needed) |
| `8f` | Primary 8F function | `F3_inject` |

## Section Order
1. H1 title (matches frontmatter title)
2. Core concept (1-3 paragraphs max)
3. Tables/structured data (primary content)
4. CEX Integration (how it connects to the system)
5. Cross-pillar references (optional but encouraged)
6. Related Artifacts (auto-rendered by `cex_index.py`)

## Density Rules
- No "In this KC we will discuss..." -> just discuss it
- Tables over prose when data is structured
- Maximum 2KB for focused KCs, 4KB for comprehensive, 8KB hard cap
- Every sentence must pass: "if I delete this, does the KC lose value?"
- Density score target >= 0.85; anything < 0.78 is BLOCKING per Severity Matrix

## Anti-Patterns

| Wrong | Correct | Why |
|-------|---------|-----|
| `quality: 8.5` | `quality: null` | Never self-score on creation (F7 GOVERN owns it) |
| Missing `tldr` field | Required 20-200 char summary | `cex_index.py` uses tldr for SERPs |
| `title: "This KC explains..."` | `title: "Chain-of-Thought"` | Direct naming, not meta |
| 3 intro paragraphs | 1 focused paragraph | Density rule violation |
| Prose list of 8 items | Table with 8 rows | Structured data needs tables |
| Two `quality:` keys in frontmatter | One key, value `null` | YAML parsers may keep last; ambiguous |
| Bullet of `- emoji status` | ASCII tag like `[OK]`, `[FAIL]` | cp1252 / Windows terminal renders emoji as `?` |
| Missing `related: []` | At least 3 related ids | `cex_index.py` cross-link graph breaks |
| Inventing a synonym for an existing kind | Use canonical kind from `kinds_meta.json` | semantic drift; see `kc_knowledge_vocabulary` |

## Density Counter-Examples

| Padding pattern | Replace with |
|-----------------|--------------|
| "It is important to note that this KC..." | (delete entirely) |
| "As you can see in the table above..." | (delete; the table is its own evidence) |
| "Furthermore, additionally, moreover" | (single connector or delete) |
| "We will now examine..." | (just present the data) |

## Edge Cases (when defaults do not apply)

| Case | Adjustment | Rationale |
|------|------------|-----------|
| Living-doc KCs (vocabulary, glossary, lens index) | Allow >=4KB body, density >=0.80 | Reference value justifies length |
| Audit reports (`audit_report` kind) | density may be 0.70-0.78 | Tabular data with low NLP density is OK |
| Few-shot examples (`few_shot_example`) | density rule waived | Inline LLM completions are the content |
| Memory snapshots (`memory_scope`) | freshness rules from freshness_contract apply | Faster decay than design KCs |

## Schema Validation Tools

| Tool | Scope | Severity on fail |
|------|-------|-------------------|
| `cex_doctor.py` | Required fields, sizes | BLOCKING (FAIL) |
| `kc_validator.py` | Density, anti-patterns, cross-refs | HIGH (block publish) |
| `cex_compile.py` | YAML parses, frontmatter sane | BLOCKING (FAIL) |
| `cex_index.py` | Wikilinks resolve, related[] valid | MEDIUM (WARN) |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_schema_model_registry]] | sibling | 0.35 |
| [[bld_schema_experiment_tracker]] | sibling | 0.34 |
| [[bld_schema_dataset_card]] | sibling | 0.32 |
| [[bld_schema_integration_guide]] | sibling | 0.31 |
| [[bld_schema_multimodal_prompt]] | sibling | 0.30 |
| [[freshness_contract]] | sibling | 0.40 |
| [[taxonomy_contract]] | sibling | 0.38 |
| [[embedding_contract]] | sibling | 0.30 |
| [[export_format_contract]] | sibling | 0.28 |
| [[quality_gate_knowledge]] | downstream | 0.30 |
| [[kc_knowledge_vocabulary]] | related | 0.30 |
