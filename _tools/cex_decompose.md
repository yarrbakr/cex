---
id: cex_decompose
kind: api_reference
pillar: P04
nucleus: n07
title: cex_decompose -- 3-stage 8F decompose dispatch orchestrator
version: 1.0.0
quality: null
created: "2026-05-02"
updated: "2026-05-02"
author: n03_engineering
runtime: python
output_format: text
domain: dispatch_routing
8f: F1_constrain
tags: [tool, dispatch, decompose, 8f, mode_b, multi-stage]
related:
  - spec_8f_decompose
  - spec_podcast_oss_v2_decompose_dispatch
  - tpl_prompt_package
  - p07_sr_structural_score_v2
---

## Command: cex_decompose

Usage: `python _tools/cex_decompose.py --nucleus <n0X> --task "<intent>" [flags]`

Drives `bash _spawn/dispatch.sh decompose <nucleus> <task>`. Runs the 3-stage
8F pipeline so reasoning happens on Opus while generation happens on a cheap
model (Haiku/Gemini Flash/Ollama) and validation is purely deterministic.

### Stages

| Stage | Function set        | Who runs it                        | Output                              |
|-------|---------------------|------------------------------------|-------------------------------------|
| 1     | F1+F2+F3+F4         | Opus (claude-opus-4-7)             | `.cex/runtime/packages/pp_*.md`     |
| 2     | F6 PRODUCE          | Haiku / Gemini-flash-lite / Ollama | raw artifact under target nucleus   |
| 3     | F7 GOVERN + F8 ship | tools (doctor + compile + signal)  | committed artifact + signal file    |

### Flags

| Flag                    | Default                       | Purpose                                   |
|-------------------------|-------------------------------|-------------------------------------------|
| `--nucleus n0X`         | required                      | Target nucleus (n01..n07)                 |
| `--task "..."`          | required                      | Natural-language intent for Stage 1       |
| `--stage-1-model M`     | YAML `tiers.decompose.stage_1`| Override Stage 1 model                    |
| `--stage-2-model M`     | YAML `tiers.decompose.stage_2`| Override Stage 2 model                    |
| `--dry-run`             | off                           | Print intended subprocess calls; no spawn |
| `--skip-stage-3`        | off                           | Stop after Stage 2 (debug only)           |

### Environment variables

| Var                          | Effect                                                         |
|------------------------------|----------------------------------------------------------------|
| `CEX_DECOMPOSE_STAGE`        | Set to `1` or `2` while a stage runs (read by boot_pipeline)   |
| `CEX_DECOMPOSE_STAGE1_MODEL` | Override Stage 1 model when CLI flag absent                    |
| `CEX_DECOMPOSE_STAGE2_MODEL` | Override Stage 2 model when CLI flag absent                    |
| `CEX_NUCLEUS`                | Inherited / propagated for downstream tools                    |
| `CEX_SESSION_ID`             | Inherited from `dispatch.sh`                                   |

### Exit codes

| Code | Meaning                                                |
|------|--------------------------------------------------------|
| 0    | All stages succeeded                                   |
| 1    | Input error (bad nucleus, empty task, missing config)  |
| 2    | Stage 1 (reasoning) failed                             |
| 3    | Stage 2 (generation) failed including all fallbacks    |
| 4    | Stage 3 (doctor / compile / signal) reported FAIL      |

### Examples

```bash
# Full decomposed build (cost ~20-30% of a solo Opus dispatch)
python _tools/cex_decompose.py --nucleus n04 --task "create kc_react_patterns"

# Validate the call sequence without spawning
bash _spawn/dispatch.sh decompose n03 "test" --dry-run

# Force Gemini flash-lite as Stage 2
python _tools/cex_decompose.py --nucleus n03 --task "create p06_if_demo" \
    --stage-2-model gemini-2.5-flash-lite
```

### Cost comparison vs solo

| Mode      | Stage 1 cost          | Stage 2 cost              | Stage 3 cost | Typical total       |
|-----------|-----------------------|---------------------------|--------------|---------------------|
| solo Opus | F1-F8 monolithic ~25k | (same)                    | (same)       | 1.0x baseline       |
| decompose | F1-F4 only ~8k Opus   | F6 only ~3k Haiku         | tools 0      | ~0.25-0.30x         |

See [[spec_8f_decompose]] for STRESS_TEST evidence and [[tpl_prompt_package]]
for the Stage 1 -> Stage 2 contract.

## Related Artifacts

| Artifact                                      | Relationship | Score |
|-----------------------------------------------|--------------|-------|
| [[spec_8f_decompose]]                         | upstream     | 0.90  |
| [[spec_podcast_oss_v2_decompose_dispatch]]    | upstream     | 0.85  |
| [[tpl_prompt_package]]                        | input        | 0.80  |
| [[p07_sr_structural_score_v2]]                | downstream   | 0.65  |
