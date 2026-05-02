---
id: api_cex_n07_self_audit
title: "API Reference -- cex_n07_self_audit"
kind: api_reference
8f: F4_reason
pillar: P04
nucleus: N07
version: 1.0.0
created: 2026-05-02
updated: 2026-05-02
quality: null
tags: [api_reference, n07, self_audit, oss, wiring]
tldr: "13-check N07 wiring auditor. Cross-platform. <5s. Use after clone/pull and before any new mission."
keywords: [self-audit, n07, oss, wiring check, agent_card, hooks, nucleus_models, runtime dirs]
density_score: 0.92
related:
  - agent_card_n07
  - p01_kc_orchestration
  - p02_agent_admin_orchestrator
---

# cex_n07_self_audit

Cross-platform self-audit for N07 wiring. Runs in under 5 seconds.
Validates 13 check points so any user (after `git clone`) can confirm their
N07 orchestrator is correctly wired before dispatching a mission.

## CLI flags

| Flag | Purpose | Default |
|------|---------|---------|
| (none) | Human-readable text report | yes |
| `--json` | Machine-readable JSON output (parseable) | -- |
| `--fix` | Auto-create missing `.cex/runtime/{handoffs,signals,decisions,pids}` dirs | -- |

## Exit codes

| Code | Meaning |
|------|---------|
| 0 | All checks pass (0 FAIL) -- N07 is wired correctly |
| 1 | At least one check FAIL -- review the report and fix |
| 2 | Dependency error -- audit could not run (e.g. missing pyyaml) |

## What gets audited

| # | Check | Path / behavior |
|---|-------|-----------------|
| 1 | `agent_card_n07` | `N07_admin/P08_architecture/agent_card_n07.md` exists |
| 2 | `nucleus_def_n07` | `N07_admin/P08_architecture/nucleus_def_n07.md` exists |
| 3 | `nucleus_settings` | `.claude/nucleus-settings/n07.json` exists |
| 4 | `orchestrator_rule` | `.claude/rules/n07-orchestrator.md` exists |
| 5 | `boot_script` | `boot/cex.ps1` (Windows) or `boot/cex.sh` (Mac/Linux) |
| 6 | `model_resolver` | `resolve_model("n07")` returns a non-empty opus-tier model |
| 7 | `runtime_handoffs` | `.cex/runtime/handoffs/` (creatable via `--fix`) |
| 8 | `runtime_signals` | `.cex/runtime/signals/` (creatable via `--fix`) |
| 9 | `runtime_decisions` | `.cex/runtime/decisions/` (creatable via `--fix`) |
| 10 | `runtime_pids` | `.cex/runtime/pids/` (creatable via `--fix`) |
| 11 | `yaml_n07_entry` | `.cex/config/nucleus_models.yaml` has top-level `n07:` key |
| 12 | `hooks_wired` | `.claude/settings.json` has `PreToolUse` + `PostToolUse` hook keys |
| 13 | `hooks_native_tool` | `_tools/cex_hooks_native.py` exists |

## Example outputs

### Clean (0 FAIL, exit 0)

```
CEX N07 Self-Audit
============================================================
repo: /home/user/cex

  [OK  ] agent_card_n07       N07_admin/P08_architecture/agent_card_n07.md exists
  [OK  ] nucleus_def_n07      N07_admin/P08_architecture/nucleus_def_n07.md exists
  [OK  ] nucleus_settings     .claude/nucleus-settings/n07.json exists
  [OK  ] orchestrator_rule    .claude/rules/n07-orchestrator.md exists
  [OK  ] boot_script          boot/cex.sh present (platform=linux)
  [OK  ] model_resolver       resolve_model('n07') -> claude-opus-4-7
  [OK  ] runtime_handoffs     .cex/runtime/handoffs/ exists
  [OK  ] runtime_signals      .cex/runtime/signals/ exists
  [OK  ] runtime_decisions    .cex/runtime/decisions/ exists
  [OK  ] runtime_pids         .cex/runtime/pids/ exists
  [OK  ] yaml_n07_entry       .cex/config/nucleus_models.yaml has n07 entry
  [OK  ] hooks_wired          PreToolUse + PostToolUse keys present
  [OK  ] hooks_native_tool    _tools/cex_hooks_native.py exists

Summary: 13 OK / 0 WARN / 0 FAIL
```

### Partial-warn (fresh clone, dirs missing)

```
  [OK  ] agent_card_n07       ...exists
  ...
  [WARN] runtime_handoffs     missing dir: .cex/runtime/handoffs/ (re-run with --fix)
  [WARN] runtime_signals      missing dir: .cex/runtime/signals/ (re-run with --fix)
  [WARN] runtime_decisions    missing dir: .cex/runtime/decisions/ (re-run with --fix)
  [WARN] runtime_pids         missing dir: .cex/runtime/pids/ (re-run with --fix)
  ...

Summary: 9 OK / 4 WARN / 0 FAIL
```

Re-run with `--fix` to auto-create. Exit code stays 0 (warnings are not failures).

### Broken (canonical agent_card missing, exit 1)

```
  [FAIL] agent_card_n07       missing: N07_admin/P08_architecture/agent_card_n07.md
  [OK  ] nucleus_def_n07      ...exists
  ...
  [FAIL] hooks_wired          missing hook keys: PostToolUse

Summary: 11 OK / 0 WARN / 2 FAIL
```

Exit code 1. Fix paths, then re-run.

## When to run

| Trigger | Why |
|---------|-----|
| After `git clone` | Confirm fresh checkout has all required files |
| After `git pull` | Confirm new commits did not break wiring |
| Before any new `/mission` | Catch drift before spending tokens on dispatch |
| After editing `.cex/config/nucleus_models.yaml` | Verify N07 entry still resolves |
| After adding/removing hooks in `.claude/settings.json` | Confirm hook keys still present |
| In CI | Use `--json` output to gate merges |

## Programmatic use

```python
import json
import subprocess

result = subprocess.run(
    ["python", "_tools/cex_n07_self_audit.py", "--json"],
    capture_output=True, text=True,
)
audit = json.loads(result.stdout)
if audit["summary"]["fail"] > 0:
    print("N07 wiring broken")
    for chk in audit["checks"]:
        if chk["status"] == "FAIL":
            print(f"  - {chk['name']}: {chk['message']}")
```

## Related Artifacts

| Artifact | Relationship | Score |
|----------|--------------|-------|
| [[agent_card_n07]] | upstream | 0.62 |
| [[p01_kc_orchestration]] | related | 0.45 |
| [[p02_agent_admin_orchestrator]] | related | 0.40 |
