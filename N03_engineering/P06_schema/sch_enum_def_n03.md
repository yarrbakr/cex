---
id: sch_enum_def_n03
kind: enum_def
8f: F1_constrain
pillar: P06
nucleus: n03
title: Engineering Control Enum
version: 1.1
updated: "2026-05-02"
quality: null
strictness:
  closed_set: true
  immutable: true
  cardinality: 8
  python_realization: "enum.StrEnum (Python 3.11+) -- frozen-by-design via class statement; kw_only N/A for enums"
  rationale: "Inventive Pride -- enums are CLOSED. Drift via 'string status fields' destroys deterministic checks; StrEnum forbids extension at runtime"
tags: [schema, enum, engineering, governance, n03, closed-set, immutable, strenum]
keywords: [enum_def, schema, cardinality, mutability, compat_policy, reference_mode, snake_case, backward_additive]
density_score: 0.97
related:
  - sch_type_def_n03
  - bld_schema_enum_def
  - n00_enum_def_manifest
  - bld_schema_dataset_card
  - bld_schema_usage_report
---


<!-- 8F: F1 constrain=P06/enum_def F2 become=enum-def-builder F3 inject=nucleus_def_n03, n03-builder, kc_enum_def, P06_schema, sibling schemas
     F4 reason=closed-set runtime enum for engineering handoffs and governance F5 call=rg, Get-Content, apply_patch F6 produce=5883 bytes
     F7 govern=frontmatter+sections+tables+ascii+self-check F8 collaborate=save N03_engineering/P06_schema/sch_enum_def_n03.md -->

# Engineering Control Enum

## Purpose

| Field | Value |
|-------|-------|
| Mission fit | Reusable closed set for N03 engineering control states and escalation markers |
| Pride lens | Every value is sharp, non-overlapping, and worthy of reuse across artifacts |
| Primary use | Normalize status, certainty, and disposition fields in schema and config artifacts |
| Boundary | Finite literals only; no nested shape, no procedural rule, no scoring |
| Consumers | `type_def`, `validator`, `permission`, `rate_limit_config`, review workflows |
| Failure prevented | Drift caused by ad hoc wording like "ok", "done", "almost", or "maybe" |

## Schema

| Property | Type | Required | Value or Rule | Inventive Pride decision |
|----------|------|----------|---------------|--------------------------|
| enum_name | string | yes | `engineering_control_state` | One durable name instead of per-file synonyms |
| base_type | string | yes | `string` | Portable across YAML, JSON Schema, and Python |
| cardinality | integer | yes | `8` | Tight enough to stay memorable; broad enough to cover lifecycle |
| default | string | yes | `planned` | Forces deliberate promotion from intent to execution |
| case_style | string | yes | `snake_case` | Signature-grade consistency across nuclei |
| mutability | string | yes | `append_by_revision_only` | Values are governed, not casually edited |
| compat_policy | string | yes | `backward_additive` | New literals may be added, existing literals are stable |
| reference_mode | string | yes | `by_id` | Downstream artifacts should reference the enum, not copy it |

## Values

| Literal | Meaning | Use when | Avoid because |
|---------|---------|----------|---------------|
| `planned` | Identified but not yet acted on | Scope exists and resources are not yet engaged | It is not evidence of execution |
| `designing` | Structure is being specified | F1-F4 are active and choices are still being shaped | It is not a draft-ready result |
| `implementing` | Artifact is actively being built | F6 production is underway | It says nothing about correctness |
| `validating` | Binary or structural checks are running | F7 or pre-commit validators are engaged | It is not a final acceptance state |
| `approved` | Ready for trusted reuse | The artifact passed review and can be referenced broadly | It is stronger than "looks good" |
| `blocked` | Progress stopped by a named dependency | Another artifact, path, secret, or rule prevents movement | It must not hide uncertainty |
| `deprecated` | Kept for compatibility but no longer preferred | Consumers still exist but migration is underway | It is not deletion |
| `retired` | Removed from active use | Consumers are migrated and the state remains only for history | It is not recoverable without revision |

