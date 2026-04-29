---
id: spec_8f_merge_production
kind: decision_record
title: "MISSION_8F_MERGE: Production Integration of 8F Decomposition + Parallel Batch Processing"
version: 2.0.0
status: stable
author: n07
created: 2026-04-28
updated: 2026-04-28
mission: 8F_MERGE
evidence: "STRESS_TEST_DECOMPOSE (77 runs, 6 runtimes, 3 modes) + VERIFY_COMMIT_FIX (3/3 pass) + codebase audit (43 files + 188 && contamination)"
depends_on: spec_8f_decompose
deferred:
  - MISSION_OLLAMA_F6_FINETUNE (local model training)
tags: [8f, decomposition, production-merge, parallel-batch, routing, multi-runtime]
quality: null
related:
  - spec_8f_decompose
  - kc_stress_test_decompose_results
  - p12_pt_8f_decomposed
  - p06_if_prompt_package
  - p07_sr_structural_score_v2
  - decision_record_runtime_coverage
  - p02_fc_cex_model_fallback
---

# SPEC: MISSION_8F_MERGE -- Production Integration

## 1. Problem Statement

8F Decomposition (Mode B) exists as a validated experiment with 74 data points proving:
- Gemini flash-lite: +1.7 avg lift (6.3 -> 7.9) via decomposition
- Codex GPT-4.1: 9.5/10 on code tasks via decomposition
- Ollama llama3.1:8b: 9/9 tasks pass at 7/10 via decomposition (vs 1/6 raw)
- Claude models: zero benefit from decomposition (already 9-10/10)

**The gap**: this capability lives in experiment scripts (`.cex/experiments/stress_decompose/run_*.sh`), not in the production pipeline. To use Mode B today, you must manually write prompt packages and shell scripts. The production tools (`cex_8f_runner.py`, `dispatch.sh`, boot scripts) have **zero awareness** of decomposition.

**This spec** merges 8F decomposition into the production codebase AND adds parallel batch processing for multi-task dispatch.

## 2. Architecture: What Changes

```
BEFORE (current):
  dispatch.sh -> boot/n0X.ps1 -> claude/gemini/ollama CLI -> monolithic 8F (F1-F8)
  Result: cheap models fail at F1-F4, produce garbage, waste quota

AFTER (merged):
  dispatch.sh --mode auto -> boot/n0X.ps1 -> read tier from config
    IF tier == full_8f:       run monolithic F1-F8 (unchanged)
    IF tier == f6_generation: 
      Stage 1: N07 runs F1-F4 (Opus), writes prompt_package to .cex/runtime/packages/
      Stage 2: target model reads prompt_package, runs F6 only
      Stage 3: tools run F7-F8 (validate + commit + signal)
    IF tier == preflight_aux: read-only tasks only, no artifact production

PARALLEL BATCH (new):
  dispatch.sh --batch tasks.tsv -> spawn N workers in parallel
    Each worker: read prompt_package -> F6 -> F7-F8
    Controller: monitor progress, collect results, consolidate
    Concurrency: configurable (default 3 for Ollama, 6 for cloud)
```

## 3. Evidence Base

### 3.1 STRESS_TEST_DECOMPOSE (77 runs)

| Model | Mode A (mono) | Mode B (decomposed) | Delta | Verdict |
|-------|--------------|---------------------|-------|---------|
| Opus | 10.0 (9/9) | N/A | 0 | full_8f tier, no decomposition |
| Sonnet | 10.0 (9/9) | N/A | 0 | full_8f tier, no decomposition |
| Haiku | 9.0 (9/9) | 9.0 (9/9) | 0 | full_8f tier (already works) |
| Gemini flash-lite | 7/10 (A) | 8/10 (B) | +1 | f6_generation tier, USE decomposition |
| Codex GPT-4.1 | N/A | 9.5 (4/4) | N/A | f6_generation tier, code tasks only |
| Ollama llama3.1:8b | N/A | 7.0 (9/9) | +6.0 vs C | f6_generation tier (GPU required) |
| Ollama qwen3:14b | N/A | FAIL (0/2) | N/A | DEAD -- thinking tags consume output budget |

