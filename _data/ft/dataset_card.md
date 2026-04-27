---
id: dataset_card_cex_student
kind: dataset_card
pillar: P01
title: "CEX Student Training Dataset"
version: 1.0.0
created: "2026-04-25"
author: n07_orchestrator
domain: fine-tuning
quality: null
tags: [dataset, fine-tuning, cex-student, alpaca, qlora, gemma2]
tldr: "4,112 training pairs for cex-student model across 7 task types and 300 kinds"
density_score: 0.90
keywords: [dataset card, fine-tuning, cex-student, QLoRA, instruction tuning]
8f: F6_produce
related:
  - spec_student_model
  - p06_kind_cex_artifact_type
  - n00_eval_dataset_manifest
  - n00_dataset_card_manifest
  - p06_td_cex_types
---

# CEX Student Training Dataset

## Dataset Description

Training and evaluation dataset for the cex-student distilled model (gemma2:9b base,
QLoRA fine-tuned). Generated from the CEX repository's 3,550 verified artifacts,
300 kinds, 12 pillar schemas, and operational handoffs.

The dataset covers 7 task types that map to the student model's 4 core capabilities:
intent classification, artifact completion, frontmatter validation, and handoff drafting,
plus 3 supporting capabilities (8F pipeline reasoning, vocabulary, error correction).

## Dataset Structure

### Data Splits

| Split | Pairs | Kinds | Purpose |
|-------|-------|-------|---------|
| Train | 3,746 | 271 | QLoRA fine-tuning |
| Eval | 366 | 30 | Holdout evaluation |
| **Total** | **4,112** | **301** | |

Kind-level split enforced: all examples of a given kind go to train OR eval,
never both. Zero contamination verified.

### Task Type Distribution

| Task Type | Train | Eval | Total | Share |
|-----------|-------|------|-------|-------|
| intent_classification | 1,186 | 136 | 1,322 | 32.1% |
| artifact_completion | 1,017 | 108 | 1,125 | 27.4% |
| 8f_pipeline_reasoning | 540 | 60 | 600 | 14.6% |
| vocabulary_terminology | 432 | 23 | 455 | 11.1% |
| frontmatter_validation | 234 | 17 | 251 | 6.1% |
| error_correction | 204 | 22 | 226 | 5.5% |
| handoff_drafting | 133 | 0 | 133 | 3.2% |

### Data Fields

Each JSONL line contains:

| Field | Type | Description |
|-------|------|-------------|
| instruction | string | Task instruction for the model |
| input | string | Context, constraints, or metadata for the task |
| output | string | Expected model response (artifact, classification, validation) |
| task_type | string | One of 7 task types (see distribution above) |
| kind | string | CEX kind from the 300-kind taxonomy |
| pillar | string | CEX pillar (P01-P12) |
| source | string | Data provenance (repo_artifact, template_expansion, etc.) |

### Pillar Coverage

| Pillar | Train Pairs | Description |
|--------|-------------|-------------|
| P01 | 667 | Knowledge (KCs, RAG, embeddings) |
| P02 | 274 | Model (agents, providers, boot) |
| P03 | 273 | Prompt (templates, chains, system prompts) |
| P04 | 393 | Tools (CLI, MCP, browser, API) |
| P05 | 208 | Output (landing pages, formatters, parsers) |
| P06 | 156 | Schema (types, validation, contracts) |
| P07 | 264 | Evaluation (quality gates, benchmarks, rubrics) |
| P08 | 169 | Architecture (agent cards, diagrams, decisions) |
| P09 | 359 | Config (env, rate limits, secrets, features) |
| P10 | 242 | Memory (indexes, scopes, entity memory) |
| P11 | 332 | Feedback (bugloops, learning records, guardrails) |
| P12 | 409 | Orchestration (workflows, dispatch, schedules) |

## Dataset Creation

### Source Material

- 3,550 verified artifacts from the CEX repository
- 300 kinds in `.cex/kinds_meta.json`
- 12 pillar schemas in `N00_genesis/P{01-12}_*/_schema.yaml`
- 296 prompt compiler patterns in `p03_pc_cex_universal.md`
- 35 operational handoffs in `.cex/runtime/handoffs/`
- Metaphor dictionary (19KB, 200+ term mappings)
- 7 domain vocabulary KCs

### 7 Generators

| Generator | Method | Pairs | Source |
|-----------|--------|-------|--------|
| G1 artifact_completion | Extract real artifacts, format as instruction/output | 1,125 | Repo artifacts |
| G2 intent_classification | Template expansion + verb variations + KC enrichment | 1,322 | kinds_meta + prompt_compiler |
| G3 frontmatter_validation | Valid/corrupted frontmatter pairs from compiled YAMLs | 251 | Compiled artifacts + schemas |
| G4 handoff_drafting | Real handoffs + spec-derived variants | 133 | Handoffs + specs |
| G5 pipeline_reasoning | 8F traces from builder ISOs | 600 | Builder prompt + eval ISOs |
| G6 vocabulary | CEX metaphor + domain term mappings | 455 | Metaphor dict + vocab KCs |
| G7 error_correction | Broken artifact + fix from feedback ISOs | 226 | Feedback ISOs |

### Post-Processing Pipeline

1. **Deduplication**: hash(instruction + output[:500]) -- removed 1,707 duplicates
2. **Language filter**: regex reject PT-BR contamination -- removed 6 pairs
3. **Length filter**: drop outputs < 50 chars -- removed 13 pairs
4. **Kind-level split**: 271 train kinds, 30 holdout eval kinds (min 2 per pillar)

### Output Length Statistics

| Metric | Value |
|--------|-------|
| Min | 51 chars |
| Max | 32,896 chars |
| Median | 273 chars |
| Mean | 1,963 chars |

## Considerations for Using the Data

### Intended Use

Fine-tuning a local student model (gemma2:9b) for CEX secretariat tasks in a
model cascade architecture. The student handles structural tasks ($0 inference),
while Claude Opus handles judgment-only tasks.

### Limitations

- Dataset is CEX-domain-specific; not suitable for general instruction tuning
- G1 artifact_completion yields shorter outputs than real artifacts (training
  context limited to 8192 tokens)
- G2 intent classification relies on template expansion, not real user queries
- G4 handoff drafting has only 133 pairs (smallest generator)
- Total 4,112 pairs is below the initial ~8,635 estimate due to aggressive dedup

### Bias and Fairness

- EN-only: all content is English (by design, per project policy)
- CEX vocabulary bias: model will use CEX terminology (kinds, pillars, 8F)
- No PII or user data: all pairs are synthetically generated from repository content

## Generation Tool

```bash
python _tools/cex_ft_dataset.py --generate all
python _tools/cex_ft_dataset.py --stats _data/ft/cex_student_train.jsonl
python _tools/cex_ft_dataset.py --validate _data/ft/cex_student_train.jsonl
```

## Files

| File | Size | Description |
|------|------|-------------|
| `cex_student_train.jsonl` | ~8.7MB | Training split (3,746 pairs) |
| `cex_student_eval.jsonl` | ~870KB | Evaluation split (366 pairs) |
| `dataset_stats.json` | 1KB | Generation statistics |
| `generator_config.yaml` | 4KB | Per-generator configuration |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_student_model]] | downstream | 0.37 |
| [[p06_kind_cex_artifact_type]] | downstream | 0.30 |
| [[n00_eval_dataset_manifest]] | downstream | 0.27 |
| [[n00_dataset_card_manifest]] | related | 0.26 |
| [[p06_td_cex_types]] | downstream | 0.25 |
