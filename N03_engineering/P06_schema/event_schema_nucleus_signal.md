---
quality: null
id: p06_evs_nucleus_signal
kind: event_schema
8f: F8_collaborate
pillar: P06
version: "1.1.0"
created: "2026-04-19"
updated: "2026-05-02"
author: "n03_engineering"
event_type: "cex.nucleus.signalEmitted.v1"
schema_version: "1.0.0"
source: "/nucleus/{nucleus_id}"
datacontenttype: "application/json"
strictness:
  immutable: true
  frozen: true
  slots: true
  kw_only: true
  rationale: "Inventive Pride -- emitted events are facts; once written they MUST never be edited. Frozen+slots+kw_only forbid accidental in-flight mutation across the orchestration bus"
tags: [event_schema, nucleus_signal, P06, cex, a2a, immutable, frozen, slots, kw_only]
tldr: "NucleusSignalEmitted v1: nucleus_id + status + score + artifacts[]. CloudEvents 1.0. Source: /nucleus/{id}. Consumed by N07 consolidation and signal_watch."
keywords: [nucleus_id, status, score, f8 collaborate, cex signal watch, cex mission runner, rfc3339 timestamp, cloud events]
density_score: 1.0
related:
  - p04_es_nucleus_signals
  - n00_signal_manifest
  - sch_type_def_n07
  - n00_nucleus_def_manifest
  - p06_td_cex_types
---

# Event Schema: NucleusSignalEmitted

The canonical completion signal emitted by every CEX nucleus (N01-N07) at the end of F8 COLLABORATE.
Consumed by N07 orchestrator, `cex_signal_watch.py`, and `cex_mission_runner.py` to detect
wave completion and trigger consolidation.

Produced by: `_tools/signal_writer.py::write_signal(nucleus_id, status, score)`
Stored at: `.cex/runtime/signals/signal_{nucleus}_{mission}_{timestamp}.json`

## CloudEvents Attributes

| Attribute | Value | Required | Notes |
|-----------|-------|----------|-------|
| specversion | "1.0" | YES | CloudEvents 1.0 |
| id | UUID v4 | YES | Unique per signal emission |
| type | "cex.nucleus.signalEmitted.v1" | YES | Reverse-DNS + version suffix |
| source | "/nucleus/{nucleus_id}" | YES | Emitting nucleus URI (e.g., /nucleus/n03) |
| subject | "{nucleus_id}" | REC | Short identifier of the emitting nucleus |
| time | RFC3339 timestamp | REC | Moment F8 COLLABORATE completes |
| datacontenttype | "application/json" | YES | Payload encoding |

## Payload Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12",
  "type": "object",
  "required": ["nucleus_id", "status", "score"],
  "properties": {
    "nucleus_id": {
      "type": "string",
      "pattern": "^n0[0-7]$",
      "description": "Canonical nucleus identifier: n00-n07"
    },
    "status": {
      "type": "string",
      "enum": ["complete", "failed", "error"],
      "description": "Outcome of the nucleus run: complete=F8 done, failed=quality gate exhausted, error=unhandled exception"
    },
    "score": {
      "type": "number",
      "minimum": 0.0,
      "maximum": 10.0,
      "description": "Quality score from F7 GOVERN. 0.0 if status=error. Null not allowed -- use 0.0 for unscored failures."
    },
    "mission": {
      "type": "string",
      "description": "Mission name that dispatched this nucleus run (e.g., CONTRIB_STRESS_TEST)"
    },
    "artifacts": {
      "type": "array",
      "items": {"type": "string"},
      "description": "List of artifact file paths produced during this run (relative to repo root)"
    },
    "session_id": {
      "type": "string",
      "description": "N07 session ID that spawned this nucleus. Used for session-aware stop targeting."
    },
    "wave": {
      "type": "integer",
      "minimum": 1,
      "description": "Mission wave number that produced this signal"
    }
  }
}
```

## Example Signal

```json
{
  "specversion": "1.0",
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "type": "cex.nucleus.signalEmitted.v1",
  "source": "/nucleus/n03",
  "subject": "n03",
  "time": "2026-04-19T14:22:00Z",
  "datacontenttype": "application/json",
  "data": {
    "nucleus_id": "n03",
    "status": "complete",
    "score": 9.0,
    "mission": "CONTRIB_STRESS_TEST",
    "artifacts": [
      "N03_engineering/P08_architecture/state_machine_8f_pipeline.md",
      "N03_engineering/P06_schema/aggregate_root_artifact.md"
    ],
    "session_id": "n07_20260419_142000",
    "wave": 1
  }
}
```

## Strictness Contract (Inventive Pride)

A domain event is a **fact in time**. Mutation after emission is forgery. Every
materialization MUST satisfy:

| Flag | Setting | Why |
|------|---------|-----|
| `frozen=true` | Pydantic `model_config = ConfigDict(frozen=True)` | An emitted event is immutable; receivers must trust serialized bytes |
| `slots=true` | Python dataclass `slots=True` | No surprise attributes; the wire format is the model |
| `kw_only=true` | enforced at constructor | `nucleus_id="n03", status="complete", score=9.0` is the only legal call shape |

**Reference Python (Pydantic v2):**

```python
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal, Sequence

class NucleusSignalEmittedV1(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid", str_strip_whitespace=True)

    nucleus_id: Literal["n00", "n01", "n02", "n03", "n04", "n05", "n06", "n07"]
    status: Literal["complete", "failed", "error"]
    score: float = Field(ge=0.0, le=10.0)
    mission: str | None = None
    artifacts: Sequence[str] = ()
    session_id: str | None = None
    wave: int | None = Field(default=None, ge=1)
```

**Refactor invariant:** N07's signal_watch reads `signal_*.json` and treats
the file as canonical. Re-emitting with different fields creates a new
event id (UUID v4); the original event remains immutable.

## Versioning

| Strategy | Rule | Notes |
|----------|------|-------|
| Add optional field | ALLOWED | Bump schema_version minor (e.g., 1.0.0 -> 1.1.0) |
| Add required field | PROHIBITED | Create v2: `cex.nucleus.signalEmitted.v2` |
| Remove/rename field | PROHIBITED | Create v2 and deprecate v1 for 2 releases |

## Consumers

| Consumer | Context | Action |
|----------|---------|--------|
| N07 orchestrator | Interactive mission monitoring | Detect wave completion, trigger next wave or consolidation |
| cex_signal_watch.py | Blocking poll (headless runs) | Unblocks when all expected nuclei have signaled |
| cex_mission_runner.py | Autonomous overnight execution | Routes to quality gate or compensation wave |
| GridDispatch process manager | State machine | Drives state transition WAVE_DISPATCHED -> WAVE_COMPLETE |

## References

- Writer: `_tools/signal_writer.py::write_signal()`
- Reader: `_tools/cex_signal_watch.py`
- Storage path pattern: `.cex/runtime/signals/signal_{nucleus}_{mission}_{ts}.json`
- Aggregate consuming this event: `N03_engineering/P06_schema/aggregate_root_artifact.md`
- Process manager: `N03_engineering/P12_orchestration/process_manager_grid_dispatch.md`

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p04_es_nucleus_signals]] | upstream | 0.43 |
| [[n00_signal_manifest]] | downstream | 0.41 |
| [[sch_type_def_n07]] | related | 0.39 |
| [[n00_nucleus_def_manifest]] | upstream | 0.35 |
| [[p06_td_cex_types]] | related | 0.34 |
