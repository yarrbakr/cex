---
id: p12_pt_ci_cd_artifact_validation
kind: pipeline_template
pillar: P12
title: CI/CD Artifact Validation Pipeline
version: 1.0.0
quality: null
tags: [pipeline, ci-cd, validation, quality-gate, automation]
---
## Overview
This pipeline validates CEX artifacts before merge, release, or auto-publish. It gates downstream packaging by enforcing ASCII hygiene, repo health, structural scoring, and compilation. Run it in pull-request CI, scheduled audits, and pre-release checks.
## Environment
| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| CEX_ROOT | yes | . | Repo root containing `_tools/`, artifact folders, and `.cex/`. |
| SCORE_THRESHOLD | no | 8.0 | Lowest structural score allowed before the job fails. |
| SANITIZE_SCOPE | no | . | Path or subtree passed to `cex_sanitize` for targeted scans. |
| MAX_PARALLEL | no | 4 | Worker cap when CI shards score and compile branches. |
## Steps
### Pre-step: Setup
| Field | Value |
|-------|-------|
| Pre-condition | Git worktree is present, Python 3.10+ is on PATH, and `_tools/` exists under `$CEX_ROOT`. |
| Command | `cd "$CEX_ROOT" && git rev-parse --is-inside-work-tree && python --version && test -d _tools && echo ENV_READY` |
| Output | `ENV_READY` plus git and Python checks confirming the runner is in the correct repository. |
| Timeout | 60s |
### Step 1: ASCII Gate (cex_sanitize)
| Field | Value |
|-------|-------|
| Pre-condition | Setup completed and `$SANITIZE_SCOPE` resolves inside the repository. |
| Command | `python _tools/cex_sanitize.py --check --scope $SANITIZE_SCOPE` |
| Expected output | Exit `0` means executable files are ASCII-clean; exit `1` lists dirty files in scope. |
| On failure | Block the pipeline, print failing paths, and suggest `python _tools/cex_sanitize.py --fix --scope $SANITIZE_SCOPE`. |
| Timeout | 30s |
### Step 2: Health Check (cex_doctor)
| Field | Value |
|-------|-------|
| Pre-condition | Step 1 passed |
| Command | `python _tools/cex_doctor.py` |
| Expected output | PASS, WARN, and FAIL counts for frontmatter, density, naming, and wiring checks. |
| On failure | If `FAIL > 0`, stop and attach the failing artifact list; if only warnings exist, continue and carry them into the final report. |
| Timeout | 120s |
### Step 3: Quality Gate (cex_score)
| Field | Value |
|-------|-------|
| Pre-condition | Step 2 passed (no FAIL) |
| Command | `python _tools/cex_score.py --structural --all` |
| Expected output | Per-artifact structural scores plus a summary that exposes low-scoring artifacts quickly. |
| On failure | If any artifact scores below `$SCORE_THRESHOLD`, block promotion and list each failing artifact with its score. |
| Timeout | 300s |
### Step 4: Compilation Gate (cex_compile)
| Field | Value |
|-------|-------|
| Pre-condition | Step 2 passed |
| Command | `python _tools/cex_compile.py --all` |
| Expected output | Compiled artifact count, emitted output paths, and explicit errors for files that fail translation. |
| On failure | Print all compilation errors, fail the job, and prevent downstream release work from starting. |
| Timeout | 300s |
| Parallel | Can run alongside Step 3 |
### Step 5: Quality Report
| Field | Value |
|-------|-------|
| Pre-condition | Steps 3 + 4 completed |
| Command | `python -c "from pathlib import Path; p=Path('.cex/runtime/reports/ci_cd_validation_report.md'); p.parent.mkdir(parents=True, exist_ok=True); p.write_text('# CI/CD Validation Report\\n\\n| Gate | Status | Notes |\\n|---|---|---|\\n| ASCII | see Step 1 log | sanitize output |\\n| Doctor | see Step 2 log | pass-warn-fail summary |\\n| Score | see Step 3 log | threshold from SCORE_THRESHOLD |\\n| Compile | see Step 4 log | compile output |\\n', encoding='utf-8')"` |
| Expected output | Markdown report at `.cex/runtime/reports/ci_cd_validation_report.md` with a gate summary table. |
| On failure | Non-blocking (report generation is best-effort) |
| Timeout | 60s |
### Post-step: Signal + Commit
| Field | Value |
|-------|-------|
| Pre-condition | All steps completed; blocking gates are green or the run has already exited failed. |
| Command | `python -c "from _tools.signal_writer import write_signal; write_signal('n03', 'complete', 9.0, mission='ci_cd_artifact_validation')" && git add .cex/runtime/signals/ N03_engineering/P12_orchestration/ && git commit -m "[CI] artifact validation report"` |
| Output | Signal JSON under `.cex/runtime/signals/` and a git commit hash if tracked outputs changed. |
| Timeout | 30s |
## Dependency Graph
```text
Pre-step -> S1 -> S2 -> +-> S3 --+
                       |         |
                       +-> S4 --+-> S5 -> Post-step
```
Rule: S1 and S2 are sequential. After doctor clears the repo, Step 3 and Step 4 may run in parallel. Step 5 waits for both branches, and the post-step runs last to signal and persist report output.
## Timeout Configuration
| Step | Default | Max | Retry |
|------|---------|-----|-------|
| Pre-step: Setup | 60s | 120s | 0 automatic retries; fail fast on missing repo or Python |
| Step 1: ASCII Gate | 30s | 90s | 0 automatic retries; requires a content fix |
| Step 2: Health Check | 120s | 240s | 1 retry for transient runner failure |
| Step 3: Quality Gate | 300s | 600s | 1 retry after shard or process interruption |
| Step 4: Compilation Gate | 300s | 600s | 1 retry after transient IO failure |
| Step 5: Quality Report | 60s | 120s | 1 retry; non-blocking if still unsuccessful |
| Post-step: Signal + Commit | 30s | 90s | 0 automatic retries; operator inspects signal or git failure |
## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_instruction_chain]] | related | 0.24 |
| [[p05_cg_cexai_showcase]] | related | 0.24 |
| [[p11_fb_pipeline_template]] | related | 0.24 |
| [[p11_fb_usage_report]] | related | 0.24 |
| [[p12_wf_builder_8f_pipeline]] | related | 0.24 |
| [[p05_cg_cex]] | related | 0.24 |
| [[showcase_quickstart_guide_cexai]] | related | 0.23 |
| [[p11_fb_quality_gate]] | related | 0.23 |
| [[p11_qg_chain]] | related | 0.23 |
| [[p11_fb_voice_pipeline]] | related | 0.23 |
