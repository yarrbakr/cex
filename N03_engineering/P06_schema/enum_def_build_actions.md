---
id: p06_ed_build_actions
kind: enum_def
8f: F1_constrain
pillar: P06
title: "Enum Definitions -- Build Actions and CEX Constants"
version: 1.1.0
created: 2026-04-17
updated: "2026-05-02"
author: n03_engineering
domain: artifact-construction
quality: null
strictness:
  closed_set: true
  immutable: true
  python_realization: "enum.StrEnum + typing.Literal mirrors for type-narrowing in callers"
  rationale: "Inventive Pride -- BUILD_ACTION, PILLAR, NUCLEUS, SIGNAL_EVENT are deterministic dispatch keys. A typo MUST fail at parse time, not at the orchestrator. Closed sets + StrEnum + Literal aliases = three layers of strictness"
tags: [enum-def, build-actions, N03, constants, pillar, nucleus, verb, closed-set, immutable, strenum]
tldr: "Canonical enumerations for all CEX build-time constants: BUILD_ACTION, PILLAR, NUCLEUS, MODEL_TIER, SIGNAL_EVENT, QUALITY_TIER, PIPELINE_FUNCTION. Machine-parseable source of truth for all 301 builders."
keywords: [build action, artifact path, schema migration, quality gate, domain group, operational agent, sin lens, archetype]
density_score: 0.93
updated: "2026-04-17"
related:
  - spec_nucleus_interconnection_map
  - mental_model_cex_architecture
  - bld_knowledge_card_nucleus_def
  - n00_readme
  - p06_td_cex_types
---

# Enum Definitions: Build Actions and CEX Constants

## BUILD_ACTION

Controls how N03 treats the target artifact path during a build task.

| Value | Description | Behavior |
|-------|-------------|---------|
| CREATE | Produce new artifact from scratch | Fail if file exists unless `force=true` |
| REWRITE | Discard existing, build fresh | Overwrites unconditionally; preserves git history |
| MIGRATE | Update structure while preserving content | Loads existing, applies schema migration, saves |
| IMPROVE | Raise quality score of existing artifact | F7 GOVERN -> identify gaps -> targeted F6 patch |
| VALIDATE | Run quality gate only, no write | F7 only; outputs score without modifying file |

**Default:** CREATE  
**Closed set:** no new values expected without spec update.

## PILLAR

The 12 domain groups that organize all 300 kinds.

| Value | Name | Primary Domain |
|-------|------|----------------|
| P01 | Knowledge | Storage, retrieval, knowledge cards |
| P02 | Model | Agent definitions, providers, configs |
| P03 | Prompt | Templates, actions, chains, reasoning |
| P04 | Tools | External capabilities, APIs, executors |
| P05 | Output | Production artifacts, formatters |
| P06 | Schema | Data contracts, types, interfaces |
| P07 | Evaluation | Quality, scoring, testing, benchmarks |
| P08 | Architecture | System structure, diagrams, decisions |
| P09 | Config | Runtime settings, secrets, environments |
| P10 | Memory | State, context, indexing, summarization |
| P11 | Feedback | Learning, correction, loops, guardrails |
| P12 | Orchestration | Workflows, dispatch, scheduling |

**Closed set:** P01-P12 are fixed; new domains must extend existing pillars.

## NUCLEUS

The 8 operational agents of the CEX system.

| Value | Name | Sin Lens | Domain |
|-------|------|----------|--------|
| n00 | Genesis | (archetype) | template, pre-sin |
| n01 | Intelligence | analytical_envy | research, analysis |
| n02 | Marketing | creative_lust | copy, campaigns |
| n03 | Engineering | inventive_pride | build, schema, architecture |
| n04 | Knowledge | knowledge_gluttony | docs, RAG, indexing |
| n05 | Operations | gating_wrath | infra, testing, CI/CD |
| n06 | Commercial | strategic_greed | pricing, sales, revenue |
| n07 | Orchestrator | orchestrating_sloth | dispatch, coordination |

**Closed set:** N00-N07; new nuclei (N08+) require nucleus bootstrap protocol.

## MODEL_TIER

Model selection tiers used in BuildTask and nucleus routing.

| Value | Model | Context | Use Case |
|-------|-------|---------|---------|
| haiku | claude-haiku-4-5 | 200K | fast classification, preflight |
| sonnet | claude-sonnet-4-6 | 200K | N01, N02, N04, N05, N06 standard |
| opus | claude-opus-4-7 | 1M | N03, N07 high-effort builds |