## Rationale

| Design choice | Why it exists | Pride expression |
|---------------|---------------|------------------|
| Eight literals only | A builder should recall the whole set without lookup fatigue | Precision over bloat |
| Verb-oriented progression | States map cleanly onto the 8F pipeline and review flow | Elegant fit beats generic status words |
| `deprecated` plus `retired` | Migration and end-state are different governance acts | Fine distinctions protect quality |
| `blocked` instead of `failed` | Operational blockage is different from poor artifact quality | Diagnose before judging |
| Stable `snake_case` | Reused in code, YAML, docs, and validators without translation | No sloppy format drift |
| Backward additive policy | Consumers can grow safely without rewriting old histories | Build for scale, not for today only |

## Example

```yaml
enum_name: engineering_control_state
base_type: string
default: planned
values:
  - literal: planned
    label: Planned
    description: Scoped but not yet started
  - literal: designing
    label: Designing
    description: Structure is under active design
  - literal: implementing
    label: Implementing
    description: Artifact is being produced
  - literal: validating
    label: Validating
    description: Checks are running
  - literal: approved
    label: Approved
    description: Cleared for reuse
  - literal: blocked
    label: Blocked
    description: Waiting on explicit dependency
  - literal: deprecated
    label: Deprecated
    description: Compatible but no longer preferred
  - literal: retired
    label: Retired
    description: Historical only
```

## Strictness Contract (Inventive Pride)

This is a CLOSED set. Add a literal -> bump schema version (backward additive).
Remove a literal -> create a v2 enum and migrate consumers. Mutate a literal
in place -> never. The Python realization MUST be `StrEnum`, not a plain string:

```python
from enum import StrEnum

class EngineeringControlState(StrEnum):
    PLANNED      = "planned"
    DESIGNING    = "designing"
    IMPLEMENTING = "implementing"
    VALIDATING   = "validating"
    APPROVED     = "approved"
    BLOCKED      = "blocked"
    DEPRECATED   = "deprecated"
    RETIRED      = "retired"

# Usage -- compile-time + runtime guarantees
state: EngineeringControlState = EngineeringControlState.PLANNED
assert state == "planned"   # StrEnum interops with raw strings for YAML/JSON
```

| Flag | Setting | Why |
|------|---------|-----|
| `closed_set=true` | StrEnum class | Adding values requires an explicit version bump (`backward_additive` policy) |
| `frozen` (enum) | StrEnum is frozen by language | Members cannot be reassigned after definition |
| `immutable` | enum members are singletons | Comparison is identity-fast; no allocation cost |

**Refactor invariant:** any caller using a raw string instead of the enum
is a code smell. Type-check with mypy --strict will flag mismatches.

## Reference Use

| Artifact kind | Field example | Benefit |
|---------------|---------------|---------|
| `type_def` | `lifecycle_state` | Shared semantics across engineering types |
| `validator` | `allowed_state` | Deterministic pass/fail checks |
| `path_config` | `state_gate` | Release paths can be tied to explicit states |
| `permission` | `execution_state` | Dangerous writes can be denied unless approved |
| `secret_config` | `rotation_state` | Secret lifecycle remains auditable |
| `rate_limit_config` | `policy_state` | Budget policies can be promoted deliberately |

## Properties

| Property | Value |
|----------|-------|
| Nucleus | `n03` |
| Pillar | `P06` |
| Kind | `enum_def` |
| Enum name | `engineering_control_state` |
| Default | `planned` |
| Values | `8` |
| Compatibility | `backward_additive` |
| Lens | `Inventive Pride` |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[sch_type_def_n03]] | related | 0.43 |
| [[bld_schema_enum_def]] | related | 0.35 |
| [[n00_enum_def_manifest]] | related | 0.34 |
| [[bld_schema_dataset_card]] | related | 0.34 |
| [[bld_schema_usage_report]] | related | 0.34 |
