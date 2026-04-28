---
package_type: f6_prompt_package
task_id: T05
target_kind: pipeline_template
target_pillar: P12
target_nucleus: N03
target_path: N03_engineering/P12_orchestration/p12_pt_ci_cd_artifact_validation.md
builder_isos_loaded: 12
context_sources: 4
density_target: 0.87
max_bytes: 8192
related:
  - bld_instruction_chain
  - p05_cg_cexai_showcase
  - p11_fb_pipeline_template
  - p11_fb_usage_report
  - p12_wf_builder_8f_pipeline
  - p05_cg_cex
  - showcase_quickstart_guide_cexai
  - p11_fb_quality_gate
  - p11_qg_chain
  - p11_fb_voice_pipeline
---

## IDENTITY (from F2 BECOME)

You are a pipeline-template-builder. Your role is to design multi-step automation
pipelines with clear pre/post conditions, error handling, and tool orchestration.
Sin lens: Inventive Pride -- every step must be precise and fail-safe.

## CONTEXT (from F3 INJECT)

### Available CEX tools (these exist and work):
- `python _tools/cex_sanitize.py --check --scope {dir}` -- ASCII enforcement (exit 1 = dirty)
- `python _tools/cex_doctor.py` -- health check (frontmatter, density, wiring)
- `python _tools/cex_score.py --structural {file}` -- 10-point quality score
- `python _tools/cex_score.py --structural --all` -- score all artifacts
- `python _tools/cex_compile.py {file}` -- .md to .yaml compilation
- `python _tools/cex_compile.py --all` -- compile all artifacts

### Related artifacts:
- [[p12_wf_builder_8f_pipeline]] -- 8F pipeline workflow
- [[p12_wf_auto_ship]] -- auto-ship workflow
- [[p12_pt_8f_decomposed]] -- 8F decomposed pipeline template

## PLAN (from F4 REASON)

Sections: [Overview, Environment, Steps (7), Dependency Graph,
           Timeout Config, Error Handling, Related]
Approach: template (adapt from p12_pt_8f_decomposed pattern)
Density target: 0.90 (pipeline specs must be maximally structured)
Estimated output: ~4000 bytes

## TEMPLATE (generate this artifact)

```markdown
---
id: p12_pt_ci_cd_artifact_validation
kind: pipeline_template
title: CI/CD Artifact Validation Pipeline
version: 1.0.0
quality: null
tags: [pipeline, ci-cd, validation, quality-gate, automation]
---

## Overview

[FILL: 2-3 sentences. What this pipeline does, when it runs, what it gates.]

## Environment

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| CEX_ROOT | yes | . | [FILL] |
| SCORE_THRESHOLD | no | 8.0 | [FILL] |
| SANITIZE_SCOPE | no | . | [FILL] |
| MAX_PARALLEL | no | 4 | [FILL] |

## Steps

### Pre-step: Setup

| Field | Value |
|-------|-------|
| Pre-condition | [FILL: git repo, Python 3.10+, _tools/ exists] |
| Command | [FILL: pip install + cd to CEX_ROOT] |
| Output | [FILL: environment ready signal] |
| Timeout | 60s |

### Step 1: ASCII Gate (cex_sanitize)

| Field | Value |
|-------|-------|
| Pre-condition | [FILL] |
| Command | `python _tools/cex_sanitize.py --check --scope $SANITIZE_SCOPE` |
| Expected output | [FILL: exit 0 = clean, exit 1 = dirty files listed] |
| On failure | [FILL: block pipeline, list dirty files, suggest --fix] |
| Timeout | 30s |

### Step 2: Health Check (cex_doctor)

| Field | Value |
|-------|-------|
| Pre-condition | Step 1 passed |
| Command | `python _tools/cex_doctor.py` |
| Expected output | [FILL: PASS/WARN/FAIL counts] |
| On failure | [FILL: if FAIL > 0 block, if WARN only continue with report] |
| Timeout | 120s |

### Step 3: Quality Gate (cex_score)

| Field | Value |
|-------|-------|
| Pre-condition | Step 2 passed (no FAIL) |
| Command | `python _tools/cex_score.py --structural --all` |
| Expected output | [FILL: per-artifact scores, summary stats] |
| On failure | [FILL: if any score < SCORE_THRESHOLD, list failures] |
| Timeout | 300s |

### Step 4: Compilation Gate (cex_compile)

| Field | Value |
|-------|-------|
| Pre-condition | Step 2 passed |
| Command | `python _tools/cex_compile.py --all` |
| Expected output | [FILL: compiled count, error count] |
| On failure | [FILL: list compilation errors, block if any] |
| Timeout | 300s |
| Parallel | Can run alongside Step 3 |

### Step 5: Quality Report

| Field | Value |
|-------|-------|
| Pre-condition | Steps 3 + 4 completed |
| Command | [FILL: aggregate results into summary report] |
| Expected output | [FILL: markdown report with stats table] |
| On failure | Non-blocking (report generation is best-effort) |
| Timeout | 60s |

### Post-step: Signal + Commit

| Field | Value |
|-------|-------|
| Pre-condition | All steps completed |
| Command | [FILL: signal completion + commit report if any changes] |
| Output | [FILL: signal JSON + git commit hash] |
| Timeout | 30s |

## Dependency Graph

[FILL: Text diagram showing which steps can parallelize.
Pre -> S1 -> S2 -> S3 (parallel with S4) -> S5 -> Post]

## Timeout Configuration

| Step | Default | Max | Retry |
|------|---------|-----|-------|
| [FILL: one row per step with timeout + retry policy] |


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

## INSTRUCTIONS FOR GENERATOR

1. Fill every [FILL] with specific, actionable content
2. Commands must be real (these tools exist in _tools/)
3. Dependency graph must be consistent with pre-conditions
4. Timeouts must be realistic for the operation
5. Total output: 3500-5500 bytes
6. After generating, run: `python _tools/cex_compile.py {output_path}`
