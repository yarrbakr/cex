---
name: quota-aware-dispatch
description: Probe provider quotas across Claude, Gemini, Codex, and Ollama before any grid dispatch so exhausted providers do not poison the run.
when:
  - About to invoke `bash _spawn/dispatch.sh grid` for any mission.
  - Planning a multi-nucleus wave that will consume meaningful provider tokens.
  - Resuming a long-running session where provider quota state may have shifted.
kind: skill
pillar: P04
nucleus: n04
quality: null
version: 1.0.0
created: 2026-04-27
updated: 2026-04-27
multi_runtime: true
runtimes: [claude, codex, gemini, ollama]
density_score: 0.86
tags: [skill, autofire, quota, dispatch, autowire, layer3]
related:
  - cex_quota_check
  - cex_router_v2
  - nucleus_models
  - p01_kc_cex_orchestration_architecture
  - cross_wave_cleanup
---

# Quota Aware Dispatch

## When this fires
- N07 (or any orchestrator) is about to call `bash _spawn/dispatch.sh grid <MISSION>`.
- A wave plan has 3+ nuclei and the runtime mix is not yet known healthy.
- A previous wave failed with provider 429/quota errors and the next wave is about to start.

## What to do
1. Run `python _tools/cex_quota_check.py --all --cache` BEFORE writing handoffs or invoking dispatch.
2. Parse the output: providers reported as `exhausted` or `degraded` must NOT receive new work in this wave.
3. Update each handoff's `fallback_chain` to put healthy providers first and exhausted ones last (or remove them entirely from this wave).
4. If ALL providers for a given nucleus are exhausted, stop. Surface the situation to the user instead of dispatching to a dead pool.
5. Re-run the check at most once per 5 minutes. The `--cache` flag stores results in `.cex/cache/quota/` to avoid hammering provider APIs.
6. After dispatch completes, do not re-probe quota -- rely on per-call routing in `cex_router_v2` for fine-grained fallback.

## Example
- N07 plans a 5-nucleus grid. Skill auto-fires `cex_quota_check --all --cache`. Result: Gemini-2.5-Pro RPM is depleted. N07 swaps Gemini-Pro for Gemini-Flash in three handoffs, then dispatches the grid; no nucleus stalls on a 429.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[cex_quota_check]] | downstream | 0.90 |
| [[cex_router_v2]] | sibling | 0.70 |
| [[nucleus_models]] | upstream | 0.65 |
| [[p01_kc_cex_orchestration_architecture]] | upstream | 0.55 |
| [[cross_wave_cleanup]] | sibling | 0.50 |
