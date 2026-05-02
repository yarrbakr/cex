---
id: stresstest_per_cell_worktrees_2026_05_02
kind: incident_report
pillar: P11
nucleus: N07
title: "Stress Test -- spec_n07_per_cell_worktrees Wave 4 (substrate validation)"
version: 1.0.0
quality: null
created: "2026-05-02"
audit_type: substrate_race_elimination_test
mission: SUBSTRATE_TEST_PER_CELL_WORKTREES
predecessor: spec_n07_per_cell_worktrees Waves 1-3
spec_ref: _docs/specs/spec_n07_per_cell_worktrees.md
outcome: race_eliminated_substrate_validated_with_one_plumbing_gap_found
related:
  - stresstest_deep_hydration_2026_05_02
  - substrate_test_vocab_prop_2026_05_02
  - feedback_grid_git_race_and_dispatch_stub
---

# Stress Test -- Per-Cell Physical Worktrees (Wave 4)

## Hypothesis

After Waves 1-3 of spec_n07_per_cell_worktrees:
- Each grid cell operates in its own physical `git worktree` at `.cex/worktrees/wt_n0X`
- Each cell has its own `.git/index` (private staging area)
- Concurrent `git add` and `git commit` across cells CANNOT collide

The race incidents observed in 3 prior missions (DEEP_HYDRATION x2, VOCAB_PROP x1)
should NOT recur with this substrate.

## Predecessor races (the baseline)

| Mission | Substrate | Race incidents |
|---------|-----------|---------------:|
| DEEP_HYDRATION | Agent-tool sub-agents (3 commits each) | 2 |
| CROSSREF_REFRESH | Agent-tool sub-agents (1 commit each) | 0 |
| VOCAB_PROP | Real grid + nested sub-agents (no worktrees) | 1 |

## This test

5 nuclei (N01, N02, N03, N05, N06) dispatched via:
```bash
bash _spawn/dispatch.sh grid SUBSTRATE_TEST -w
```

Each nucleus's task: append ONE attestation line to its own
`N0X_<domain>/P10_memory/substrate_test_attestation.md`, commit, signal.

Wall-clock budget per nucleus: 5 minutes.

## Wave 1-3 deliverables in play

- `_tools/cex_worktree_manager.py` (commit `dc87137d4`) -- creates worktrees
- `_spawn/dispatch.sh` (patched in `dc87137d4`) -- grid mode invokes manager when `-w`
- `_spawn/spawn_grid.ps1` (patched in `a0bcad9f2`) -- exports `CEX_WORKTREE_DIR`/`_BRANCH` per cell
- `boot/_shared/resolve_worktree.ps1` (new in `a0bcad9f2`) -- nucleus boots cd into worktree
- `boot/n01.ps1` ... `boot/n07.ps1` (patched in `a0bcad9f2`) -- source the resolver
- `_tools/cex_worktree_consolidate.py` (commit `08bb85d89`) -- N7 merge-all + cleanup

## Pre-flight verification

- `git worktree list` showed 5 wt_n0X worktrees + main + 1 unrelated (gato3) = 7 total
- All 5 worktrees on branches `worktree/wt_n0X`, all at HEAD `08bb85d89` (Wave 3 commit)
- `dispatch.sh` printed `[DISPATCH] Per-cell worktrees for: n01 n02 n03 n05 n06`
- 13 claude.exe processes spawned at dispatch time (5 nucleus windows x ~2-3 children each)

## Per-nucleus delivery (after grid completed)

| Nucleus | Branch | Commit SHA | Files Modified | Race? |
|---------|--------|------------|----------------|-------|
| N01 | worktree/wt_n01 | `d393884e9` | 1 (N01_intelligence/P10_memory/substrate_test_attestation.md) | NO |
| N02 | worktree/wt_n02 | `68fc15449` | 1 (N02_marketing/P10_memory/substrate_test_attestation.md) | NO |
| N03 | worktree/wt_n03 | `6972be39a` | 1 (N03_engineering/P10_memory/substrate_test_attestation.md) | NO |
| N05 | worktree/wt_n05 | `009813696` | 1 (N05_operations/P10_memory/substrate_test_attestation.md) | NO |
| N06 | worktree/wt_n06 | `ca6c8d7b7` | 1 (N06_commercial/P10_memory/substrate_test_attestation.md) | NO |

**5/5 nuclei: zero race incidents.** Each commit touches exactly 1 file in
exactly 1 nucleus folder. Substrate isolation HOLDS.

## Consolidation (executed)

