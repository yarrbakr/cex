---
id: p08_pn_handoff_file_dispatch
kind: pattern
8f: F4_reason
pillar: P08
nucleus: n03
title: "Pattern: Handoff-File Dispatch -- IPC via Filesystem"
version: 1.0.0
created: "2026-05-02"
updated: "2026-05-02"
author: n03_engineering
domain: orchestration
quality: null
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
crew_role: pattern_extractor
sin_lens: inventive_pride
usage_count: 8
tags: [pattern, handoff, dispatch, ipc, filesystem, atomic-write, n07-orchestration, deep_hydration, inventive_pride]
tldr: "When a parent (N07) spawns N child processes (nuclei), pass the task as a versioned file at .cex/runtime/handoffs/n0X_task.md and let the child read it via filename, not CLI args. Avoids nested-quote hell, supports >8KB tasks, and makes every dispatch auditable on disk."
keywords: [handoff file dispatch, ipc, filesystem, atomic write, temp file rename, cli arg avoidance, mission audit, n07 orchestrator, nucleus boot]
density_score: 0.91
related:
  - handoff_engineering
  - p08_pat_crew_dispatch
  - context_map_cex_bounded_contexts
  - con_path_config_n03
  - con_env_config_n03
---

# Pattern: Handoff-File Dispatch

## Problem

A parent process needs to dispatch a task to one or more child processes
(possibly running on different runtimes: Claude CLI, Codex, Gemini, Ollama).
Three obvious approaches all fail in production:

