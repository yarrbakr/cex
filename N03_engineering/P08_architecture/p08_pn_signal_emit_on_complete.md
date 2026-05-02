---
id: p08_pn_signal_emit_on_complete
kind: pattern
8f: F4_reason
pillar: P08
nucleus: n03
title: "Pattern: Signal-Emit-On-Complete -- Async Completion via JSON Files"
version: 1.0.0
created: "2026-05-02"
updated: "2026-05-02"
author: n03_engineering
domain: orchestration
quality: null
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
crew_role: pattern_extractor
sin_lens: inventive_pride
usage_count: 12
tags: [pattern, signal, completion, ipc, async, json-event, n07-monitoring, deep_hydration, inventive_pride]
tldr: "Every nucleus emits a CloudEvents-shaped JSON signal at .cex/runtime/signals/signal_<nucleus>_<mission>_<ts>.json on F8 COLLABORATE. The orchestrator polls or watches the directory; sees a signal, knows the work is done. Decouples producers from consumers, survives restarts, doubles as audit log."
keywords: [signal emit complete, cloudevents, write_signal, json signal, async completion, n07 monitor, signal_watch, audit log]
density_score: 0.92
related:
  - event_schema_nucleus_signal
  - event_stream_nucleus_signals
  - p08_pn_handoff_file_dispatch
  - state_machine_8f_pipeline
  - process_manager_grid_dispatch
---

# Pattern: Signal-Emit-On-Complete

## Problem

When N nuclei run in parallel under N07, the orchestrator must know when each
finishes -- without tight coupling, without polling each child's PID, without
keeping stdout pipes open. The naive options all fail at scale:

1. **Wait for child PID exit**: process trees on Windows are unreliable
   (wrappers vs workers, `node.exe` orphaning); cannot distinguish "completed
   successfully" from "crashed".
2. **Pipe stdout/stderr to parent**: parent must keep N pipes open for the
   entire grid run; output interleaving is a parsing nightmare; cannot persist.
3. **Database / message queue**: heavyweight; adds a dependency; fails open
   when the broker is down.

All three couple completion semantics to process semantics, which are noisy.

## Solution

Each nucleus, at the end of F8 COLLABORATE, writes a structured JSON file to
a well-known directory. The orchestrator (or `cex_signal_watch.py`) observes
the directory. A new file = "this nucleus completed". The file content is
the proof: status, score, artifacts produced, mission, wave, session_id.

```
.cex/runtime/signals/signal_<nucleus>_<mission>_<timestamp>.json
```

Three properties make this work:

| Property | Implementation | Why it matters |
|----------|----------------|----------------|
| Atomic write | temp-file + rename | Watchers cannot observe a partial signal |
| CloudEvents 1.0 shape | `specversion`, `type`, `source`, `data` | Future-proof for non-CEXAI consumers |
| Filename encodes routing | `<nucleus>_<mission>_<ts>` | Glob-based filtering: "all N03 signals from MISSION_X" |

## Code Template

### Producer (nucleus, end of F8)

```python
# _tools/signal_writer.py (canonical implementation)
import json
import os
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Sequence

SIGNAL_DIR = Path(".cex/runtime/signals")
VALID_NUCLEI = {"n00", "n01", "n02", "n03", "n04", "n05", "n06", "n07"}

def write_signal(
    nucleus: str,
    status: str,
    score: float,
    *,
    mission: str | None = None,
    artifacts: Sequence[str] = (),
    session_id: str | None = None,
    wave: int | None = None,
) -> Path:
    if nucleus not in VALID_NUCLEI:
        raise ValueError(f"unknown nucleus: {nucleus}")
    if status not in {"complete", "failed", "error"}:
        raise ValueError(f"unknown status: {status}")
    if not 0.0 <= score <= 10.0:
        raise ValueError(f"score {score} outside [0.0, 10.0]")

    SIGNAL_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    name = f"signal_{nucleus}_{mission or 'adhoc'}_{ts}.json"
    target = SIGNAL_DIR / name

    payload = {
        "specversion": "1.0",
        "id": str(uuid.uuid4()),
        "type": "cex.nucleus.signalEmitted.v1",
        "source": f"/nucleus/{nucleus}",
        "subject": nucleus,
        "time": datetime.now(timezone.utc).isoformat(),
        "datacontenttype": "application/json",
        "data": {
            "nucleus_id": nucleus,
            "status": status,
            "score": score,
            "mission": mission,
            "artifacts": list(artifacts),
            "session_id": session_id,
            "wave": wave,
        },
    }

    fd, tmp = tempfile.mkstemp(dir=SIGNAL_DIR, prefix=".signal_", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
        os.replace(tmp, target)
    except Exception:
        os.unlink(tmp)
        raise
    return target
```

### Consumer (orchestrator, polling)

