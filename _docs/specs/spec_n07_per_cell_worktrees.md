---
id: spec_n07_per_cell_worktrees
kind: constraint_spec
pillar: P06
title: "Spec -- Per-cell physical worktrees for grid dispatch"
version: 1.0.0
created: "2026-05-02"
author: n07_orchestrator
domain: orchestration_infrastructure
quality_target: 9.0
status: SPEC
scope: n07
depends_on: null
tags: [spec, n07, dispatch, worktree, grid, race_condition, infrastructure]
tldr: "Patch dispatch.sh -w to create one git worktree PER cell (not one shared). Eliminates index-lock race observed across 3 parallel missions today."
density_score: 0.95
related:
  - stresstest_deep_hydration_2026_05_02
  - substrate_test_vocab_prop_2026_05_02
  - feedback_grid_git_race_and_dispatch_stub
---

# Spec -- Per-cell physical worktrees for grid dispatch

## Problem (why)

Three missions on 2026-05-02 confirmed the same root cause for grid races:

| Mission | Substrate | Races |
|---------|-----------|------:|
| MISSION_DEEP_HYDRATION_GRID_OF_CREWS | Agent-tool sub-agents (3 commits each) | 2 |
| MISSION_NUCLEUS_CROSSREF_REFRESH | Agent-tool sub-agents (1 commit each) | 0 |
| MISSION_VOCAB_PROPAGATION | Real `dispatch.sh grid` + nested sub-agents | 1 |

**Root cause**: `.git/index` is per-repository, not per-process. When two
agents stage files concurrently, the next `git commit` claims the WHOLE
staged set under one nucleus's commit message. Verified by reading
`_spawn/dispatch.sh` lines 64-71: the `-w` flag creates ONE shared worktree,
not per-cell isolation, despite the inline help suggesting otherwise.

The single-commit pattern (CROSSREF_REFRESH) narrows the race window to
~milliseconds and reached 0 races in 5/5 cells -- but is fragile (any
mission with multi-step crews reintroduces the wider window).

## Vision (what)

Patch `_spawn/dispatch.sh` and the spawn pipeline so `bash _spawn/dispatch.sh
grid <MISSION> -w` creates **one git worktree per cell** (one per matching
handoff), each on its own branch (`worktree/wt_n0X`), each with its own
`.git/index`. Each nucleus operates in its private worktree. N7 merges all
branches at consolidation.

After patch, the race surface is bounded by `git merge` semantics, not by
concurrent index access. Concurrent `git add` + `git commit` inside separate
worktrees cannot collide -- each has a private index file.

## Decisions (implicit, accepted by user via session conversation)

- **DP 1**: race fix = per-cell physical worktrees (vs single-commit
  pattern as workaround). Single-commit reduces but does not eliminate the
  race; only worktrees structurally eliminate it.
- **DP 2**: branch naming convention = `worktree/wt_n0X` (matches existing
  convention used by `dispatch.sh -w` for solo dispatch).
- **DP 3**: merge strategy at consolidation = sequential (N7 merges
  `worktree/wt_n01`, then `wt_n02`, ..., one at a time). Avoids merge-of-merge
  complexity. Conflicts handled per-nucleus (mostly impossible since each
  nucleus stays in its own folder).
- **DP 4**: cleanup policy = N7 removes worktrees after successful merge.
  Keep `.cex/worktrees/` as the parent dir, gitignored.
- **DP 5**: backwards compatibility = existing `dispatch.sh solo n0X -w`
  behavior unchanged (already per-spawn worktree). Only `dispatch.sh grid -w`
  changes meaning.

## Artifacts

### Wave 1: Foundation -- worktree manager tool (4 artifacts)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| CREATE | `_tools/cex_worktree_manager.py` | cli_tool | 6KB | create / list / merge / cleanup commands; bash-callable |
| CREATE | `_tools/cex_worktree_manager.md` | api_reference | 3KB | Verb help + examples per article-aligned CLI principles |
| MIGRATE | `_spawn/dispatch.sh` (lines 46-71) | -- | +30 lines | Patch grid mode to call worktree_manager.py per handoff |
| CREATE | `.cex/worktrees/.gitkeep` | -- | 0KB | Reserve dir, ensure gitignored via .gitignore patch |

### Wave 2: Spawn pipeline integration (3 artifacts)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| REWRITE | `_spawn/spawn_grid.ps1` (Launch-Nucleus fn) | -- | +25 lines | Per-cell pass `-WorktreeDir .cex/worktrees/wt_n0X` to each boot |
| REWRITE | `boot/_shared/resolve_worktree.ps1` | -- | 2KB | NEW shared helper -- nucleus boots cd into worktree before claude.exe |
| REWRITE | `boot/n01.ps1` ... `boot/n07.ps1` | -- | +5 lines each | Source resolve_worktree.ps1 at top |

