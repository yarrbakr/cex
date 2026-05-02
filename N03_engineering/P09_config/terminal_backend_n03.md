---
id: terminal_backend_n03
kind: terminal_backend
8f: F5_call
nucleus: n03
pillar: P09
mirrors: N00_genesis/P09_config/tpl_terminal_backend.md
overrides:
 tone: precise, principled, no-magic
 sin_lens: SOBERBA INVENTIVA
 quality_threshold: 9.3
 density_target: 0.90
 preferred_backends: [local, docker, devcontainer]
backend_type: local
serverless: false
hibernation_capable: false
auth:
 method: none
limits:
 cpu_cores: 4
 memory_gb: 8
 timeout_seconds: 3600
cost_model:
 billing: free
version: 1.0.0
quality: 8.5
tags: [mirror, n03, engineering, kind_import, terminal_backend]
tldr: "N03 dev backends: local (default), docker, devcontainer. 4-core/8GB baseline for build tasks."
created: "2026-04-18"
keywords: [docker, container, sandbox_config, cpu_cores, memory_gb, devcontainer, daytona, serverless]
density_score: 1.0
updated: "2026-04-22"
related:
 - terminal-backend-builder
 - n00_terminal_backend_manifest
 - tb_{{backend}}
 - bld_instruction_terminal_backend
 - kc_terminal_backend
---

## Axioms

1. **Local first** -- dev environments start local; escalate to docker only when parity is needed.
2. **Explicit resource limits** -- never leave cpu_cores or memory_gb null in a build backend.
3. **Pair with sandbox_config** -- code execution backends must reference a sandbox_config for isolation.

## Supported Backends (N03 Engineering)

| Backend | When to Use | Isolation | N03 Use Case |
|---------|------------|-----------|-------------|
| local | Default dev, fast iteration | host | All standard builds |
| docker | Dependency isolation needed | container | Multi-lang projects, CI parity |
| devcontainer | Team consistency required | container | Shared dev environment spec |
| daytona | Cloud build, no local setup | VM | Remote pair builds |
| modal | GPU inference tasks | container | Model-heavy builds only |

## N03 Default Config

```yaml
backend_type: local
limits:
 cpu_cores: 4
 memory_gb: 8
 timeout_seconds: 3600
sandbox_config_ref: sandbox_config_n03
```

## Anti-Patterns

| Anti-Pattern | Risk | Fix |
|-------------|------|-----|
| Null resource limits | OOM kills silent | Declare cpu_cores + memory_gb always |
| Serverless for interactive builds | Cold start latency breaks feedback loop | serverless: false for dev backends |
| No sandbox_config pairing | Code execution without isolation | Always reference sandbox_config_n03 |
| Daytona for routine local builds | Cost overhead + latency | Use local unless remote parity required |

## Integration

- Pairs with: `sandbox_config_n03` (P09) for isolation policy
- Referenced by: `session_state_n03` (P10) active_backend field
- Boot: `cex_hooks_native.py session-start` reads active backend from `.cex/config/`

## Worked Example

### Switching from local to docker for a multi-language build

```yaml
# N03_engineering/P10_memory/session_state_n03.md (snippet)
active_backend:
  type: docker
  image: python:3.12-slim
  cpu_cores: 4
  memory_gb: 8
  timeout_seconds: 3600
  sandbox_config_ref: sandbox_config_n03
```

Boot script reads `session_state.active_backend.type`, then resolves to one
of the rows in the supported-backends table. Falls through to `local` if the
key is missing or the named backend is not installed:

```python
def resolve_backend(state: dict) -> dict:
    requested = state.get("active_backend", {}).get("type", "local")
    if requested == "docker" and not shutil.which("docker"):
        return {"type": "local", "fallback_reason": "docker not on PATH"}
    return state["active_backend"]
```

## Edge Cases

| Edge case | Behavior |
|-----------|----------|
| `cpu_cores` or `memory_gb` set to `null` | Boot rejects (Axiom 2: Explicit resource limits); never silently default |
| Docker requested but Docker daemon down | Fall back to `local` with `fallback_reason` recorded; emit a WARN signal |
| Multiple backends configured for one nucleus | Only the first listed in `preferred_backends` activates; others are reserve options |
| Backend allows network egress but `sandbox_config_n03.network=deny` | Sandbox config wins; backend network is forced off (defense in depth) |
| `timeout_seconds` exceeded mid-build | Backend kills the process tree; F8 is skipped; nucleus signals `status="failed"` |
| Devcontainer chosen but `.devcontainer/devcontainer.json` missing | Boot rejects -- devcontainer requires a spec file checked into the repo |

## Invariants

1. Every backend MUST declare `cpu_cores`, `memory_gb`, and `timeout_seconds` -- no `null` values are legal.
2. `serverless: true` is FORBIDDEN for interactive build backends (latency budget violation).
3. Code-execution backends MUST reference a `sandbox_config_*` (defense in depth: backend resource limits + sandbox isolation).
4. Backend changes are recorded in `session_state_n03.history[]`; rollback is always possible.
5. Local backend is the canonical fallback when any other backend resolves to unavailable.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[terminal-backend-builder]] | related | 0.36 |
| [[n00_terminal_backend_manifest]] | related | 0.36 |
| [[bld_instruction_terminal_backend]] | upstream | 0.29 |
| [[kc_terminal_backend]] | upstream | 0.29 |