```python
import json
import time
from pathlib import Path

SIGNAL_DIR = Path(".cex/runtime/signals")

def wait_for_wave(mission: str, expected_nuclei: set[str], timeout_s: int = 1800) -> dict[str, dict]:
    """Block until every expected nucleus has emitted a signal, or timeout."""
    seen: dict[str, dict] = {}
    deadline = time.monotonic() + timeout_s
    while seen.keys() != expected_nuclei and time.monotonic() < deadline:
        for path in SIGNAL_DIR.glob(f"signal_*_{mission}_*.json"):
            payload = json.loads(path.read_text(encoding="utf-8"))
            nuc = payload["data"]["nucleus_id"]
            if nuc in expected_nuclei and nuc not in seen:
                seen[nuc] = payload
        if seen.keys() != expected_nuclei:
            time.sleep(2)
    return seen
```

### Calling at end of F8 (one-liner)

```python
# Inside any nucleus, last action of F8 COLLABORATE
from _tools.signal_writer import write_signal
write_signal("n03", "complete", 9.0,
             mission="MISSION_X", artifacts=["N03_engineering/P06_schema/foo.md"])
```

## Usage Count: >= 12 occurrences in N03

| File | Reference |
|------|-----------|
| `N03_engineering/rules/n03-builder.md` | line 48 -- canonical end-of-F8 invocation |
| `N03_engineering/agent_card_n03.md` | line 135 -- signal_writer.py listed as nucleus tool |
| `N03_engineering/P06_schema/event_schema_nucleus_signal.md` | full event schema definition |
| `N03_engineering/P09_config/event_stream_nucleus_signals.md` | line 60 -- producer service contract |
| `N03_engineering/P09_config/event_stream_nucleus_signals.md` | line 153 -- error semantics (hard fail, no silent drop) |
| `N03_engineering/P09_config/con_permission_n03.md` | line 50 -- N03 builder allowed to call signal_writer.py |
| `N03_engineering/P09_config/con_path_config_n03.md` | line 50 -- `signal_root` declared write-allowed |
| `N03_engineering/P01_knowledge/kc_cex_tooling_master.md` | line 103 -- referenced from cex_flywheel_worker.py |
| `N03_engineering/P12_orchestration/p12_wf_artifact_review_cycle.md` | F8 step references signal emission |
| `N03_engineering/P12_orchestration/process_manager_grid_dispatch.md` | drives state from `WAVE_DISPATCHED` -> `WAVE_COMPLETE` on signal |
| `N03_engineering/P05_output/self_review_2026-04-02.md` | line 92 -- failure mode: "signal_writer.py called incorrectly" |
| `N03_engineering/P07_evals/audit_self_review_n03.md` | audit checks signal emission compliance |

> **Inventive Pride decision:** signal-emit-on-complete is the load-bearing
> contract between every CEXAI nucleus and N07. Twelve internal references is
> well past the abstraction floor of 3. Naming the pattern lifts a tribal
> assumption to a documented invariant.

## Edge Cases

| Edge case | Behavior |
|-----------|----------|
| Nucleus crashes before emitting signal | Orchestrator times out at `timeout_s`; signal absence == failure semantics |
| Duplicate signals (same nucleus, same mission) | Allowed; latest timestamp wins by glob ordering. Idempotent consumers preferred. |
| Signal emitted but N07 not watching | File persists; `cex_signal_watch.py` can be started later and pick it up |
| Score=null (forgot to compute) | Signal_writer rejects (must be float in [0, 10]); use 0.0 for unscored failures |
| Mission name contains slashes | Sanitize at write time; replace `/` with `_` |
| Disk full at signal write | Atomic-write fails; nucleus logs and exits; orchestrator times out |
| Two waves of same mission run sequentially | Filename includes timestamp + wave id; consumers MUST filter by `wave` field |

## Invariants

1. Signals are **append-only**: never modified after write, never deleted by the producer.
2. Filename pattern: `signal_<nucleus>_<mission>_<RFC3339-ts>.json`; the timestamp is producer-clock UTC.
3. Schema follows CloudEvents 1.0; the inner `data` object follows `event_schema_nucleus_signal.md`.
4. Producers MUST call `write_signal` at the END of F8 COLLABORATE, after all artifacts are saved + committed.
5. Consumers MUST treat absence of a signal as failure (after timeout), not as success.
6. `score` MUST be a float in [0.0, 10.0]; `0.0` is the convention for unscored failures (NOT `null`).

## Anti-Patterns

- Emitting before F8 completes (premature signal -> consumer races artifact saves)
- Writing signal directly with `open(p, "w").write(...)` (non-atomic; consumers can read partial JSON)
- Self-scoring at emit time (the score field carries the F7 GOVERN result; nucleus does NOT self-score)
- Storing PII or secrets in `data.artifacts` (signals are audit-public)
- Skipping the signal "because the dispatcher already saw the commit" (commits are not the canonical completion event)

## Related Artifacts

| Artifact | Relationship | Score |
|----------|--------------|-------|
| [[event_schema_nucleus_signal]] | upstream | 0.55 |
| [[event_stream_nucleus_signals]] | upstream | 0.50 |
| [[p08_pn_handoff_file_dispatch]] | sibling | 0.45 |
| [[state_machine_8f_pipeline]] | downstream | 0.40 |
| [[process_manager_grid_dispatch]] | downstream | 0.40 |
