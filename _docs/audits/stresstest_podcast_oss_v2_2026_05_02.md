---
id: stresstest_podcast_oss_v2_2026_05_02
kind: incident_report
pillar: P11
nucleus: N07
title: "Stress Test Report -- PODCAST_OSS_V2"
version: 1.0.0
quality: null
created: "2026-05-02"
audit_type: pre_release_stress_test
mission: PODCAST_OSS_V2_STRESSTEST
predecessor: PODCAST_OSS_V2 (commits 537ce6fbd..59a92f753, 9 commits)
outcome: pushed_to_public
related:
  - p01_kc_cex_orchestration_architecture
  - kc_cex_as_digital_asset
  - spec_8f_decompose
---

# Stress Test Report -- PODCAST_OSS_V2

PODCAST_OSS_V2 shipped 7 waves yesterday (boot resolver, decompose dispatch,
release tooling, EN podcast scripts, PT-BR mirror, Obsidian Tour Mode,
cex_obsidian_util, OSS hardcoded audit). Push to public was deferred for
stress-testing with REAL execution. This report captures the test results
and resulting fixes.

## Mission outcome

**PUSHED**: 17 commits + tags `v1.4.0` and `v1.5.0` shipped to
`github.com/GatoaoCubo/cex` on 2026-05-02 at 13:42 UTC-3. Both GitHub
releases visible. `git rev-list --count public/main..main = 0`.

## Pre-flight (PHASE 0)

PowerShell profile harden: replaced stub `function cex { & ... }` (no args,
no cwd) with idempotent block that uses `Push-Location $env:CEX_HOME`,
`[Parameter(ValueFromRemainingArguments=$true)]$Rest`, and `Test-Path`
guard. Idempotent via `# --- CEX-AUTO-SETUP ---` markers.

## Wave audits (PHASE 1)

| Wave | Result | Fixes applied |
|------|--------|---------------|
| W1   | FIX+PASS | shorthand expansion bug + 8 functional opus-4-7 drift items |
| W2   | FIX+PASS | decompose pipeline 2 bugs (Stage 1 early-return + Stage 2 intent guard) |
| W3   | PASS    | release tooling baseline confirmed (4 pre-existing FAILs as predicted) |
| W4   | PASS    | Mode A/B redundancy = 1 ep, CEXAI examples present, voices stream |
| W4b  | PASS    | _pt/ stays gitignored (10 PT-BR scripts local-only), 2 PT voices stream |
| W5   | PASS    | 0/72 anchor-heading mismatches across 10 manifests, ep10 graph-view |
| W6   | PASS    | 11/0/0 podcast_setup, imports clean, walkthrough 144 lines |
| W7   | PASS    | 0 BLOCKER + 0 HIGH, 92 MEDIUM advisory matches baseline |

## Bugs fixed in-session

**W1.1: PS resolver returned shorthand**
- Cause: `cex_boot_pipeline.py` returned the yaml `model:` value verbatim.
  Python `cex_model_resolver.py` expanded shorthand; PS path skipped it.
- Fix: add `_SHORTHAND_MAP` + `_expand_model()` in pipeline, applied after
  router merge. Cache busted to refresh stale entries.
- Commit: `3d1c3fd51`

**W1.2: opus-4-6 drift across tools**
- Cause: 8 functional + 5 docstring references to deprecated `claude-opus-4-6`.
- Fix: `cex_theme.py` display, `cex_token_budget.py` MODEL_ENCODINGS+MODEL_MAX_TOKENS,
  `cex_model_resolver.py` fallbacks, `cex_router_v2.py` BACKEND_CLAUDE_OPUS,
  `nucleus_models.yaml` tiers list, `cex_provider_discovery.py`,
  `cex_model_updater.py`, `cex_stress_runner.py`. Retained: `cex_hygiene.py`
  STALE_SLUGS detector + `cex_cost_tracker.py` historical pricing.
- Commit: `3d1c3fd51`

**W2.A: Stage 1 never wrote prompt_package**
- Cause: setting `args.step = 4` made `_run_mode_b` early-return BEFORE
  `_write_prompt_package()` was called. `_find_latest_package` then fed
  Stage 2 a stale package from a prior unrelated test.
- Fix: drop the `args.step` assignment for `--stage 1`. F1-F4 loop
  completes naturally; the dry_run guard at the end of `_run_mode_b`
  prevents Stage 2 auto-execution during dispatch.
- Commit: `6e0052b1a`

**W2.B: Stage 2 rejected at intent guard**
- Cause: `if not args.intent and not args.kind: print_help; sys.exit(1)`
  fired whenever Stage 2 was invoked with only `--prompt-package`.
  argparse dumped help to stdout (not stderr) which masked the error,
  causing the dispatch fallback chain (Haiku -> Gemini -> Qwen3) to
  exhaust in 1 second total.
- Fix: extend guard to also bypass when `--prompt-package` is set; then
  hydrate `args.kind` + `args.intent` from the package frontmatter
  (`target_kind:` field + `# Task for X:` line).
- Commit: `6e0052b1a`

## Verification of W2 fixes (real LLM run)

```
bash _spawn/dispatch.sh decompose n03 "create kc_decompose_smoke_test_2026_05_03"
```
- Stage 1: pp_smoke_eval_N07_auto_*.md written (9.2 KB) -- previously failed silently
- Stage 2 (Haiku F6.B 64s real inference): 1620-byte artifact at
  `N03_engineering/artifacts/p07_se_kc_decompose_smoke_test.md`
- F7: PASS 6/6 gates, 0 retries
- F8: commit 7f25d610e + signal_n07_*.json
- Total: 75 seconds end-to-end

## Deferred follow-up issues (filed for N03)

| Severity | Issue |
|----------|-------|
| MEDIUM | Bug C: intent classifier maps `kc_*_smoke_test` -> smoke_eval; needs prefix-aware classification (kc_/p01_/etc) ahead of substring matching |
| MEDIUM | Bug D: cex_cost_tracker shows 0 calls; execute_prompt path doesn't log cost; breaks "decompose ~30% Opus solo" KPI tracking |
| OBSERVATION | Audio playback + live Obsidian Tour Mode require user-side device + Obsidian running; programmatic checks all PASS |

## Push details

```
[release] Pushing main (17 commits) to public
   f7a3aa62c..55e67b3fe  main -> main
[release] Pushing 2 missing stable tag(s) to public: v1.5.0, v1.4.0
 * [new tag]             v1.5.0 -> v1.5.0
 * [new tag]             v1.4.0 -> v1.4.0
[release] Creating GitHub release v1.5.0
[release] OK: release v1.5.0 created
[release] Creating GitHub release v1.4.0
[release] OK: release v1.4.0 created
[release] DONE in 8702ms (mode=live, tags_pushed=2)
```