Source: `.cex/experiments/stress_decompose/results/stress_results.tsv` (77 rows)

### 3.2 VERIFY_COMMIT_FIX (2026-04-28)

Root cause of all prior "can't commit" failures: handoff instructions used `&&` (bash syntax) but Gemini/Codex CLIs execute in PowerShell on Windows, where `&&` is not a valid operator.

| Runtime | Mode | Score | Time | Committed? | Fix |
|---------|------|-------|------|------------|-----|
| Gemini flash-lite | A | 7/10 | 137s | YES | Split `git add && git commit` into separate commands |
| Gemini flash-lite | B | 8/10 | 31s | YES | Same |
| Codex GPT-4.1 | B | 8/10 | 107s | YES | Same (already split; phantom path also fixed) |

**All 3 runtimes now commit autonomously.** 12 `.ps1` + 4 `.md` files fixed.

### 3.3 Pricing Model (Subscription-Based)

CEX users access LLMs via subscriptions, not raw API keys:

| Tier | Runtime | Auth | Cost | Score (Mode B) |
|------|---------|------|------|----------------|
| Premium | Claude Opus | Claude Max subscription | $100-200/mo | 10/10 |
| Recommended | Claude Sonnet | Claude Pro/Max subscription | $20-200/mo | 10/10 |
| Budget | Claude Haiku | Claude Pro/Max subscription | $20-200/mo | ~8/10 |
| Free | Gemini flash-lite | Google account (free tier) | $0 | 8/10 |
| Free (OpenAI) | Codex GPT-4.1 | ChatGPT Plus/Pro subscription | $20-200/mo | 8/10 |
| Free (local) | Ollama llama3.1:8b | Local install (CUDA GPU required) | $0 + hardware | 7/10 |

**Solid base**: Claude (Haiku/Sonnet/Opus via subscription). **Free fallback**: Gemini Mode B. **Local option**: Ollama with supported GPU only.

Ollama CPU-only is impractical (all models timeout at 600s). qwen3:14b is dead for Mode B (thinking tags).

## 4. CRUD Matrix -- Full File Impact

### 4.1 UPDATE (modify existing files)

#### Wave 1: Core Pipeline (CRITICAL -- blocks everything)

| # | File | Lines | What Changes | Effort | Test |
|---|------|-------|-------------|--------|------|
| 1 | `_tools/cex_8f_runner.py` | 1935 | Add `--mode auto\|A\|B` flag. In mode B: F1-F4 write prompt_package to `.cex/runtime/packages/{task_id}.md`, then call target model for F6 only, then run tool council for F7-F8. Add `--batch` flag for parallel task processing. | HIGH | Run 9 stress test tasks, compare scores to experiment baseline |
| 2 | `_spawn/dispatch.sh` | ~500 | Add `--mode auto\|A\|B` flag. In `auto`: read tier from `nucleus_models.yaml` via `resolve_model.ps1`, route to correct mode. Add `--batch <file>` flag for parallel dispatch. | MEDIUM | `dispatch.sh solo-ollama n03 "task" --mode auto` should auto-detect f6_generation |
| 3 | `_spawn/spawn_grid.ps1` | ~600 | Pass `-Mode` parameter through to boot scripts. Add `-BatchFile` parameter for parallel batch input. | MEDIUM | Grid dispatch with mixed tiers (Claude + Ollama) should auto-route |

#### Wave 2: Validation Pipeline (HIGH -- enables quality gates)

| # | File | Lines | What Changes | Effort | Test |
|---|------|-------|-------------|--------|------|
| 4 | `_tools/cex_score.py` | ~800 | Add checks 9 (`artifact_on_disk`: path exists) and 10 (`git_committed`: `git show HEAD:{path}` succeeds). Update `--structural` flag output. | LOW | Score a committed artifact = 10/10. Score an uncommitted = 9/10. |
| 5 | `_tools/cex_doctor.py` | ~1200 | Add BLOCKING gate: signal.status=="complete" AND artifact not on disk = FAIL. | LOW | Signal without deliverable = FAIL. Signal with deliverable = PASS. |

