---
id: p06_is_builder_nucleus
kind: input_schema
8f: F1_constrain
pillar: P06
title: Input Schema -- Builder Nucleus
version: 1.0.0
created: 2026-03-30
updated: 2026-03-30
author: builder_agent
domain: meta-construction
quality: 9.0
tags: [input-schema, builder, N03]
tldr: What the builder accepts as input -- intent string, kind override, context, output dir, flags.
keywords: [intent, kind, pillar, domain, motor, kinds_meta.json, f3 inject, f4 reason, f6 produce]
density_score: 0.88
related:
  - p06_is_build_contract
  - p06_kind_cex_artifact_type
  - p06_ar_8f_pipeline
  - bld_schema_kind
  - bld_architecture_kind
---

# Input Schema: Builder Nucleus

## Primary Input

The builder accepts natural language intent. The Motor resolves it to kind(s).

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| intent | string | yes (or kind) | Natural language request |
| kind | string | no | Explicit kind override (bypasses Motor) |
| pillar | string P[0-9]{2} | no | Override pillar (usually derived) |
| context | string max 5000 | no | Additional context for F3 INJECT |
| domain | string | no | Domain scope |
| output_dir | path | no | Override output directory |
| dry_run | boolean | no (default false) | Simulate without writing |
| model | enum haiku/sonnet/opus | no | Override model selection |

## Validation Rules

| # | Rule | Pass condition | Failure mode |
|---|------|----------------|--------------|
| V1 | intent OR kind required | `intent is not None OR kind is not None` | reject at F1 with `MissingInputError` |
| V2 | kind must be canonical | `kind in kinds_meta.json` | reject with `UnknownKindError` + suggest top-3 via TF-IDF |
| V3 | context length cap | `len(context) <= 5000` | truncate to 5000 chars + log warning |
| V4 | output_dir writable | `os.access(output_dir, os.W_OK)` | reject with `PathNotWritableError` |
| V5 | pillar matches kind | `pillar == kinds_meta[kind]["pillar"]` if both provided | reject with `PillarMismatchError` |
| V6 | model tier valid | `model in {"haiku", "sonnet", "opus"}` | reject with `UnknownModelError` |
| V7 | model affects F4+F6 only | model override is consumed at F4 REASON and F6 PRODUCE; F1-F3 always run on the orchestrator's tier | (informational) |

> **Inventive Pride rule:** validation failures must surface the exact field, exact value,
> and the rule ID (V1..V7). Vague errors like "invalid input" cost minutes of debugging
> and accumulate as technical debt across thousands of build runs.

## Examples

| Intent | Resolved Kind | Pillar | Model | Notes |
|--------|--------------|--------|-------|-------|
| "create an agent for research" | agent | P02 | sonnet | matches V2; pillar auto-derived |
| "build workflow for deploy pipeline" | workflow | P12 | opus | opus chosen for multi-step reasoning |
| "scaffold KC about embeddings" | knowledge_card | P01 | sonnet | template-first match likely high |
| "register new kind called metric" | (kind_register tool) | -- | N/A | bypasses 8F; uses kind_register CLI |
| "create agent" with `pillar: P05` | -- | -- | -- | rejects at V5: `PillarMismatchError` (agent is P02) |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_is_build_contract]] | sibling | 0.41 |
| [[p06_kind_cex_artifact_type]] | related | 0.32 |
| [[p06_ar_8f_pipeline]] | related | 0.28 |
| [[bld_schema_kind]] | related | 0.28 |
| [[bld_architecture_kind]] | downstream | 0.28 |
