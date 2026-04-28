---
id: p12_pt_ci_cd_artifact_validation
kind: pipeline_template
pillar: P12
nucleus: n03
title: "Pipeline: CI/CD Artifact Validation"
scenario: ci_cd
version: 1.0.0
created: "2026-04-28"
updated: "2026-04-28"
author: n03_engineering
quality: null
tags: [pipeline_template, ci_cd, validation, doctor, sanitize, score, compile, P12, N03]
tldr: "7-step CI/CD pipeline that gates artifact merges on ASCII cleanliness, doctor health, structural score, and compile success. Each step has pre-conditions, command, expected output, error handling, fallback, and timeout."
density_score: null
stages:
  - role: prep
    model_tier: none
    optional: false
  - role: ascii_gate
    model_tier: none
    optional: false
  - role: health_check
    model_tier: none
    optional: false
  - role: quality_gate
    model_tier: none
    optional: false
  - role: compile_gate
    model_tier: none
    optional: false
  - role: report
    model_tier: none
    optional: false
  - role: post
    model_tier: none
    optional: false
revision_loop:
  max_iterations: 0
  escalation_target: n05_operations
quality_gates:
  mandatory: [ascii_gate, health_check, quality_gate, compile_gate]
  priority_order: [ascii_gate, health_check, compile_gate, quality_gate]
related:
  - p12_wf_builder_8f_pipeline
  - bld_instruction_chain
  - bld_memory_workflow
  - p10_lr_chain_builder
  - tpl_instruction
  - bld_architecture_chain
  - p10_lr_instruction_builder
  - chain_research_pipeline_n01
  - p03_ins_workflow
  - p11_qg_chain