#### Wave 3: Config + Routing (MEDIUM -- enables auto-detection)

| # | File | Lines | What Changes | Effort | Test |
|---|------|-------|-------------|--------|------|
| 6 | `.cex/config/nucleus_models.yaml` | ~360 | Add formal `tiers:` section at top (full_8f, f6_generation, preflight_aux, local_f6, unsupported). Ensure every fallback_chain entry has `tier:` field. Add `default_mode:` per nucleus. | LOW | `python -c "import yaml; d=yaml.safe_load(open('.cex/config/nucleus_models.yaml')); assert 'tiers' in d"` |
| 7 | `_tools/cex_router_v2.py` | ~400 | Add `get_mode(model_name) -> str` function that returns "A" or "B" based on tier lookup. Already tier-aware -- this is a thin wrapper. | LOW | `get_mode("claude-opus-4-6")` = "A". `get_mode("gemini-2.5-flash")` = "B". |

#### Wave 4: Boot Scripts (LOW -- mechanical, same change x35)

| # | File pattern | Count | What Changes | Effort each | Test |
|---|-------------|-------|-------------|-------------|------|
| 8 | `boot/n0{1-7}.ps1` | 7 | Read `$Tier` from nucleus_models.yaml. If tier != full_8f, pass `--mode B` to 8f_runner or inject prompt_package path into handoff. | LOW | Boot n03 with Ollama model -> reads tier -> runs Mode B |
| 9 | `boot/n0{1-7}_gemini.ps1` | 7 | Same as above | LOW | Same |
| 10 | `boot/n0{1-7}_codex.ps1` | 7 | Same as above | LOW | Same |
| 11 | `boot/n0{1-7}_ollama.ps1` | 7 | Same as above | LOW | Same |
| 12 | `boot/n0{1-7}_litellm.ps1` | 7 | Same as above | LOW | Same |

**Total UPDATE: 41 files (6 substantive + 35 mechanical)**

### 4.2 CREATE (new files)

| # | File | Purpose | Effort | Wave |
|---|------|---------|--------|------|
| 13 | `.cex/runtime/packages/` | Directory for Stage 1 prompt package output (auto-created) | TRIVIAL | 1 |
| 14 | `.cex/kinds_meta.json` + `prompt_package` | Add kind entry for prompt_package (pillar P03, llm_function INJECT) | LOW | 2 |
| 15 | `_tools/cex_batch_runner.py` | Production parallel batch processor. Reads task list (TSV/YAML), spawns N workers, monitors, consolidates. Replaces experiment shell scripts. | MEDIUM | 3 |
| 16 | `N00_genesis/P03_prompt/tpl_prompt_package.md` | Template for prompt package format (standardize from experiment) | LOW | 2 |

**Total CREATE: 4 items**

### 4.3 ARCHIVE (move from experiment to reference)

| # | File | Action | Wave |
|---|------|--------|------|
| 17 | `.cex/experiments/stress_decompose/run_*.sh` (6 files) | Archive as reference. Replaced by `cex_batch_runner.py`. | 4 |
| 18 | `.cex/experiments/stress_decompose/prompt_packages/` (9 files) | Move to `N00_genesis/P03_prompt/examples/` as reference prompt packages | 4 |

**Total ARCHIVE: 15 files (no deletion, just reorganization)**

### 4.4 NO CHANGE (validated as stable)

| Category | Count | Reason |
|----------|-------|--------|
| `.claude/rules/*.md` | 9 | 8F rules are stage-agnostic |
| `.claude/agents/*.md` | 604 | Agents are identity (F2), not pipeline routing |
| `archetypes/builders/` | 305 dirs | Builder ISOs loaded by Opus in Stage 1, not by cheap models |
| Decomposition artifacts | 6 | Already in main tree from MISSION_8F_DECOMPOSE |
| `cex_router_v2.py` | 1 | Already tier-aware (just needs thin wrapper) |

