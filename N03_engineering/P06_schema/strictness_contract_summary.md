---
id: p06_sc_strictness_summary
kind: knowledge_card
8f: F7_govern
pillar: P06
nucleus: n03
title: "Strictness Contracts -- N03 Type Surface Summary"
version: 1.0.0
created: "2026-05-02"
updated: "2026-05-02"
author: n03_engineering
domain: type-strictness
quality: null
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
crew_role: type_refactor
sin_lens: inventive_pride
strictness:
  frozen: true
  slots: true
  kw_only: true
  rationale: "Inventive Pride -- this summary itself documents the strictness contract; it is a fact about a fixed set of types, hence frozen"
tags: [knowledge_card, strictness, type_refactor, inventive_pride, deep_hydration, frozen, slots, kw_only]
tldr: "N03 type surface has 7 artifacts now under maximum strictness contract: frozen + slots + kw_only on value_object/aggregate_root/type_def, closed-set + StrEnum on enum_def, immutable + frozen on event_schema. mypy --strict + audit lineage protected."
keywords: [strictness contract, frozen dataclass, slots, kw_only, immutable, closed set, strenum, audit lineage, mypy strict, inventive pride]
density_score: 0.92
related:
  - value_object_quality_score
  - aggregate_root_artifact
  - type_def_cex_types
  - sch_type_def_n03
  - sch_enum_def_n03
  - enum_def_build_actions
  - event_schema_nucleus_signal
---

# Strictness Contracts: N03 Type Surface Summary

This card is the audit artifact for Role 1 (`type_refactor`) of mission
`MISSION_DEEP_HYDRATION_GRID_OF_CREWS`. It enumerates exactly which N03
type-bearing artifacts now declare maximum strictness, what flags each
one carries, and why.

## Refactored Type Surface (7 artifacts)

| Artifact | Kind | Strictness Block | Python Realization |
|----------|------|------------------|--------------------|
| `value_object_quality_score.md` | value_object | frozen + slots + kw_only | `@dataclass(frozen=True, slots=True, kw_only=True)` |
| `aggregate_root_artifact.md` | aggregate_root | cluster value objects frozen + slots + kw_only; root identity write-once + optimistic concurrency | `@dataclass(frozen=True, slots=True, kw_only=True)` for cluster |
| `type_def_cex_types.md` | type_def | frozen + slots + kw_only on Kind / Pillar / Nucleus / Quality / Pipeline / Signal | dataclass + tuple fields (no list) |
| `sch_type_def_n03.md` | type_def | frozen + slots + kw_only with identity trio + owner_nucleus write-once | dataclass + immutable_fields list |
| `sch_enum_def_n03.md` | enum_def | closed_set + immutable; cardinality 8 | `enum.StrEnum` |
| `enum_def_build_actions.md` | enum_def | closed_set + immutable for BUILD_ACTION / SIGNAL_EVENT; open MODEL_TIER (Protocol) | `enum.StrEnum` + `typing.Literal` mirror |
| `event_schema_nucleus_signal.md` | event_schema | frozen + slots + kw_only; events are facts in time | Pydantic v2 `model_config = ConfigDict(frozen=True, extra="forbid")` |

## What "Maximum Strictness" Means in CEXAI

Three orthogonal flags, each enforcing a different invariant:

| Flag | Purpose | What It Forbids |
|------|---------|-----------------|
| `frozen=true` | Immutability | `obj.attr = X` after construction (raises `FrozenInstanceError`) |
| `slots=true` | Closed attribute set | `obj.new_attr = X` (raises `AttributeError`); reduces memory footprint |
| `kw_only=true` | Self-documenting calls | Positional arguments at the type boundary (forces `kind=Kind.X` over `Kind.X`) |

Plus two enum-specific flags:

| Flag | Purpose | Realization |
|------|---------|-------------|
| `closed_set=true` | Finite literal universe | `enum.StrEnum` (cannot extend at runtime) |
| `immutable=true` | Members are singletons | StrEnum members cannot be reassigned |

## Worked Example: QualityScore End-to-End

```python
from dataclasses import dataclass
from typing import Mapping

@dataclass(frozen=True, slots=True, kw_only=True)
class QualityScore:
    value: float
    dimensions: Mapping[str, float]
    scored_by: str

    def __post_init__(self) -> None:
        if not (0.0 <= self.value <= 10.0):
            raise ValueError(f"value={self.value} outside [0.0, 10.0]")
        required = {"D1", "D2", "D3", "D4", "D5"}
        if set(self.dimensions) != required:
            raise ValueError(f"dimensions keys != {required}")
        if not self.scored_by:
            raise ValueError("scored_by must be non-empty")

# Construction (kw_only enforced)
score = QualityScore(
    value=9.0,
    dimensions={"D1": 9.0, "D2": 9.0, "D3": 9.0, "D4": 9.0, "D5": 9.0},
    scored_by="n04_peer",
)

# Mutation attempt -> FrozenInstanceError
try:
    score.value = 9.5  # type: ignore[misc]
except Exception as e:
    print(type(e).__name__)  # FrozenInstanceError

# Rebuild via transformation (returns NEW instance)
def with_dimension(s: QualityScore, dim: str, new_score: float) -> QualityScore:
    new_dims = dict(s.dimensions)
    new_dims[dim] = new_score
    new_value = sum(new_dims.values()) / 5.0
    return QualityScore(value=new_value, dimensions=new_dims, scored_by=s.scored_by)
```

## Edge Cases Documented

| Edge case | Behavior under strictness contract |
|-----------|------------------------------------|
| Caller passes a `list` for a `tuple[str, ...]` field | mypy --strict rejects; runtime accepts but `__hash__` fails -> caught at first set/dict insertion |
| Caller mutates a nested `dict[str, float]` (dimensions) | Recommended fix: pass `MappingProxyType(d)` to make the view read-only |
| Two QualityScore instances differ only by float rounding | Equality is structural; use `normalize()` to clamp before comparing |
| Open enum (MODEL_TIER) needs a new value | Acceptable: open sets use Protocol/registry, not StrEnum |
| Closed enum needs a new value | Bump schema_version (additive); update both StrEnum and Literal mirror |

## Invariants

1. Every type artifact in N03_engineering/P06_schema declares a `strictness:` block in frontmatter.
2. Every mutation attempt at a frozen instance raises `FrozenInstanceError`; this is desired.
3. Closed-set enums are realized as `enum.StrEnum` plus a parallel `typing.Literal` alias.
4. Aggregate root cluster members (value_objects) MUST be frozen so the root can rebuild from any serialized state.
5. Domain events are facts in time -- mutation post-emission creates a new event id (UUID v4); the original remains immutable.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|--------------|-------|
| [[value_object_quality_score]] | downstream | 0.55 |
| [[aggregate_root_artifact]] | downstream | 0.55 |
| [[type_def_cex_types]] | downstream | 0.55 |
| [[sch_type_def_n03]] | downstream | 0.50 |
| [[sch_enum_def_n03]] | downstream | 0.50 |
| [[enum_def_build_actions]] | downstream | 0.45 |
| [[event_schema_nucleus_signal]] | downstream | 0.45 |