**Open set:** new model tiers added when new models become available.

## SIGNAL_EVENT

Completion events sent by nuclei via signal_writer.

| Value | Meaning | Sent By |
|-------|---------|---------|
| complete | Wave task complete, artifacts produced | Any nucleus on success |
| error | Task failed, no usable artifacts | Any nucleus on unrecoverable failure |
| partial | Some artifacts complete, some failed | Nucleus when partial delivery |
| ready | Nucleus booted and awaiting task | Boot scripts |

**Closed set:** N07 lifecycle depends on these 4 values.

## QUALITY_TIER

Score-derived quality classification for artifacts.

| Value | Score Range | Meaning |
|-------|-------------|---------|
| exemplary | >= 9.5 | Best-in-class, can be used as builder example |
| excellent | >= 9.0 | Production-ready, CEX target |
| good | >= 8.0 | Acceptable for most uses |
| acceptable | >= 7.0 | Needs improvement but usable |
| below_floor | < 7.0 | Blocked from publication |
| unscored | null | Not yet peer-reviewed |

**Closed set:** tiers map to 8F quality floor (7.0 minimum for publication).

## PIPELINE_FUNCTION

The 8 (plus sub-steps) functions in the CEX reasoning pipeline.

| Value | Name | Mandatory | Description |
|-------|------|-----------|-------------|
| F1 | CONSTRAIN | yes | Resolve kind, pillar, schema |
| F2 | BECOME | yes | Load builder ISOs (13 per kind) |
| F2b | SPEAK | yes | Load controlled vocabulary KC |
| F3 | INJECT | yes | Assemble context: KCs, examples, brand, memory |
| F3b | PERSIST | no | Declare new knowledge for persistence |
| F3c | GROUND | no | Record provenance of injected sources |
| F4 | REASON | yes | Plan sections, approach, construction triad |
| F5 | CALL | yes | Use tools: compile, doctor, index, signal |
| F6 | PRODUCE | yes | Generate complete artifact with frontmatter + body |
| F7 | GOVERN | yes | Validate H01-H07 gates, run 12LP, score 5D |
| F7b | LEARN | no | Capture feedback signals after scoring |
| F8 | COLLABORATE | yes | Save, compile, commit, signal |

**Closed set:** F1-F8 are fixed; sub-steps (F2b, F3b, F3c, F7b) are optional extensions.

## Strictness Contract (Inventive Pride)

Every closed-set enum on this page MUST be realized as `StrEnum` plus a
parallel `typing.Literal` alias for callers that need keyword-argument
type narrowing without importing the enum. Open sets (`MODEL_TIER`) MUST
use a `Protocol` / runtime registry rather than a Literal.

```python
from enum import StrEnum
from typing import Literal

class BuildAction(StrEnum):
    CREATE   = "CREATE"
    REWRITE  = "REWRITE"
    MIGRATE  = "MIGRATE"
    IMPROVE  = "IMPROVE"
    VALIDATE = "VALIDATE"

# Literal alias mirrors enum -- forced 1:1 by mypy --strict
BuildActionLiteral = Literal["CREATE", "REWRITE", "MIGRATE", "IMPROVE", "VALIDATE"]

class SignalEvent(StrEnum):
    COMPLETE = "complete"
    ERROR    = "error"
    PARTIAL  = "partial"
    READY    = "ready"

SignalEventLiteral = Literal["complete", "error", "partial", "ready"]
```

| Flag | Setting | Why |
|------|---------|-----|
| `closed_set=true` | StrEnum + parallel Literal | Three layers: language closure, runtime closure, type checker closure |
| `frozen` (member) | StrEnum members are singletons | Cannot be reassigned; identity comparison is the fast path |
| `kw_only=true` (callers) | callers consuming these enums use kw-only signatures | `dispatch(action=BuildAction.CREATE, nucleus=Nucleus.N03)` is unambiguous |

**Refactor invariant:** add a value -> bump version (additive); remove a value
-> create v2 enum + migrate; rename a value -> never. Open `MODEL_TIER` is
the deliberate exception.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_nucleus_interconnection_map]] | upstream | 0.38 |
| [[mental_model_cex_architecture]] | upstream | 0.37 |
| [[bld_knowledge_card_nucleus_def]] | upstream | 0.36 |
| [[n00_readme]] | upstream | 0.34 |
| [[p06_td_cex_types]] | related | 0.32 |