**Total NO CHANGE: ~925 files**

## 5. Parallel Batch Processing Architecture

### 5.1 Why

Current state: tasks run sequentially (one handoff -> one nucleus -> wait -> next). A 9-task stress test takes ~30 min on Ollama. With 3 concurrent workers, same test takes ~10 min.

### 5.2 Design

```
cex_batch_runner.py
  Input:  task_list.yaml (or TSV, or glob of prompt_packages)
  Config: --workers N (default 3)
          --mode auto|A|B (default auto)
          --timeout 600 (per task)
          --model <override> (optional)

  Algorithm:
    1. Read task list
    2. For each task, resolve tier -> mode via cex_router_v2.get_mode()
    3. If mode B: check .cex/runtime/packages/ for cached prompt_package
       If not cached: generate via cex_8f_runner F1-F4 (Opus, sequential)
    4. Dispatch N workers (multiprocessing.Pool or asyncio):
       Each worker: call Ollama/Gemini API with prompt_package -> write artifact -> F7 validate
    5. Collect results, update TSV, report summary
    6. git add + git commit batch
```

### 5.3 Concurrency Limits

| Runtime | Max Workers | Reason |
|---------|------------|--------|
| Ollama (CPU) | 2-3 | Single model loaded, concurrent requests queue internally |
| Ollama (GPU) | 4-6 | GPU memory shared, Ollama handles scheduling |
| Gemini free | 3 | RPM limits on flash-lite |
| Gemini paid | 10 | Higher RPM |
| Claude | 6 | Max sub-agents per session |
| Codex | 1 | Sequential by design |

### 5.4 Integration with Grid

Parallel batch sits BETWEEN solo and grid:

| Dispatch Mode | What | When | Concurrency |
|---------------|------|------|-------------|
| `solo` | 1 nucleus, 1 task | Simple build | 1 |
| `batch` | 1 nucleus, N tasks | Sweep/evolve/stress test | 2-6 workers |
| `grid` | N nuclei, N tasks | Mission with cross-nucleus deps | N nuclei (1 task each) |
| `grid --batch` | N nuclei, M tasks each | Full mission with parallel batching | N x M workers |

## 6. Wave Plan (Execution Order)

### Wave 0: Infrastructure Debt (N07 solo -- prerequisite)

| # | Deliverable | Owner | Effort | Status |
|---|-------------|-------|--------|--------|
| 0.1 | Fix `&&` in boot `.ps1` (8 files) | N07 | 15 min | DONE |
| 0.2 | Fix `&&` in rules/commands/skills `.md` (4 files) | N07 | 10 min | DONE |
| 0.3 | Fix phantom `n03-8f-enforcement.md` path (3 files) | N07 | 5 min | DONE |
| 0.4 | Fix `&&` in test script handoffs (2 files) | N07 | 5 min | DONE |
| 0.5 | Sweep `&&` in HIGH builder ISOs (10 files) | N07 | 20 min | DONE |
| 0.6 | Sweep `&&` in HIGH genesis templates/examples (5 files) | N07 | 15 min | DONE |
| 0.7 | Fix phantom paths in 13 boot scripts (codex/gemini/sh) | N07 | 15 min | DONE |
| 0.8 | Clean stale worktree `.cex/worktrees/wt_1777401952/` | N07 | -- | SKIP (active) |
| 0.9 | Clean stale runtime tmp (8 files) + empty dirs + PID | N07 | 5 min | DONE |

### Wave 1: Core Pipeline (N05 + N07 co-build)

| # | Deliverable | Owner | Depends On | Effort | Status |
|---|-------------|-------|-----------|--------|--------|
| 1.1 | `nucleus_models.yaml` tier formalization | N07 | none | 30 min | DONE |
| 1.2 | `cex_8f_runner.py` --mode flag + decomposed path | N07 | 1.1 | 4 hours | DONE |
| 1.3 | `dispatch.sh` --mode auto | N07 | 1.2 | 1 hour | DONE (auto-detect in runner, no dispatch.sh changes needed) |
| 1.4 | Smoke test: Mode B dry-run produces prompt_package | N07 | 1.3 | 30 min | DONE |