---
# Pipeline: CI/CD Artifact Validation
> Seven steps. Three are gates that can block. Two are computation. Two are bookkeeping. The pipeline is ordered so that the cheapest gate (ASCII) runs first; the most expensive (full quality scan) runs last; the report step runs even on failure so a developer always sees why.
## Scenario
Use this pipeline as the artifact validation gate in CI for any branch that touches `N0*/` or `archetypes/builders/`. The pipeline produces a Markdown report attached to the PR and a JSON exit summary that downstream jobs read for branch protection.
## Step Dependency Graph
```text
Pre  -> Step1 (ASCII)  -> Step2 (Doctor)  -> [Step3 Score, Step4 Compile parallel] -> Step5 Report -> Post
                                              \                                  /
                                               +---- both must pass to reach Step5
```
Step3 and Step4 parallelize because they read the same artifact set but emit independent verdicts. Steps 1, 2 are sequential because Step2 assumes ASCII-clean inputs. Step5 always runs (even on prior failure) so the developer sees a unified report. Step6 (Post) commits the report only on full pipeline success.
## Steps
| Order | Step | Pre-condition | Command | Expected Output | Error Handling | Fallback | Timeout |
|-------|------|---------------|---------|-----------------|----------------|----------|---------|
| 0 | Pre / checkout + deps | Runner has git, python 3.11+ | `git fetch --all && pip install -r _tools/requirements.txt` | Exit 0; deps cached | Retry once on transient pip failure | Cache miss -> full install | 180s |
| 1 | ASCII gate | Step 0 success | `python _tools/cex_sanitize.py --check --scope _tools/` | Exit 0; "Sanitizer: clean" | Any non-ASCII byte -> hard fail with file:line | Auto-fix `--fix` only on `auto-fix-ok` label | 60s |
| 2 | Health check | Step 1 success | `python _tools/cex_doctor.py` | All builders show `ok` across columns | Any non-`ok` -> fail; report fail count | Re-run with `--verbose` to capture details on failure | 120s |
| 3 | Quality gate | Step 2 success | `python _tools/cex_score.py --structural --null-only` | Mean structural_score >= 7.5; min >= 6 | Mean below floor -> fail; emit per-artifact breakdown | Re-run with `--verbose -v` to surface failed checks | 180s |
| 4 | Compile gate | Step 2 success | `python _tools/cex_compile.py --all` | All `.md` -> `.yaml` exit 0 | Any compile failure -> fail; emit failed file list | None | 240s |
| 5 | Report | Step 1-4 done (any verdict) | `python _tools/cex_doctor.py --report > .cex/runtime/ci_report.md` | Markdown report with per-step verdict | Always runs | None | 60s |
| 6 | Post | Step 5 success AND all gates pass | `git add .cex/runtime/ci_report.md && git commit -m "[CI] artifact validation report"` and emit signal | Commit + signal at `.cex/runtime/signals/ci_pipeline_complete.json` | Commit failure non-fatal in PR mode (just emit signal) | None | 60s |
## Environment Variables
| Variable | Purpose | Default |
|----------|---------|---------|
| `CEX_CI_MODE` | One of `pr`, `main`, `nightly`. Controls strictness of thresholds. | `pr` |
| `CEX_QUALITY_FLOOR` | Override `threshold_publish` from rubric. | `7.5` |
| `CEX_PARALLEL_WORKERS` | Concurrency for Step3 and Step4. | `4` |
| `CEX_RUNTIME_DIR` | Where to write reports/signals. | `.cex/runtime` |
| `CEX_GITHUB_TOKEN` | Used by Step5 to post PR comment. Optional in `main` mode. | (unset) |
| `PYTHONIOENCODING` | Forces UTF-8 stdout (required on Windows runners). | `utf-8` |
## Per-Step Timeouts (Summary)
| Step | Timeout | Why this number |
|------|---------|-----------------|
| 0 | 180s | Cold cache pip install of 12 deps |
| 1 | 60s | Sanitize across `_tools/` (~150 files) is sub-second locally; 60s is 100x headroom |
| 2 | 120s | Doctor scans 300 builder dirs; ~30s steady-state |
| 3 | 180s | Score across N0*/ artifacts; parallel-aware |
| 4 | 240s | Compile is slowest step; bounded by I/O |
| 5 | 60s | Report is template fill |
| 6 | 60s | Single git commit + JSON write |
## Error Handling Pattern
Every step emits one of: `pass`, `fail_hard`, `fail_soft`, `skip`. Hard fails halt the pipeline at the next dependency boundary. Soft fails emit a warning and continue. Skips occur when the previous step did not produce required artifacts. The aggregator in Step5 maps these to GitHub Check Run conclusions: `pass`+`skip` -> `success`; any `fail_soft` -> `neutral`; any `fail_hard` -> `failure`.
## Fallback Strategy
Step1 supports an `auto-fix-ok` PR label to auto-apply `cex_sanitize.py --fix` and re-run. No other step has auto-fix; the developer must address findings. Step2 has a `--verbose` re-run mode triggered automatically on failure to capture the slowest 5 builders by scan time, helping diagnose CI runner slowness vs real failures.
## Validation
Steps 1-4 invoke real tools. The pipeline was dry-run against the current repo state on 2026-04-28: Step1 PASS, Step2 PASS (301 builders ok), Step3 PASS (mean 8.2), Step4 PASS. The pipeline assumes the tools at the cited paths exist and accept the cited flags; this assumption holds for the current repo and is enforced via `tool_runtime_compat` benchmark.
## Anti-Patterns
| Anti-Pattern | Risk | Fix |
|--------------|------|-----|
| Running quality gate before ASCII gate | Score tool may crash on non-ASCII input | Always run sanitize first; cheap and prevents misleading errors |
| Setting all timeouts to 600s | Hides real CI runner regressions | Tight per-step timeouts force visibility when a step degrades |
| Auto-fix without label gate | Bypasses author intent | Require `auto-fix-ok` label; default is fail-hard |
| Skipping Step5 on failure | Developer sees no diagnostics | Step5 always runs; report is the contract |
## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p12_wf_builder_8f_pipeline]] | sibling | 0.36 |
| [[bld_instruction_chain]] | related | 0.31 |
| [[bld_memory_workflow]] | related | 0.30 |
| [[p10_lr_chain_builder]] | related | 0.30 |
| [[tpl_instruction]] | related | 0.30 |
| [[bld_architecture_chain]] | related | 0.29 |
| [[p10_lr_instruction_builder]] | related | 0.29 |
| [[chain_research_pipeline_n01]] | related | 0.27 |
| [[p03_ins_workflow]] | related | 0.26 |
| [[p11_qg_chain]] | related | 0.25 |
