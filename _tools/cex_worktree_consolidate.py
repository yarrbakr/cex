#!/usr/bin/env python3
# -*- coding: ascii -*-
"""cex_worktree_consolidate.py -- N7 post-grid consolidation flow.

Higher-level wrapper around cex_worktree_manager.py for the N7 consolidate
step. Implements DP 3 (sequential merge order) and DP 4 (cleanup policy)
from spec_n07_per_cell_worktrees.md.

Verbs:
  verify     Pre-merge sanity check: dirty worktrees? branches ahead of main?
             orphan branch / orphan dir mismatch? Exit 0 if clean, 2 if not.
  dry-run    Show which worktree/wt_* branches would merge, in what order,
             with a per-branch 3-way diff preview. No git mutation.
  merge-all  Sequential merge into main, alphabetical (deterministic).
             After every merge step, runs cex_doctor.py; on FAIL the merge
             is auto-reverted (git reset --hard HEAD~1) and we stop.
             With --cleanup, runs cex_worktree_manager.py cleanup-all on
             success.

Inventive Pride applied via:
  - doctor-gated merge loop (auto-revert on regression)
  - deterministic alphabetical merge order
  - refuse-to-run safety on dirty main
  - surfaced-conflict-no-auto-resolve
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKTREE_PARENT = ROOT / ".cex" / "worktrees"
BRANCH_PREFIX = "worktree/"
WT_PREFIX = "wt_"
DOCTOR_TOOL = ROOT / "_tools" / "cex_doctor.py"
MANAGER_TOOL = ROOT / "_tools" / "cex_worktree_manager.py"


# ----------------------- subprocess wrappers -----------------------

def _git(args, cwd=None):
    """Run a git command. Returns (rc, stdout, stderr). Never raises."""
    cmd = ["git"] + list(args)
    proc = subprocess.run(
        cmd,
        cwd=str(cwd or ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return (proc.returncode, proc.stdout.strip(), proc.stderr.strip())


def _python(args):
    """Run python <args>. Returns (rc, stdout, stderr)."""
    cmd = [sys.executable] + list(args)
    proc = subprocess.run(
        cmd,
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return (proc.returncode, proc.stdout.strip(), proc.stderr.strip())


# ----------------------- guard rails -----------------------

def _ensure_repo_root():
    rc, out, _ = _git(["rev-parse", "--show-toplevel"])
    if rc != 0:
        print("[FAIL] Not inside a git repository", file=sys.stderr)
        sys.exit(2)
    toplevel = Path(out).resolve()
    if toplevel != ROOT.resolve():
        print(
            "[FAIL] cex_worktree_consolidate must be invoked from repo root\n"
            f"       expected: {ROOT.resolve()}\n"
            f"       got:      {toplevel}",
            file=sys.stderr,
        )
        sys.exit(2)


def _current_branch(cwd=None):
    rc, out, _ = _git(["rev-parse", "--abbrev-ref", "HEAD"], cwd=cwd)
    return out if rc == 0 else ""


def _ensure_main_clean():
    """Refuse to run if main has uncommitted changes to tracked files.

    Untracked files (status code ?? in porcelain) are tolerated: git merge
    does not touch them, and downstream consolidate flows often leave
    work-in-progress files that are not part of the merge surface. We only
    block on modified / staged tracked files (M, A, D, R, U, etc.) which
    could conflict with the merge.
    """
    branch = _current_branch()
    if branch != "main":
        print(
            f"[FAIL] not on main (current: {branch})\n"
            "       check out main and commit/stash any local work first",
            file=sys.stderr,
        )
        sys.exit(2)
    rc, out, _ = _git(["status", "--porcelain"])
    if rc == 0 and out:
        # Filter out untracked entries (lines starting with '??').
        dirty_tracked = [
            line for line in out.splitlines()
            if not line.startswith("??")
        ]
        if dirty_tracked:
            print(
                "[FAIL] main has uncommitted changes to tracked files\n"
                "       commit or stash before running consolidate "
                "(untracked files are tolerated)",
                file=sys.stderr,
            )
            for line in dirty_tracked[:10]:
                print(f"       {line}", file=sys.stderr)
            sys.exit(2)


# ----------------------- discovery -----------------------

def _list_worktree_branches():
    """Return alphabetical list of (branch, nucleus) for every worktree/wt_*."""
    rc, out, _ = _git([
        "for-each-ref",
        "--format=%(refname:short)",
        "refs/heads/" + BRANCH_PREFIX,
    ])
    if rc != 0 or not out:
        return []
    pairs = []
    for line in out.splitlines():
        b = line.strip()
        if b.startswith(BRANCH_PREFIX + WT_PREFIX):
            nucleus = b[len(BRANCH_PREFIX + WT_PREFIX):]
            pairs.append((b, nucleus))
    pairs.sort(key=lambda x: x[0])
    return pairs


def _list_worktree_paths():
    """Parse `git worktree list --porcelain` -> list of dicts."""
    rc, out, _ = _git(["worktree", "list", "--porcelain"])
    if rc != 0:
        return []
    entries = []
    cur = {}
    for line in out.splitlines():
        if not line:
            if cur:
                entries.append(cur)
                cur = {}
            continue
        if line.startswith("worktree "):
            if cur:
                entries.append(cur)
            cur = {"worktree": line[len("worktree "):]}
        elif line.startswith("HEAD "):
            cur["head"] = line[len("HEAD "):]
        elif line.startswith("branch "):
            cur["branch"] = line[len("branch "):].replace("refs/heads/", "")
    if cur:
        entries.append(cur)
    return entries


def _ahead_count(branch):
    """How many commits 'branch' has ahead of main."""
    rc, out, _ = _git(["rev-list", "--count", f"main..{branch}"])
    if rc != 0:
        return 0
    try:
        return int(out)
    except ValueError:
        return 0


def _is_dirty(path):
    rc, out, _ = _git(["status", "--porcelain"], cwd=path)
    return bool(out) if rc == 0 else False


# ----------------------- verbs -----------------------

def cmd_verify(_args):
    _ensure_repo_root()
    branches = _list_worktree_branches()
    wt_paths = _list_worktree_paths()

    if not branches and not any(
        e.get("branch", "").startswith(BRANCH_PREFIX) for e in wt_paths
    ):
        print("[OK] no worktrees registered, nothing to consolidate")
        return 0

    issues = []
    rows = []

    # Map nucleus -> path (from worktree list)
    path_by_nucleus = {}
    for e in wt_paths:
        wt = e.get("worktree", "")
        if not wt:
            continue
        try:
            rel = Path(wt).resolve().relative_to(WORKTREE_PARENT.resolve())
        except (ValueError, OSError):
            continue
        if rel.parts and rel.parts[0].startswith(WT_PREFIX):
            n = rel.parts[0][len(WT_PREFIX):]
            path_by_nucleus[n] = wt

    branch_nuclei = {n for _, n in branches}
    path_nuclei = set(path_by_nucleus)

    # Orphan checks
    branch_only = sorted(branch_nuclei - path_nuclei)
    path_only = sorted(path_nuclei - branch_nuclei)

    for b, n in branches:
        ahead = _ahead_count(b)
        wt_path = path_by_nucleus.get(n)
        dirty = _is_dirty(wt_path) if wt_path and Path(wt_path).exists() else False
        status = "ok"
        if dirty:
            status = "dirty"
            issues.append(f"{n}: worktree has uncommitted changes ({wt_path})")
        if ahead == 0:
            status = "empty" if status == "ok" else status + ",empty"
        if not wt_path:
            status = "orphan_branch" if status == "ok" else status + ",orphan_branch"
            issues.append(f"{n}: branch {b} has no worktree dir (orphan branch)")
        rows.append({
            "nucleus": n,
            "branch": b,
            "ahead": ahead,
            "dirty": dirty,
            "wt_path": wt_path or "",
            "status": status,
        })

    for n in path_only:
        wt_path = path_by_nucleus[n]
        rows.append({
            "nucleus": n,
            "branch": "(none)",
            "ahead": 0,
            "dirty": _is_dirty(wt_path) if Path(wt_path).exists() else False,
            "wt_path": wt_path,
            "status": "orphan_worktree",
        })
        issues.append(f"{n}: worktree {wt_path} exists but no branch (orphan worktree)")

    print(f"{'nucleus':8s}  {'branch':28s}  {'ahead':5s}  {'dirty':6s}  status")
    print("-" * 80)
    for r in rows:
        ahead_s = str(r["ahead"])
        dirty_s = "yes" if r["dirty"] else "no"
        print(
            f"{r['nucleus']:8s}  {r['branch']:28s}  {ahead_s:>5s}  "
            f"{dirty_s:6s}  {r['status']}"
        )

    if issues:
        print("\n[FAIL] verify found issues:")
        for msg in issues:
            print(f"  - {msg}")
        print("\nResolve the above before running merge-all.")
        return 2

    print("\n[OK] all worktrees verified clean and ready to merge")
    return 0


def cmd_dry_run(_args):
    _ensure_repo_root()
    branches = _list_worktree_branches()
    if not branches:
        print("[OK] no worktree/* branches found, nothing would merge")
        return 0

    print(f"[DRY-RUN] sequential merge plan ({len(branches)} branch(es))")
    print("-" * 80)
    for i, (branch, nucleus) in enumerate(branches, 1):
        ahead = _ahead_count(branch)
        if ahead == 0:
            print(f"  {i}. {branch:30s}  (empty -- would skip)")
            continue
        print(f"  {i}. {branch:30s}  ({ahead} commit(s) ahead of main)")
        # 3-way diff preview: file list only.
        rc, out, _ = _git([
            "diff", "--name-status", f"main...{branch}",
        ])
        if rc == 0 and out:
            for line in out.splitlines()[:10]:
                print(f"       {line}")
            extra = len(out.splitlines()) - 10
            if extra > 0:
                print(f"       ... ({extra} more file(s))")
        else:
            print("       (no diff content)")
        print()
    print("[OK] dry-run complete (no git mutation performed)")
    return 0


def _run_doctor():
    """Run cex_doctor.py and return (rc, fail_count). FAIL if rc != 0."""
    rc, out, err = _python([str(DOCTOR_TOOL)])
    return rc, out, err


def _merge_one(branch, nucleus, json_mode=False):
    """Merge one branch. Returns dict with status."""
    result = {
        "branch": branch,
        "nucleus": nucleus,
        "status": "pending",
    }
    ahead = _ahead_count(branch)
    if ahead == 0:
        result["status"] = "skipped_empty"
        if not json_mode:
            print(f"  [SKIP] {branch} has 0 commits ahead of main")
        return result, 0

    # Capture HEAD before merge so we can revert cleanly.
    rc, head_before, _ = _git(["rev-parse", "HEAD"])
    if rc != 0:
        result["status"] = "fail_head_lookup"
        result["error"] = "could not resolve HEAD before merge"
        return result, 2
    result["head_before"] = head_before

    if not json_mode:
        print(f"  -> merging {branch} into main (no-ff) ...")

    rc, out, err = _git([
        "merge", branch, "--no-ff",
        "-m", f"merge {branch} into main",
    ])
    combined = (out + "\n" + err).strip()

    if rc != 0:
        # Conflict path
        rc2, conflicted, _ = _git(["diff", "--name-only", "--diff-filter=U"])
        files = conflicted.splitlines() if rc2 == 0 else []
        result["status"] = "conflict"
        result["conflicted_files"] = files
        result["git_output"] = combined
        if not json_mode:
            print(f"  [FAIL] merge conflict on {branch}", file=sys.stderr)
            if files:
                print("    conflicted files:", file=sys.stderr)
                for f in files:
                    print(f"      - {f}", file=sys.stderr)
            if combined:
                print(combined, file=sys.stderr)
            print("  no auto-resolve performed; resolve manually then re-run", file=sys.stderr)
        # Abort the in-progress merge so main is left clean.
        _git(["merge", "--abort"])
        return result, 2

    if not json_mode:
        print(f"  [OK] merge succeeded ({branch})")

    # Doctor gate after merge
    if not json_mode:
        print("  -> running cex_doctor.py ...")
    drc, dout, derr = _run_doctor()
    if drc != 0:
        # AUTO-REVERT: roll back to head_before
        result["status"] = "doctor_fail_reverted"
        result["doctor_rc"] = drc
        result["doctor_tail"] = (dout + "\n" + derr).strip().splitlines()[-20:]
        if not json_mode:
            print(
                f"  [FAIL] cex_doctor.py exit={drc} after merging {branch}",
                file=sys.stderr,
            )
            print("  reverting to pre-merge HEAD ...", file=sys.stderr)
        rrc, _, rerr = _git(["reset", "--hard", head_before])
        if rrc != 0:
            result["revert_status"] = "fail"
            result["revert_error"] = rerr
            if not json_mode:
                print(
                    f"  [FAIL] revert failed: {rerr} (manual intervention required)",
                    file=sys.stderr,
                )
        else:
            result["revert_status"] = "ok"
            if not json_mode:
                print(f"  [OK] reverted to {head_before[:10]}", file=sys.stderr)
        return result, 2

    result["status"] = "merged"
    result["doctor_rc"] = 0
    if not json_mode:
        print(f"  [OK] doctor 0 FAIL after merging {branch}")
    return result, 0


def cmd_merge_all(args):
    _ensure_repo_root()
    _ensure_main_clean()

    branches = _list_worktree_branches()
    json_mode = args.json
    started = datetime.now(timezone.utc)

    if not branches:
        msg = "no worktree/wt_* branches to merge"
        if json_mode:
            print(json.dumps({"status": "noop", "message": msg}, indent=2))
        else:
            print(f"[OK] {msg}")
        return 0

    if not json_mode:
        print(f"[STEP 1] verify: {len(branches)} branch(es) queued")
        for b, _ in branches:
            print(f"         - {b}  (ahead: {_ahead_count(b)})")
        print()
        print("[STEP 2] sequential merge with doctor 0 FAIL gate")

    results = []
    merged = 0
    skipped = 0
    conflicts = 0

    for i, (branch, nucleus) in enumerate(branches, 1):
        if not json_mode:
            print(f"\n--- ({i}/{len(branches)}) {branch} ---")
        result, rc = _merge_one(branch, nucleus, json_mode=json_mode)
        results.append(result)
        if rc != 0:
            if result["status"] == "conflict":
                conflicts += 1
            if not json_mode:
                print(
                    f"\n[STOP] aborted at {branch} ({result['status']})",
                    file=sys.stderr,
                )
            if json_mode:
                print(json.dumps({
                    "status": "aborted",
                    "merged": merged,
                    "skipped": skipped,
                    "conflicts": conflicts,
                    "stopped_at": branch,
                    "results": results,
                }, indent=2))
            return rc
        if result["status"] == "merged":
            merged += 1
        elif result["status"] == "skipped_empty":
            skipped += 1

    cleanup_status = "skipped"
    if args.cleanup:
        if not json_mode:
            print("\n[STEP 3] cleanup-all (DP 4: remove worktrees + branches)")
        rc, out, err = _python([str(MANAGER_TOOL), "cleanup-all"])
        cleanup_status = "ok" if rc == 0 else f"fail (rc={rc})"
        if not json_mode:
            if out:
                for line in out.splitlines():
                    print(f"  {line}")
            if err and rc != 0:
                print(err, file=sys.stderr)

    elapsed = (datetime.now(timezone.utc) - started).total_seconds()

    summary = {
        "status": "done",
        "merged": merged,
        "skipped": skipped,
        "conflicts": conflicts,
        "cleanup": cleanup_status,
        "elapsed_seconds": round(elapsed, 2),
        "results": results,
    }

    if json_mode:
        print(json.dumps(summary, indent=2))
    else:
        print(
            f"\n[DONE] {merged} merged, {skipped} skipped, "
            f"{conflicts} conflict(s), cleanup={cleanup_status} "
            f"({elapsed:.1f}s)"
        )
    return 0


# ----------------------- main -----------------------

VERB_HELP = {
    "verify": (
        "Pre-consolidate sanity check. Reports per-worktree status: dirty? "
        "ahead of main? orphan branch (no worktree dir) or orphan worktree "
        "(no branch)? Exit 0 if all OK, exit 2 with details if any issue. "
        "Read-only -- no git mutation."
    ),
    "dry-run": (
        "Simulate merge-all without merging. Lists worktree/wt_* branches in "
        "alphabetical (deterministic) order with a 3-way diff file list per "
        "branch. Read-only."
    ),
    "merge-all": (
        "Sequential merge of every worktree/wt_* branch into main. After each "
        "merge, runs cex_doctor.py; on FAIL the merge is auto-reverted (git "
        "reset --hard HEAD~1) and we stop. Conflicts surface the file list to "
        "stderr and exit 2 (no auto-resolve). With --cleanup, runs "
        "cex_worktree_manager.py cleanup-all after all merges succeed. "
        "Use --json for machine-readable output."
    ),
}


def main():
    ap = argparse.ArgumentParser(
        prog="cex_worktree_consolidate",
        description=(
            "N7 post-grid consolidation flow: verify, dry-run, merge-all "
            "(spec_n07_per_cell_worktrees, Wave 3)."
        ),
    )
    sub = ap.add_subparsers(dest="cmd", required=True)

    sp_verify = sub.add_parser("verify", help="Pre-merge sanity check")
    sp_verify.set_defaults(func=cmd_verify)

    sp_dry = sub.add_parser("dry-run", help="Show merge plan without merging")
    sp_dry.set_defaults(func=cmd_dry_run)

    sp_merge = sub.add_parser(
        "merge-all", help="Sequential merge of all worktree branches into main"
    )
    sp_merge.add_argument(
        "--cleanup",
        action="store_true",
        help="After successful merges, run cex_worktree_manager.py cleanup-all",
    )
    sp_merge.add_argument(
        "--json",
        action="store_true",
        help="Emit JSON summary instead of human-readable output",
    )
    sp_merge.set_defaults(func=cmd_merge_all)

    # Article-aligned per-verb help (Sec 2.1).
    try:
        sys.path.insert(0, str(ROOT / "_tools"))
        from cex_agent_io import maybe_print_verb_help  # type: ignore
        if maybe_print_verb_help(sys.argv[1:], VERB_HELP):
            sys.exit(0)
    except ImportError:
        pass

    args = ap.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