### Wave 2: Validation + Kind Registration

| # | Deliverable | Owner | Depends On | Effort | Status |
|---|-------------|-------|-----------|--------|--------|
| 2.1 | `cex_score.py` checks 9-10 | N05 | none | 1 hour | DONE (pre-existing) |
| 2.2 | `cex_doctor.py` signal-without-deliverable gate | N05 | none | 1 hour | DONE (pre-existing) |
| 2.3 | `prompt_package` kind in `kinds_meta.json` | N07 | none | 30 min | DONE |
| 2.4 | Prompt package template in N00_genesis | N07 | none | 30 min | DONE |

### Wave 3: Parallel Batch Processor

| # | Deliverable | Owner | Depends On | Effort | Status |
|---|-------------|-------|-----------|--------|--------|
| 3.1 | `cex_batch.py` parallel workers + --mode + --model | N07 | 1.2 | 3 hours | DONE |
| 3.2 | `spawn_grid.ps1` -BatchFile param | N05 | 3.1 | 1 hour | SKIP (batch runner is standalone, grid integration deferred) |
| 3.3 | Stress test: 9 tasks via batch runner | N07 | 3.1 | 30 min | DEFERRED (requires Ollama/GPU, hardware-dependent) |

### Wave 4: Boot Scripts + Cleanup

| # | Deliverable | Owner | Depends On | Effort | Status |
|---|-------------|-------|-----------|--------|--------|
| 4.1 | Boot script tier routing (35 files) | N07 | 1.1 | 2 hours | DONE (auto-detect in runner; boot scripts pass model, runner resolves tier) |
| 4.2 | Archive experiment prompt_packages to N00_genesis | N07 | 3.3 | 30 min | DONE |
| 4.3 | Update `spec_8f_decompose.md` status DRAFT -> STABLE | N07 | all | 5 min | DONE (already stable v2.0.0 as of 2026-04-28) |
| 4.4 | Update `kc_stress_test_decompose_results.md` to v3.0 | N04 | all | 1 hour | DONE (2026-04-29: v3.0.0, 78 runs, +qwen3/cex-student data) |

### Total Estimated Effort

| Wave | Duration | Parallelizable? | Status |
|------|----------|-----------------|--------|
| W0: Infra debt | 2.5 hours | complete | ALL DONE (0.8 SKIP: active worktree) |
| W1: Core pipeline | 6 hours | W1.1 first, then 1.2-1.3 parallel | ALL DONE |
| W2: Validation | 3 hours | All parallel (no deps) | ALL DONE |
| W3: Batch processor | 4.5 hours | 3.1 first, then 3.2-3.3 | 3.1 DONE, 3.2 SKIP, 3.3 DEFERRED |
| W4: Boot + cleanup | 3.5 hours | All parallel | 4.1-4.2 DONE, 4.3-4.4 DEFERRED |
| **TOTAL** | **~19.5 hours** | ~12 hours with max parallelism | Core complete, 3 items deferred |

## 7. Testing Plan

### 7.1 Unit Tests (per wave)

| Test | What | Pass Criteria |
|------|------|--------------|
| T-W1-1 | `python _tools/cex_8f_runner.py "create KC" --mode B --dry-run` | Outputs prompt_package to `.cex/runtime/packages/`, does not call LLM |
| T-W1-2 | `python _tools/cex_8f_runner.py "create KC" --mode B --execute --model ollama/llama3.1:8b` | Produces artifact at correct path, structural_score >= 7 |
| T-W1-3 | `python _tools/cex_8f_runner.py "create KC" --mode auto --execute --model claude-opus-4-6` | Auto-detects full_8f, runs monolithic (unchanged behavior) |
| T-W2-1 | `python _tools/cex_score.py --structural <committed_file>` | Returns 10/10 |
| T-W2-2 | `python _tools/cex_score.py --structural <uncommitted_file>` | Returns 9/10 (check 10 fails) |
| T-W2-3 | `python _tools/cex_doctor.py` with fake signal + missing deliverable | Returns FAIL (BLOCKING) |
| T-W3-1 | `python _tools/cex_batch_runner.py tasks.yaml --workers 3 --dry-run` | Shows 3 parallel workers, correct prompt_packages assigned |
| T-W3-2 | `python _tools/cex_batch_runner.py tasks.yaml --workers 2 --model ollama/llama3.1:8b` | 9 tasks, 2 concurrent, all complete |