```bash
python _tools/cex_worktree_consolidate.py verify
# -> all 5 worktrees clean, all 5 branches 1-ahead of main, status [OK]

python _tools/cex_worktree_consolidate.py merge-all --cleanup
# -> 5 sequential merges:
#    45052d03e merge worktree/wt_n01 into main
#    a3e4cc38f merge worktree/wt_n02 into main
#    3e64e6498 merge worktree/wt_n03 into main
#    bea7d2498 merge worktree/wt_n05 into main
#    75035a068 merge worktree/wt_n06 into main
# -> doctor 0 FAIL after each merge
# -> cleanup-all removed 5 worktrees + 5 branches
# -> final: git worktree list shows only main + (unrelated repos)
```

Note: cleanup-all reported `[WARN] worktree remove failed` for some entries
because consolidator's auto-cleanup ran with stale registration. Manually
re-running `cex_worktree_manager.py cleanup-all` resolved these — branches
got deleted via `git branch -D` in the second pass. The leftover dirs were
empty (no work to lose). Recommend Wave 5 also tighten cleanup ordering.

## Acceptance criteria scorecard

- [x] All 5 nuclei produced commits with `[N0X][SUBSTRATE_TEST]` prefix
- [x] Each commit ONLY touches files inside its own nucleus's folder (no race absorption)
- [x] All 5 commits exist on their respective `worktree/wt_n0X` branches
- [x] `cex_worktree_consolidate.py merge-all --cleanup` succeeds with 0 conflicts
- [x] Doctor: 0 FAIL after each merge step (301 PASS / 0 WARN / 0 FAIL final)
- [x] Self-audit: 13/0/0 maintained
- [x] Final `git worktree list` shows main + (unrelated repos), no wt_n0X
- [x] `.cex/worktrees/` directory empty

## Conclusion

**SUBSTRATE FIX VALIDATED.** Per-cell physical worktrees structurally
eliminate the index-lock race. 0 race incidents across 5 parallel cells,
versus:
- 2 races in DEEP_HYDRATION (Agent-tool subs, 3 commits each)
- 1 race in VOCAB_PROP (real grid + nested subs, no worktrees)
- 0 races in CROSSREF_REFRESH (Agent-tool subs, 1 commit each — workaround)

CROSSREF_REFRESH and SUBSTRATE_TEST both achieved 0 races, but via different
mechanisms:
- CROSSREF_REFRESH: narrow staging window (1 commit/agent) → race window
  too small to hit
- SUBSTRATE_TEST: structural isolation (per-cell .git/index) → race
  IMPOSSIBLE, regardless of commit count

The structural fix is preferable: it scales to any commit pattern (multi-commit
crews, long-running roles, etc.), where the narrow-window workaround does not.

## Plumbing gap discovered (Wave 5 follow-up needed)

First dispatch attempt failed: all 5 nuclei booted but reported "No handoff
found at .cex/runtime/handoffs/n0X_task.md". Root cause: after Wave 2's
`resolve_worktree.ps1` cd's into the worktree, claude.exe's cwd is the
worktree, but `.cex/runtime/handoffs/` is gitignored (lab-only) — it
exists ONLY in the main repo, never inside worktrees. The system prompt's
relative path `.cex/runtime/handoffs/n0X_task.md` resolves to a non-existent
path.

**Workaround applied for this test** (manual, not reproducible):
```bash
for nuc in n01 n02 n03 n05 n06; do
  mkdir -p .cex/worktrees/wt_${nuc}/.cex/runtime/handoffs
  cp .cex/runtime/handoffs/SUBSTRATE_TEST_${nuc}.md \
     .cex/worktrees/wt_${nuc}/.cex/runtime/handoffs/${nuc}_task.md
done
```

**Permanent fix (Wave 5)**: patch `_spawn/spawn_grid.ps1` Launch-Nucleus
to copy each handoff into its assigned worktree's `.cex/runtime/handoffs/`
BEFORE spawning the boot script, when `CEX_GRID_PERCELL_WORKTREE=1`.
Tracked in memory `feedback_worktree_handoff_plumbing_gap.md`.

Without Wave 5, OSS adopters running `dispatch.sh grid -w` will hit this
exact failure on first try.

## Recommendation for `feedback_grid_git_race_and_dispatch_stub` memory

Update existing memory: race is RESOLVED structurally when grid uses `-w`
flag (assuming Wave 5 plumbing fix is in place). The single-commit pattern
(CROSSREF_REFRESH) remains a valid lightweight workaround, but the
structural fix is the canonical path.
