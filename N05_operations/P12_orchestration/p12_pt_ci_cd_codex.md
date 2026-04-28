---
id: p12_pt_ci_cd_codex
kind: pipeline_template
title: CI/CD Artifact Validation Pipeline
version: 1.0.0
quality: null
tags: [pipeline, ci-cd, validation, quality-gate, automation]
related:
  - p12_wf_builder_8f_pipeline
  - p10_lr_chain_builder
  - p01_kc_git_hooks_ci
  - p04_hook_pre_commit_qa
  - p12_wf_orchestration_pipeline
  - bld_instruction_chain
  - p10_lr_instruction_builder
  - p05_cg_cexai_showcase
  - tpl_instruction
  - p11_qg_chain
---

## Overview

Multi-step CI gate that validates every CEX artifact mutation before merge.
Runs on pre-commit hook locally and on every push in CI. Blocks the merge
if ASCII, schema, score, or compilation gates fail; emits a markdown report
on warn-only paths.

## Environment

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| CEX_ROOT | yes | . | Repository root holding _tools/ and pillar dirs |
| SCORE_THRESHOLD | no | 8.0 | Minimum structural score for any artifact |
| SANITIZE_SCOPE | no | . | Path scope passed to cex_sanitize.py --scope |
| MAX_PARALLEL | no | 4 | Worker count for parallelizable steps (S3 + S4) |

## Steps

### Pre-step: Setup

| Field | Value |
|-------|-------|
| Pre-condition | git repo on supported branch; Python 3.10+; _tools/ exists |
| Command | `pip install -r requirements.txt && cd $CEX_ROOT` |
| Output | environment ready signal; sys.path includes _tools/ |
| Timeout | 60s |

### Step 1: ASCII Gate (cex_sanitize)

| Field | Value |
|-------|-------|
| Pre-condition | Pre-step succeeded; staged or working-tree files present |
| Command | `python _tools/cex_sanitize.py --check --scope $SANITIZE_SCOPE` |
| Expected output | exit 0 = clean; exit 1 = list of dirty files (path + offending bytes) |
| On failure | block pipeline; print dirty paths; suggest `--fix` |
| Timeout | 30s |

### Step 2: Health Check (cex_doctor)

| Field | Value |
|-------|-------|
| Pre-condition | Step 1 passed |
| Command | `python _tools/cex_doctor.py` |
| Expected output | PASS/WARN/FAIL counts plus per-artifact warnings table |
| On failure | if FAIL > 0 block; if WARN only continue but attach report |
| Timeout | 120s |

### Step 3: Quality Gate (cex_score)

| Field | Value |
|-------|-------|
| Pre-condition | Step 2 passed (no FAIL) |
| Command | `python _tools/cex_score.py --structural --all` |
| Expected output | per-artifact 5D score, summary stats, count below threshold |
| On failure | if any score < SCORE_THRESHOLD list failures and block |
| Timeout | 300s |

### Step 4: Compilation Gate (cex_compile)

| Field | Value |
|-------|-------|
| Pre-condition | Step 2 passed |
| Command | `python _tools/cex_compile.py --all` |
| Expected output | compiled count, error count, per-file diff summary |
| On failure | list compilation errors with file:line; block if any |
| Timeout | 300s |
| Parallel | Can run alongside Step 3 |

### Step 5: Quality Report

| Field | Value |
|-------|-------|
| Pre-condition | Steps 3 and 4 completed |
| Command | aggregate scores + doctor warnings into a markdown summary |
| Expected output | markdown table: artifact, score, doctor state, compile state |
| On failure | Non-blocking (report generation is best-effort) |
| Timeout | 60s |

### Post-step: Signal + Commit

| Field | Value |
|-------|-------|
| Pre-condition | All steps completed |
| Command | write signal JSON to .cex/runtime/signals/; commit report if changed |
| Output | signal JSON path + git commit hash (if any changes staged) |
| Timeout | 30s |

## Dependency Graph

```
Pre -> S1 -> S2 --+--> S3 --+--> S5 -> Post
                  |         |
                  +--> S4 --+
```

S3 and S4 run in parallel after S2; S5 fans in both before Post.

## Timeout Configuration

| Step | Default | Max | Retry |
|------|---------|-----|-------|
| Pre  | 60s     | 120s | 1 |
| S1   | 30s     | 60s  | 0 |
| S2   | 120s    | 240s | 1 |
| S3   | 300s    | 600s | 1 |
| S4   | 300s    | 600s | 1 |
| S5   | 60s     | 120s | 0 |
| Post | 30s     | 60s  | 0 |



## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p12_wf_builder_8f_pipeline]] | related | 0.29 |
| [[p10_lr_chain_builder]] | related | 0.26 |
| [[p01_kc_git_hooks_ci]] | related | 0.26 |
| [[p04_hook_pre_commit_qa]] | related | 0.26 |
| [[p12_wf_orchestration_pipeline]] | related | 0.25 |
| [[bld_instruction_chain]] | related | 0.25 |
| [[p10_lr_instruction_builder]] | related | 0.25 |
| [[p05_cg_cexai_showcase]] | related | 0.24 |
| [[tpl_instruction]] | related | 0.24 |
| [[p11_qg_chain]] | related | 0.24 |
