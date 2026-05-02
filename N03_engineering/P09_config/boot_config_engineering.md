---
id: p02_bc_builder_nucleus
kind: boot_config
8f: F2_become
pillar: P02
title: Boot Config -- Builder Nucleus
version: 2.0.0
created: 2026-03-30
updated: 2026-03-30
author: builder_agent
domain: meta-construction
quality: 9.0
tags: [boot-config, builder, N03]
tldr: "N03 boot config: 6 env vars (CEX_ROOT, API key, model, dry_run, quality_min, max_retries), 5 required paths, 4 feature flags (auto_compile, auto_index, strict_density, crew_mode), 6-step startup sequence."
keywords: [cex_root, kinds_meta.json, builder isos, mental_model, api key, dry-run, feature flags, kind registry, pipeline scripts]
density_score: 0.88
related:
  - p06_kind_cex_artifact_type
  - bld_architecture_kind
  - bld_tools_kind
  - bld_instruction_kind
  - bld_collaboration_kind
---

# Boot Config: Builder Nucleus

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| CEX_ROOT | no | auto-detect | Path to CEX repo |
| ANTHROPIC_API_KEY | yes (for LLM) | none | API key |
| CEX_MODEL | no | opus | Default model |
| CEX_DRY_RUN | no | false | Global dry-run |
| CEX_QUALITY_MIN | no | 8.0 | Quality floor |
| CEX_MAX_RETRIES | no | 2 | Max F6-F7 cycles |

## Paths

| Path | Purpose |
|------|---------|
| .cex/kinds_meta.json | Kind registry |
| archetypes/builders/ | Builder ISOs |
| archetypes/TYPE_TO_TEMPLATE.yaml | Kind-template map |
| P01_knowledge/library/kind/ | Kind KCs |
| _tools/ | Pipeline scripts |

## Feature Flags

| Flag | Default | Effect |
|------|---------|--------|
| auto_compile | true | Compile after build |
| auto_index | true | Index after build |
| strict_density | false | 0.85 instead of 0.80 |
| crew_mode | false | Multi-kind crews |

## Startup

1. Detect CEX_ROOT
2. Verify kinds_meta.json
3. Count builders
4. Check API key if not dry-run
5. Load mental_model
6. Ready

## Worked Example

### Bootstrapping a build session from a fresh shell

```bash
# Operator side
export CEX_ROOT="$(git rev-parse --show-toplevel)"
export ANTHROPIC_API_KEY="sk-ant-..."
export CEX_MODEL=opus
export CEX_QUALITY_MIN=8.5
export CEX_MAX_RETRIES=2

# N03 boot script reads these and validates
python _tools/cex_boot_pipeline.py \
    --nucleus n03 \
    --handoff .cex/runtime/handoffs/n03_task.md
```

Equivalent PowerShell startup:

```powershell
$env:CEX_ROOT      = (git rev-parse --show-toplevel)
$env:CEX_MODEL     = "opus"
$env:CEX_QUALITY_MIN = "8.5"
$env:CEX_MAX_RETRIES = "2"
& python _tools/cex_boot_pipeline.py --nucleus n03 `
    --handoff ".cex/runtime/handoffs/n03_task.md"
```

This realizes Pattern: Handoff-File Dispatch (`p08_pn_handoff_file_dispatch`) --
the boot config wires environment, the handoff file carries the task.

## Edge Cases

| Edge case | Behavior |
|-----------|----------|
| `ANTHROPIC_API_KEY` unset AND `CEX_DRY_RUN=true` | Boot succeeds (dry-run skips API auth); F6 produces stub artifacts |
| `ANTHROPIC_API_KEY` unset AND `CEX_DRY_RUN=false` | Boot fails fast with `MissingCredentialError`; never partial-init |
| `CEX_QUALITY_MIN` set to value outside [0.0, 10.0] | Boot rejects with `InvalidConfigError` (floor must be a float in range) |
| `CEX_ROOT` points to a non-CEX directory (no `.cex/kinds_meta.json`) | Boot exits with code 2 (missing dependency); operator must re-run from a real CEX checkout |
| `CEX_MAX_RETRIES` set to 0 | Allowed -- single-shot mode; F7 failure means publication is rejected, no retry |
| `CEX_MODEL=ollama-qwen3` but local Ollama not running | Boot warns; falls back to fallback_chain (claude/gemini next) |

## Invariants

1. Boot startup is **side-effect free** until step 4 (API key check) -- detection and validation never write to disk.
2. `kinds_meta.json` MUST exist and parse; an unreadable kind registry is a fatal boot error.
3. `feature_flags` are read once at boot; runtime mutation does not propagate to F6 or F7 (deterministic builds).
4. Boot MUST emit a `signal_n03_boot_<ts>.json` to `.cex/runtime/signals/` on success (Pattern: Signal-Emit-On-Complete) so the orchestrator knows the nucleus is ready.
5. If `CEX_DRY_RUN=true`, no LLM calls are made -- F6 produces stubs from templates only.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_kind_cex_artifact_type]] | downstream | 0.26 |
| [[bld_architecture_kind]] | downstream | 0.26 |
| [[bld_tools_kind]] | downstream | 0.26 |
| [[bld_instruction_kind]] | downstream | 0.23 |
| [[bld_collaboration_kind]] | downstream | 0.22 |
