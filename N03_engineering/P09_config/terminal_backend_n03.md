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

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[terminal-backend-builder]] | related | 0.36 |
| [[n00_terminal_backend_manifest]] | related | 0.36 |
| [[tb_{{backend}}]] | sibling | 0.35 |
| [[bld_instruction_terminal_backend]] | upstream | 0.29 |
| [[kc_terminal_backend]] | upstream | 0.29 |