### Wave 3: N7 consolidate workflow (2 artifacts)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| REWRITE | `.claude/rules/n07-orchestrator.md` (Consolidate section) | rule | +40 lines | Add Step 4b: merge worktrees sequentially after grid completes |
| CREATE | `_tools/cex_worktree_consolidate.py` | cli_tool | 4KB | Helper: merge all `worktree/wt_n0X` branches, handle conflicts, cleanup worktrees |

### Wave 4: Validation (3 artifacts)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| CREATE | `.cex/runtime/handoffs/SMOKE_WORKTREE_n01.md` ... `SMOKE_WORKTREE_n05.md` | -- | 1KB each | 5 lab-only handoffs for substrate validation |
| CREATE | `_docs/audits/stresstest_per_cell_worktrees_<date>.md` | incident_report | 5KB | Re-run a parallel mission with the patched substrate; expect 0 races |
| MIGRATE | `MEMORY.md` + `feedback_grid_git_race_and_dispatch_stub.md` | -- | -- | Update memory: race fix landed, new pattern is per-cell worktrees |

### Wave 5: Handoff plumbing fix (1 artifact, validated 2026-05-02)

Wave 4 surfaced a plumbing gap: `boot/_shared/resolve_worktree.ps1` cd's into
the worktree before `claude.exe` starts, but `.cex/runtime/handoffs/` is
gitignored (lab-only state) -- it exists ONLY in the main repo, never inside
worktrees. The system prompt's relative path
`.cex/runtime/handoffs/n0X_task.md` resolves to a non-existent path, so all 5
nuclei booted but reported "No handoff found". Manual `cp` into each
worktree was used as a one-off workaround for the smoke test.

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| PATCH | `_spawn/spawn_grid.ps1` (Launch-Nucleus fn) | -- | +18 lines | After per-cell worktree env-var wiring, mirror the handoff into `.cex/worktrees/wt_n0X/.cex/runtime/handoffs/n0X_task${suffix}.md`. Guarded by `CEX_GRID_PERCELL_WORKTREE=1` + `CEX_WORKTREE_DIR` set. NTFS-flush after copy (matches existing pattern). Idempotent dir creation. |

**Validated**: WAVE5_TEST mission (2 cells, n01 + n02) on 2026-05-02 -- both
worktree handoff mirrors confirmed at the expected paths within ~10s of
dispatch. Closes the OSS adopter trap: anyone running
`bash _spawn/dispatch.sh grid <MISSION> -w` after Wave 5 lands gets a
working end-to-end pipeline on first try.

**Total artifacts**: 13 (4 new code/tool, 5 patches, 1 helper, 5 lab handoffs not committed, 2 audit/docs)

## Wave dependencies

```
Wave 1 (foundation)
    | provides cex_worktree_manager.py
    v
Wave 2 (spawn pipeline)
    | requires Wave 1 to create worktrees, depends on resolve_worktree.ps1
    v
Wave 3 (consolidate)
    | requires Wave 2 (grid produces branches), provides merge tooling
    v
Wave 4 (validation)
    | requires Waves 1-3; surfaces plumbing gap (handoff invisible in worktree)
    v
Wave 5 (handoff plumbing fix)
    | patch spawn_grid.ps1 to mirror handoff into worktree before spawn
    v
DONE
```

## Implementation details (key contracts)

### `cex_worktree_manager.py` interface

```bash
python _tools/cex_worktree_manager.py create n01 n02 n03 n05 n06
# -> creates 5 worktrees:
#    .cex/worktrees/wt_n01 (branch worktree/wt_n01)
#    .cex/worktrees/wt_n02 (branch worktree/wt_n02)
#    ... etc.

python _tools/cex_worktree_manager.py list
# -> tabular output: nucleus | branch | path | last_commit | status

python _tools/cex_worktree_manager.py merge n01
# -> git checkout main; git merge worktree/wt_n01 --no-ff; emit conflict report

python _tools/cex_worktree_manager.py cleanup n01
# -> git worktree remove .cex/worktrees/wt_n01; git branch -D worktree/wt_n01

python _tools/cex_worktree_manager.py merge-all
# -> sequential merge of all worktree/wt_* branches into main, with cleanup
```

### Patched `dispatch.sh` grid mode (semantics)

```bash
bash _spawn/dispatch.sh grid MISSION_NAME -w
# Behavior:
#   1. Find handoffs matching .cex/runtime/handoffs/MISSION_NAME_*.md
#   2. Extract nucleus list from filenames (e.g., n01, n02, n03, n05, n06)
#   3. Call: python _tools/cex_worktree_manager.py create <nucleus_list>
#   4. Call spawn_grid.ps1 with per-cell CEX_WORKTREE_DIR pass-through
#   5. Each boot script cd's into its assigned worktree before claude.exe starts
#   6. Each nucleus operates on its private .git/index
```

### Boot script change (shared helper)