### 7.2 Integration Test (end-to-end)

Reproduce STRESS_TEST_DECOMPOSE via production tools (not experiment scripts):

```bash
# Mode B via production pipeline
python _tools/cex_batch_runner.py \
  --tasks .cex/experiments/stress_decompose/prompt_packages/ \
  --workers 3 \
  --model ollama/llama3.1:8b \
  --mode B \
  --timeout 600

# Compare results to experiment baseline
python _tools/cex_score.py --structural --all N04_knowledge/P01_knowledge/kc_*_qwen_b.md
```

Pass criteria: scores within 1 point of experiment baseline per task.

### 7.3 Regression Test

After all waves, run existing monolithic pipeline to verify unchanged behavior:

```bash
python _tools/cex_8f_runner.py "create knowledge_card about git hooks" --execute --mode A
# Must: produce 10/10 artifact, same as before merge
```

## 8. Risk Registry

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| `cex_8f_runner.py` refactor breaks monolithic mode | MEDIUM | HIGH | Mode A is default; B is opt-in. Test A explicitly post-merge. |
| Parallel Ollama requests OOM on CPU | LOW | MEDIUM | Default workers=2 for Ollama CPU. Config per-runtime. |
| Boot script tier detection adds latency | LOW | LOW | Tier is static config read (YAML), not runtime probe. |
| qwen3 thinking mode consumes generation budget | HIGH | MEDIUM | Pass `think: false` in Ollama options for Mode B. Model should follow prompt, not reason. |
| Prompt package cache grows unbounded | LOW | LOW | `.cex/runtime/packages/` cleaned on `/consolidate`. TTL = 1 session. |
| Grid + batch concurrent git conflicts | MEDIUM | HIGH | Batch runner uses single commit at end, not per-task. Grid keeps existing lock retry. |
| `&&` in builder ISOs causes non-Claude CLIs to fail git | RESOLVED | HIGH | W0.5-0.6: 15 HIGH files fixed. Only SKIP (docs/Docker/JS) remain. |
| Phantom paths in boot scripts crash Codex startup | RESOLVED | MEDIUM | W0.7: 13 boot scripts fixed (12 codex/gemini + 1 shell). |

## 9. Success Criteria

| Metric | Current (experiment) | Target (production) |
|--------|---------------------|---------------------|
| Mode B dispatch | Manual shell scripts | `dispatch.sh --mode auto` auto-detects |
| Parallel tasks | Sequential only | 2-6 concurrent workers |
| Ollama usability | Experiment-only | First-class in grid dispatch |
| Gemini usability | Experiment-only | First-class in grid dispatch |
| Structural score checks | 8/10 | 10/10 (artifact_on_disk + git_committed) |
| Signal-without-deliverable | Undetected | BLOCKING gate |
| Prompt package format | Ad-hoc per experiment | Standardized kind with template |

## 10. Infrastructure Debt (Pre-Merge Cleanup)

Discovered during VERIFY_COMMIT_FIX. Must be resolved before or during Wave 1.

### 10.1 `&&` Contamination (PowerShell Incompatibility)

**Problem**: 267 occurrences of `&&` across 188 files. Bash `&&` is not valid in PowerShell 5.1. Any LLM reading these instructions and executing in PS context will crash.

