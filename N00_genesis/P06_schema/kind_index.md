---
id: n00_p06_kind_index
kind: knowledge_card
8f: F3_inject
pillar: P06
nucleus: n00
title: "P06 Schema -- Kind Index"
version: 1.0
quality: 8.9
tags: [index, p06, archetype, n00]
density_score: 1.0
related:
  - n00_p02_kind_index
  - n00_p08_kind_index
  - n00_p03_kind_index
  - n00_p05_kind_index
  - audit_self_review_n03
---

<!-- 8F: F1=knowledge_card P06 F2=knowledge-card-builder F3=kinds_meta+schema F4=plan F5=scan F6=produce F7=gate F8=save -->

## Purpose
Master index of all 8 kinds in pillar P06. Reference for /mentor, nucleus builders, and the 8F pipeline.

## Pillar: P06 Schema
Data contracts and type definitions: API references, input schemas, validation rules, interface specifications, and enum definitions. The structural layer ensuring agent I/O integrity.

## Kinds in P06

| Kind | Purpose | Primary Nucleus | Builder |
|------|---------|-----------------|---------|
| `api_reference` | API reference doc with endpoints, params, responses, auth, examples | N03 | `api_reference-builder` |
| `edit_format` | LLM-to-host file change format specification | N03 | `edit_format-builder` |
| `enum_def` | Enumeracao reutilizavel | N03 | `enum_def-builder` |
| `input_schema` | Input contract | N03 | `input_schema-builder` |
| `interface` | Agent-to-agent integration contract | N03 | `interface-builder` |
| `type_def` | Custom type definition | N03 | `type_def-builder` |
| `validation_schema` | Post-generation validation contract (system applies, LLM does not see) | N03 | `validation_schema-builder` |
| `validator` | Validation rule (pre-commit, quality gate) | N03 | `validator-builder` |

## Usage
```python
# Build any of these via 8F:
python _tools/cex_8f_runner.py "your intent" --kind {kind} --execute
```

## CoC Hierarchy Note
These 8 kinds follow the convention-over-configuration hierarchy: each instance
(N01-N07) inherits this schema and fills the variables for its sin lens.
N00_genesis holds the canonical archetype; nuclei hold the instantiated versions.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[n00_p02_kind_index]] | sibling | 0.44 |
| [[n00_p08_kind_index]] | sibling | 0.40 |
| [[n00_p03_kind_index]] | sibling | 0.40 |
| [[n00_p05_kind_index]] | sibling | 0.38 |
| [[audit_self_review_n03]] | downstream | 0.34 |