```powershell
# boot/_shared/resolve_worktree.ps1 (NEW)
if ($env:CEX_WORKTREE_DIR -and (Test-Path $env:CEX_WORKTREE_DIR)) {
    Set-Location $env:CEX_WORKTREE_DIR
    Write-Output "[BOOT] Operating in worktree: $env:CEX_WORKTREE_DIR (branch: $env:CEX_WORKTREE_BRANCH)"
} else {
    Write-Output "[BOOT] No worktree assigned -- operating on main repo (legacy mode)"
}
```

### N7 consolidate flow update

```bash
# .claude/rules/n07-orchestrator.md -- new Step 4b:

## Consolidate Protocol (with worktrees)

1. DETECT: Check git log + signals + process alive (existing)
2. VERIFY: cex_doctor.py (existing)
3. STOP: dispatch.sh stop (existing)
4a. COMMIT (if Gemini): existing
4b. MERGE WORKTREES (NEW):
    - python _tools/cex_worktree_consolidate.py merge-all
    - Verify cex_doctor.py 0 FAIL on main after each merge
    - On conflict: pause + report to user (rare since each nucleus stays in its folder)
5. REPORT: existing consolidation summary
```

## Acceptance criteria

### Wave 1 (foundation)

- [ ] `cex_worktree_manager.py create` succeeds for any subset of N01-N07
- [ ] `cex_worktree_manager.py list` shows correct branch + path + commit per cell
- [ ] `cex_worktree_manager.py cleanup` removes worktree + branch cleanly
- [ ] `dispatch.sh grid <MISSION> -w` creates N worktrees (one per matching handoff)
- [ ] `.gitignore` includes `.cex/worktrees/` (worktrees stay lab-only)

### Wave 2 (spawn pipeline)

- [ ] Each spawned nucleus boots inside its own worktree (verified via `(Get-Location).Path` in boot)
- [ ] `git status` inside a nucleus shows ONLY that nucleus's modifications (no cross-pollution)
- [ ] Backward compat: `dispatch.sh grid <MISSION>` (without `-w`) behaves as today (single shared tree)

### Wave 3 (consolidate)

- [ ] `cex_worktree_consolidate.py merge-all` merges every worktree branch into main sequentially
- [ ] `cex_doctor.py` is 0 FAIL after each merge step
- [ ] Conflicts (rare) surface to user with file-level diff before any auto-resolve
- [ ] After successful merge-all, `.cex/worktrees/` is empty (cleanup ran)

### Wave 4 (validation)

- [ ] Smoke test (5-nucleus parallel work) shows **0 race incidents**
- [ ] All 5 nuclei produce commits with their `[N0X][...]` prefix (no absorbed commits)
- [ ] `dispatch.sh status` shows 0 "Signal-without-deliverable" warnings
- [ ] Stress test report committed; outcome `confirmed_race_eliminated_via_worktrees`

### Quality

- [ ] All `.py` and `.ps1` files: ASCII-only per `.claude/rules/ascii-code-rule.md`
- [ ] `cex_doctor.py`: 301+ PASS, 0 FAIL throughout
- [ ] `cex_n07_self_audit.py`: 13/0/0 maintained
- [ ] OSS audit: 0 BLOCKER

## Risks + mitigations

| Risk | Severity | Mitigation |
|------|----------|------------|
| Worktree creation fails on Windows path issues | MEDIUM | Use forward-slash paths only; test on this host first |
| Symlinks/junctions inside worktree confuse Claude tools | MEDIUM | `.cex/worktrees/` is a real dir, not symlinked; tools resolve paths via `pathlib.Path.resolve()` |
| Merge conflicts at consolidation | LOW | Each nucleus stays in its own `N0X_*/` folder; conflicts impossible if folder discipline holds |
| Disk usage grows with worktrees | LOW | Worktrees are ~1MB each (mostly hardlinked); cleanup removes them post-merge |
| Boot script fails to cd into worktree | HIGH | resolve_worktree.ps1 has fallback: if CEX_WORKTREE_DIR unset, operates on main (legacy behavior) |
| User runs grid -w during active uncommitted work | MEDIUM | dispatch.sh checks `git status` before creating worktrees; aborts if dirty |

## Cost estimate

- N07 (Opus 4.7) authoring: ~80k input + 50k output = ~$5
- N03 (Sonnet) implementing Wave 1-3 patches: ~120k tokens = ~$3
- Smoke test (Wave 4) re-runs a small parallel mission: ~200k tokens = ~$3
- **Total**: ~$11 for full mission

## Done When

- [ ] All 4 waves complete
- [ ] Smoke test confirms 0 races on 5-cell parallel work
- [ ] Memory updated: `feedback_grid_git_race_and_dispatch_stub.md` notes the fix
- [ ] Stress test committed under `_docs/audits/`
- [ ] Pushed to `public/main` (delta 0)
- [ ] N07's autonomous lifecycle loop documented to use the new consolidate flow
- [ ] Old `dispatch.sh -w` (single-shared-worktree) deprecation notice in inline help

## Next step

Type `/grid` to dispatch Wave 1.

If you want to refine any decision (DP 1-5) before execution, say so and I'll
update this spec without proceeding.