| Priority | Category | Files | Status | Action |
|----------|----------|-------|--------|--------|
| FIXED | Boot scripts (`.ps1`) | 8 | Done (2026-04-28) | `&&` replaced with `;` |
| FIXED | Rules/commands/skills (`.md`) | 4 | Done (2026-04-28) | Split into separate commands |
| FIXED | Test scripts (`.sh`) | 2 | Done (2026-04-28) | Split in handoff text |
| HIGH | Builder ISOs (`bld_tools_*.md`, `bld_eval_*.md`) | ~15 | **VERIFIED** (2026-04-29) | Remaining `&&` are legitimate (template output, Docker RUN, bash docs) |
| HIGH | Pipeline/eval templates (`p12_pt_*.md`, `p07_*.md`) | ~8 | **VERIFIED** (2026-04-29) | All executable `&&` fixed in W0.5; remaining are in-template examples |
| MEDIUM | Runtime stale files (`.cex/runtime/tmp/`) | ~12 | **DONE** (2026-04-28) | Cleaned in W0.9 |
| LOW | KCs/docs describing bash (`kc_docker_*.md`, README) | ~25 | **SKIP** | Legitimate bash education, not LLM instructions |
| SKIP | Worktree copies (`.cex/worktrees/`) | ~94 | **SKIP** | Mirrors of main -- fix main, worktrees auto-sync |

**Sweep command** (for HIGH tier):
```bash
# Audit
grep -r "&&.*git commit" --include="*.md" . | grep -v worktrees | grep -v _done
# Fix pattern: split "git add X && git commit" into two lines
```

### 10.2 Phantom Path References (Files Referenced But Missing)

**Problem**: Boot scripts reference `.claude/rules/n0X-*.md` but only N07 has rules in `.claude/rules/`. N01-N06 rules live in `N0X_*/rules/`.

| File | Phantom Path | Actual Path | Status |
|------|-------------|-------------|--------|
| `boot/n03.ps1` | `.claude/rules/n03-8f-enforcement.md` | `N03_engineering/rules/n03-builder.md` | FIXED |
| `boot/n03_codex.ps1` | same | same | FIXED |
| `boot/n03_gemini.ps1` | same | same | FIXED |
| `boot/n0{1-6}*.ps1` (all) | `.claude/rules/n0X-*.md` (listed) | `N0X_*/rules/n0X-*.md` | **DONE** (2026-04-28) -- Fixed in W0.7 |

**Rule**: N07 rules go in `.claude/rules/` (auto-loaded by Claude Code). N01-N06 rules go in `N0X_*/rules/` (loaded by nucleus on boot). Boot scripts must reference the correct path.

### 10.3 Stale Worktree

`.cex/worktrees/wt_1777401952/` is a full repo copy from a prior experiment. Contains outdated versions of all files including unfixed `&&` references. Should be cleaned.

```bash
rm -rf .cex/worktrees/wt_1777401952/
```

## 11. Non-Goals (Explicitly Out of Scope)

| Not doing | Why | When instead |
|-----------|-----|-------------|
| Ollama fine-tuning (MISSION_OLLAMA_F6_FINETUNE) | Needs Unsloth Blackwell fix | After GPU driver support |
| Cross-provider LLM council (F7c) | Tool council sufficient for now (0 tokens) | When quality floor < 8.0 on cloud |
| New builder ISOs for prompt_package | Prompt packages are intermediate artifacts, not user-facing | If prompt packages become user-editable |
| Rewriting 604 agent definitions | Agents are F2 identity, orthogonal to pipeline routing | Never (unless agent format changes) |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_8f_decompose]] | upstream | 0.95 |
| [[kc_stress_test_decompose_results]] | evidence | 0.90 |
| [[8f-reasoning]] | upstream | 0.85 |
| [[n07-orchestrator]] | upstream | 0.80 |
| [[p12_pt_8f_decomposed]] | downstream | 0.60 |
| [[p06_if_prompt_package]] | downstream | 0.55 |
| [[p07_sr_structural_score_v2]] | downstream | 0.50 |
| [[p02_fc_cex_model_fallback]] | related | 0.35 |
| [[decision_record_runtime_coverage]] | sibling | 0.30 |