1. **CLI argument**: `claude --task "<full markdown body>"` -- breaks at `~8KB`,
   nested quotes (`"`, `'`, `` ` ``) shell-escape into garbage on Windows CMD.
2. **stdin pipe**: `echo "$task" | claude` -- not all CLIs accept stdin tasks;
   the parent must keep the pipe open for the entire child run; deadlock-prone.
3. **Environment variable**: `CEX_TASK="..."` -- 32KB Windows limit; visible
   in process listings; cannot survive a process restart.

All three lose the audit trail: the task dies with the process.

## Solution

Write the task to a **canonical filesystem path** before spawning. The child
reads the file by name. The parent retains the file as the system of record.

```
.cex/runtime/handoffs/n0X_task.md     # canonical path, one per nucleus
.cex/runtime/handoffs/<MISSION>_n0X.md # mission-scoped variant (optional)
```

Three properties make this work:

| Property | Implementation | Why it matters |
|----------|----------------|----------------|
| Atomic write | temp-file + rename (`os.replace`) | No partial reads; readers see either old or new, never half |
| Stable name | `n03_task.md` for N03, etc. | Boot scripts hardcode the read path; no parameter passing |
| Auditable | files survive parent crash | A failed dispatch can be replayed by re-spawning |

## Code Template

### Parent (N07 dispatch)

```python
import os
import tempfile
from pathlib import Path

HANDOFF_DIR = Path(".cex/runtime/handoffs")

def write_handoff(nucleus: str, task_body: str) -> Path:
    """Atomic write of a task handoff. Returns the canonical path the child reads."""
    HANDOFF_DIR.mkdir(parents=True, exist_ok=True)
    target = HANDOFF_DIR / f"{nucleus}_task.md"

    # Write to temp file in same directory (rename must be on same filesystem)
    fd, tmp_path = tempfile.mkstemp(dir=HANDOFF_DIR, prefix=f".{nucleus}_", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(task_body)
        # Atomic on POSIX + Windows (Python 3.3+)
        os.replace(tmp_path, target)
    except Exception:
        os.unlink(tmp_path)
        raise

    return target
```

### Child (nucleus boot)

```python
from pathlib import Path

HANDOFF = Path(".cex/runtime/handoffs/n03_task.md")

def boot_nucleus() -> None:
    if not HANDOFF.exists():
        # No work pending; sit idle or exit cleanly
        return
    task_body = HANDOFF.read_text(encoding="utf-8")
    # Parse YAML frontmatter + markdown body
    # ... execute task ...
```

### Boot script (PowerShell, no CLI args)

```powershell
# boot/n03.ps1 -- reads handoff, never accepts task as -Task argument
$HandoffFile = ".cex/runtime/handoffs/n03_task.md"
if (Test-Path $HandoffFile) {
    $TaskBody = Get-Content $HandoffFile -Raw
    # Pass to claude via -p (system prompt) or stdin, NOT as a CLI flag
    & claude --model opus -p "Execute task from $HandoffFile`n`n$TaskBody"
}
```

## Usage Count: >= 8 occurrences in N03

| File | Reference |
|------|-----------|
| `N03_engineering/P02_model/agent_package_n03.md` | line 55 -- `task_file: n03_task.md` declared |
| `N03_engineering/P02_model/agent_n03.md` | line 101 -- "Task loaded from n03_task.md -- never via CLI arg" |
| `N03_engineering/P04_tools/cli_tool_n03.md` | line 139 -- "N07 writes handoff to .cex/runtime/handoffs/n03_task.md" |
| `N03_engineering/P12_orchestration/handoff_engineering.md` | line 69 -- atomic-write contract for handoffs |
| `N03_engineering/P09_config/con_env_config_n03.md` | line 51 -- `CEX_HANDOFF_FILE` env var |
| `N03_engineering/P09_config/con_path_config_n03.md` | line 49 -- `handoff_root: .cex/runtime/handoffs/` |
| `N03_engineering/P08_architecture/ctx_whitepaper_claude_cli_infra.md` | line 100 -- canonical path documented |
| `N03_engineering/P08_architecture/ctx_whitepaper_technical_deepdive.md` | line 325 -- mermaid + code reference |

> **Inventive Pride decision:** I refused to abstract this earlier because two
> occurrences are coincidence; three are insufficient. Eight is unambiguous.
> The pattern was always there; the artifact is the act of *naming* it.

## Edge Cases

| Edge case | Behavior |
|-----------|----------|
| Parent crashes after writing handoff but before spawning child | Handoff persists; manual re-spawn replays it. Child idempotency is the caller's responsibility. |
| Child reads handoff while parent is writing v2 | Atomic rename prevents partial reads; child sees v1 or v2, never half. |
| Two parents write the same handoff concurrently | Last writer wins. Use mission-scoped paths (`<MISSION>_n0X.md`) when concurrency is required. |
| Handoff > 8 MB | Filesystem allows it, but most CLIs choke. Split via mission-scoped sub-tasks. |
| Stale handoff from previous mission | Boot scripts MUST archive `n0X_task.md -> .cex/runtime/archive/n0X_task_<ts>.md` after consuming it. |

## Invariants

1. The handoff file is **append-once + read-once**: parent writes, child reads, archive moves it. No overwrites in place.
2. Canonical path is `.cex/runtime/handoffs/n0X_task.md` (singular `_task.md`); mission scoping uses prefix not suffix.
3. The child **never** accepts the task as a CLI argument; the file is the contract.
4. Atomic write via `os.replace` or `Path.rename` is the only allowed write mode.
5. After consumption, the child archives the file (timestamp suffix) and the parent observes the archive.

## Anti-Patterns

- Passing task as `-Task "..."` CLI flag (breaks on Windows CMD nested quotes)
- Writing to handoff path with plain `open(p, "w")` (non-atomic; readers can see partial writes)
- Forgetting to archive: stale `n07_task.md` triggers re-runs across sessions
- Mission name in suffix instead of prefix: defeats glob-based monitoring

## Related Artifacts

| Artifact | Relationship | Score |
|----------|--------------|-------|
| [[handoff_engineering]] | upstream | 0.45 |
| [[p08_pat_crew_dispatch]] | sibling | 0.42 |
| [[context_map_cex_bounded_contexts]] | upstream | 0.38 |
| [[con_path_config_n03]] | downstream | 0.36 |
| [[con_env_config_n03]] | downstream | 0.34 |
