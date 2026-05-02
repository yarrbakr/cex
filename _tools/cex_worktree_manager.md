---
id: cex_worktree_manager_md
kind: api_reference
pillar: P04
title: "API Reference -- cex_worktree_manager.py"
version: 1.0.0
related:
  - spec_n07_per_cell_worktrees
  - feedback_grid_git_race_and_dispatch_stub
tags: [tool, worktree, dispatch, n07, infrastructure]
---

# cex_worktree_manager.py -- per-cell git worktree lifecycle

Implements Wave 1 of `_docs/specs/spec_n07_per_cell_worktrees.md`. Gives every
cell of a grid dispatch its own physical git worktree (and therefore its own
`.git/index`), structurally eliminating the staged-file race documented in
`feedback_grid_git_race_and_dispatch_stub.md`.

## Boundary -- ALWAYS run from repo root

This tool refuses to operate from inside a worktree. Run from
`C:\Users\CEX\Documents\GitHub\cex` (or your equivalent main checkout). If
you call it from `.cex/worktrees/wt_n01/...` the tool exits with code 2.

## Conventions

| Item | Pattern |
|------|---------|
| Worktree path | `.cex/worktrees/wt_<nucleus>` |
| Branch name   | `worktree/wt_<nucleus>` |
| Parent dir    | gitignored (see `.gitignore` `.cex/worktrees/`) |

## Verbs

### create -- provision worktrees for a nucleus list

```bash
# Dry-run: print plan, do not touch git
python _tools/cex_worktree_manager.py create n01 n02 --dry-run

# Real create: one worktree per nucleus
python _tools/cex_worktree_manager.py create n01 n02 n03
# -> .cex/worktrees/wt_n01 on branch worktree/wt_n01
# -> .cex/worktrees/wt_n02 on branch worktree/wt_n02
# -> .cex/worktrees/wt_n03 on branch worktree/wt_n03
```

Idempotent: if a worktree path is already registered, it is reattached and
reported with status `exists`. If a branch already exists, the worktree is
created from that branch (no overwrite). Output is JSON suitable for piping.

### list -- inspect every per-cell worktree

```bash
python _tools/cex_worktree_manager.py list
```

Shows: `nucleus | branch | last_commit_sha | dirty | path`, plus the last
commit subject and any prunable marker. Only entries under
`.cex/worktrees/wt_*` are listed; ad hoc worktrees are filtered out.

### merge -- merge one worktree branch into main

```bash
python _tools/cex_worktree_manager.py merge n01
```

Runs `git checkout main && git merge worktree/wt_n01 --no-ff`. Exits 0 on
clean merge. On conflict, exits 2 and writes the conflicted file list to
stderr. The tool never auto-resolves -- N07 surfaces conflicts to the user.

### merge-all -- sequentially merge every worktree/wt_* branch

```bash
python _tools/cex_worktree_manager.py merge-all
```

Iterates over every `worktree/wt_*` branch and merges it into main one at a
time. Stops on the first conflict (does NOT keep going). Resume with
`merge-all` after fixing the conflict; already-merged branches become no-ops.

### cleanup -- remove one worktree + delete its branch

```bash
python _tools/cex_worktree_manager.py cleanup n01
```

Removes `.cex/worktrees/wt_n01` (with `--force`) and deletes the
`worktree/wt_n01` branch. Idempotent: missing worktree or missing branch is
not an error.

### cleanup-all -- remove every wt_* worktree and orphan branch

```bash
python _tools/cex_worktree_manager.py cleanup-all
```

Picks up both registered worktrees and orphan `worktree/wt_*` branches that
no longer have a worktree. Use after `merge-all` to leave a clean state.

## Per-verb help

Article CLI principles (`_docs/audit_cli_principles_v1.md` Sec 2.1):

```bash
python _tools/cex_worktree_manager.py create --help
python _tools/cex_worktree_manager.py merge-all --help
```

Each verb prints a one-paragraph rationale plus the parser usage block.

## Happy path -- merge-all + cleanup-all

```bash
# 1. Provision worktrees for the grid mission
python _tools/cex_worktree_manager.py create n01 n02 n03 n05 n06

# 2. (dispatch.sh grid -w now spawns 5 nuclei into the 5 worktrees)
#    Each nucleus commits inside its private worktree.

# 3. After all nuclei complete, consolidate:
python _tools/cex_worktree_manager.py merge-all
#    -> merges worktree/wt_n01 ... worktree/wt_n06 into main sequentially

# 4. Clean up
python _tools/cex_worktree_manager.py cleanup-all
#    -> removes 5 worktrees, deletes 5 branches

# 5. Verify
git worktree list   # expect just main
ls .cex/worktrees   # expect empty
```

## Failure mode -- merge conflict

```bash
python _tools/cex_worktree_manager.py merge n03
# [FAIL] merge conflict on worktree/wt_n03
#   conflicted files:
#     - N03_engineering/P05_output/some_shared.md
# Auto-merging N03_engineering/P05_output/some_shared.md
# CONFLICT (content): Merge conflict in N03_engineering/P05_output/some_shared.md
# Automatic merge failed; fix conflicts and then commit the result.
```

Exit code 2. Repo is left mid-merge (N07 must run `git status`, resolve, and
either `git commit` or `git merge --abort`). After resolution, re-run
`merge-all` to continue with the remaining branches.

## Subprocess discipline

Every `git` invocation goes through `_git()` which returns
`(returncode, stdout, stderr)` and never raises. Callers decide how to react.
This makes the tool safe to embed in `dispatch.sh` and other shell pipelines.

## Related artifacts

| Artifact | Relationship |
|----------|--------------|
| `_docs/specs/spec_n07_per_cell_worktrees.md` | source spec |
| `_spawn/dispatch.sh` (grid mode + `-w`) | caller |
| `feedback_grid_git_race_and_dispatch_stub.md` | problem this fixes |
