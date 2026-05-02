#!/usr/bin/env python3
# -*- coding: ascii -*-
"""cex_worktree_manager.py -- per-cell git worktree lifecycle for grid dispatch.

Provides create / list / merge / merge-all / cleanup / cleanup-all verbs so
N07 (and dispatch.sh grid -w) can give each nucleus its own physical worktree
and private .git/index. Eliminates the staged-file race documented in
spec_n07_per_cell_worktrees.md.

Conventions:
  - Worktree path:   .cex/worktrees/wt_<nucleus>
  - Branch name:     worktree/wt_<nucleus>
  - Operates from REPO ROOT only (calling from inside a worktree is rejected).

Subprocess discipline (Inventive Pride):
  - _git() returns (returncode, stdout, stderr); never raises on non-zero.
  - cleanup is idempotent (missing worktree / branch is not an error).
  - merge-all stops on first conflict (no auto-resolve, no force).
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


# ----------------------- subprocess wrapper -----------------------

def _git(args, cwd=None):
    """Run a git command. Returns (returncode, stdout, stderr).

    Never raises on non-zero exit -- caller decides how to react.
    """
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


def _ensure_repo_root():
    """Refuse to operate from inside a worktree (only the main checkout)."""
    rc, out, _ = _git(["rev-parse", "--show-toplevel"])
    if rc != 0:
        print("[FAIL] Not inside a git repository", file=sys.stderr)
        sys.exit(2)
    toplevel = Path(out).resolve()
    if toplevel != ROOT.resolve():
        print(
            "[FAIL] cex_worktree_manager must be invoked from repo root\n"
            f"       expected: {ROOT.resolve()}\n"
            f"       got:      {toplevel}",
            file=sys.stderr,
        )
        sys.exit(2)


def _branch_exists(branch):
    rc, _, _ = _git(["show-ref", "--verify", "--quiet", f"refs/heads/{branch}"])
    return rc == 0


def _worktree_path(nucleus):
    return WORKTREE_PARENT / f"{WT_PREFIX}{nucleus}"


def _branch_name(nucleus):
    return f"{BRANCH_PREFIX}{WT_PREFIX}{nucleus}"


def _now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ----------------------- list helpers -----------------------

def _list_worktrees_porcelain():
    """Parse `git worktree list --porcelain` into list of dicts."""
    rc, out, err = _git(["worktree", "list", "--porcelain"])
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
        elif line == "bare":
            cur["bare"] = True
        elif line == "detached":
            cur["detached"] = True
        elif line.startswith("prunable"):
            cur["prunable"] = line[len("prunable "):] if " " in line else "yes"
    if cur:
        entries.append(cur)
    return entries


def _last_commit_info(path):
    """Return (sha, msg) for HEAD of a worktree path."""
    rc, sha, _ = _git(["rev-parse", "--short", "HEAD"], cwd=path)
    if rc != 0:
        return ("", "")
    rc, msg, _ = _git(["log", "-1", "--pretty=%s"], cwd=path)
    if rc != 0:
        return (sha, "")
    return (sha, msg[:80])


def _is_dirty(path):
    rc, out, _ = _git(["status", "--porcelain"], cwd=path)
    return bool(out) if rc == 0 else False


# ----------------------- verbs -----------------------

def cmd_create(args):
    _ensure_repo_root()
    WORKTREE_PARENT.mkdir(parents=True, exist_ok=True)
    plan = []
    for nucleus in args.nuclei:
        plan.append({
            "nucleus": nucleus,
            "branch": _branch_name(nucleus),
            "path": str(_worktree_path(nucleus)).replace("\\", "/"),
        })

    if args.dry_run:
        print("[DRY-RUN] would create:")
        for p in plan:
            print(f"  {p['nucleus']:6s} -> branch={p['branch']:24s} path={p['path']}")
        print(json.dumps(plan, indent=2, ensure_ascii=True))
        return 0

    results = []
    for p in plan:
        nucleus = p["nucleus"]
        branch = p["branch"]
        path = Path(p["path"])
        result = dict(p)
        result["created_at"] = _now_iso()

        # If worktree path already registered, treat as success (reattach).
        existing = _list_worktrees_porcelain()
        already = any(
            Path(e.get("worktree", "")).resolve() == path.resolve()
            for e in existing
        )
        if already:
            result["status"] = "exists"
            print(f"[OK] worktree already present: {nucleus} ({path})")
            results.append(result)
            continue

        # Create branch if missing, then add worktree.
        if _branch_exists(branch):
            rc, out, err = _git(["worktree", "add", str(path), branch])
        else:
            rc, out, err = _git(["worktree", "add", "-b", branch, str(path), "HEAD"])

        if rc != 0:
            result["status"] = "fail"
            result["error"] = err or out
            print(f"[FAIL] {nucleus}: {result['error']}", file=sys.stderr)
        else:
            result["status"] = "created"
            print(f"[OK] created worktree {nucleus} at {path} (branch {branch})")
        results.append(result)

    print(json.dumps(results, indent=2, ensure_ascii=True))
    failed = [r for r in results if r.get("status") == "fail"]
    return 1 if failed else 0


def cmd_list(_args):
    _ensure_repo_root()
    entries = _list_worktrees_porcelain()
    cex_entries = []
    for e in entries:
        wt = e.get("worktree", "")
        if not wt:
            continue
        wt_path = Path(wt)
        # Only show .cex/worktrees/wt_* entries (skip main + ad hoc)
        try:
            rel = wt_path.resolve().relative_to(WORKTREE_PARENT.resolve())
        except ValueError:
            continue
        nucleus_dir = rel.parts[0] if rel.parts else ""
        if not nucleus_dir.startswith(WT_PREFIX):
            continue
        nucleus = nucleus_dir[len(WT_PREFIX):]
        branch = e.get("branch", "")
        sha, msg = _last_commit_info(wt_path) if wt_path.exists() else ("", "")
        dirty = _is_dirty(wt_path) if wt_path.exists() else False
        cex_entries.append({
            "nucleus": nucleus,
            "branch": branch,
            "path": str(wt_path).replace("\\", "/"),
            "last_commit_sha": sha,
            "last_commit_msg": msg,
            "dirty": dirty,
            "prunable": e.get("prunable", ""),
        })

    if not cex_entries:
        print("(no per-cell worktrees registered under .cex/worktrees/)")
        return 0

    print(f"{'nucleus':8s}  {'branch':28s}  {'sha':10s}  {'dirty':6s}  path")
    print("-" * 100)
    for r in cex_entries:
        print(
            f"{r['nucleus']:8s}  {r['branch']:28s}  {r['last_commit_sha']:10s}  "
            f"{('yes' if r['dirty'] else 'no'):6s}  {r['path']}"
        )
        if r["last_commit_msg"]:
            print(f"  -> {r['last_commit_msg']}")
        if r["prunable"]:
            print(f"  -- prunable: {r['prunable']}")
    return 0


def cmd_merge(args):
    return _merge_one(args.nucleus)


def _merge_one(nucleus):
    _ensure_repo_root()
    branch = _branch_name(nucleus)
    if not _branch_exists(branch):
        print(f"[FAIL] branch not found: {branch}", file=sys.stderr)
        return 2

    # Switch main to a known clean state
    rc, _, err = _git(["checkout", "main"])
    if rc != 0:
        print(f"[FAIL] checkout main: {err}", file=sys.stderr)
        return 2

    rc, out, err = _git(["merge", branch, "--no-ff", "-m", f"merge {branch} into main"])
    combined = (out + "\n" + err).strip()
    if rc != 0:
        # Likely a conflict -- collect file list for the report
        rc2, conflicted, _ = _git(["diff", "--name-only", "--diff-filter=U"])
        files = conflicted.splitlines() if rc2 == 0 else []
        print(f"[FAIL] merge conflict on {branch}", file=sys.stderr)
        if files:
            print("  conflicted files:", file=sys.stderr)
            for f in files:
                print(f"    - {f}", file=sys.stderr)
        if combined:
            print(combined, file=sys.stderr)
        return 2
    print(f"[OK] merged {branch} into main")
    if combined:
        print(combined)
    return 0


def cmd_merge_all(_args):
    _ensure_repo_root()
    rc, out, _ = _git(["for-each-ref", "--format=%(refname:short)", "refs/heads/worktree/"])
    if rc != 0:
        print("[OK] no worktree/* branches to merge")
        return 0
    branches = [b.strip() for b in out.splitlines() if b.strip()]
    if not branches:
        print("[OK] no worktree/* branches to merge")
        return 0

    # Map branch -> nucleus
    pairs = []
    for b in branches:
        # worktree/wt_n01 -> n01
        if b.startswith(BRANCH_PREFIX + WT_PREFIX):
            pairs.append((b, b[len(BRANCH_PREFIX + WT_PREFIX):]))

    print(f"[merge-all] {len(pairs)} branch(es) queued: {', '.join(p[0] for p in pairs)}")
    for branch, nucleus in pairs:
        print(f"\n--- merging {branch} ---")
        rc = _merge_one(nucleus)
        if rc != 0:
            print(f"[FAIL] stopped at {branch}; resolve conflicts then re-run", file=sys.stderr)
            return rc
    print("\n[OK] merge-all complete")
    return 0


def cmd_cleanup(args):
    return _cleanup_one(args.nucleus)


def _cleanup_one(nucleus):
    _ensure_repo_root()
    path = _worktree_path(nucleus)
    branch = _branch_name(nucleus)
    removed_anything = False

    # Always run prune first to clear stale entries.
    _git(["worktree", "prune"])

    # Remove worktree if registered or path exists.
    entries = _list_worktrees_porcelain()
    registered = any(
        Path(e.get("worktree", "")).resolve() == path.resolve()
        for e in entries
        if e.get("worktree")
    )
    if registered or path.exists():
        rc, _, err = _git(["worktree", "remove", str(path), "--force"])
        if rc == 0:
            print(f"[OK] removed worktree {path}")
            removed_anything = True
        else:
            # Try a manual prune as a fallback.
            print(f"[WARN] worktree remove failed: {err}")
            _git(["worktree", "prune"])

    # Drop branch if it exists.
    if _branch_exists(branch):
        rc, _, err = _git(["branch", "-D", branch])
        if rc == 0:
            print(f"[OK] deleted branch {branch}")
            removed_anything = True
        else:
            print(f"[WARN] branch delete failed for {branch}: {err}")

    if not removed_anything:
        print(f"[OK] nothing to clean for {nucleus} (idempotent)")
    return 0


def cmd_cleanup_all(_args):
    _ensure_repo_root()
    _git(["worktree", "prune"])
    entries = _list_worktrees_porcelain()
    nuclei = []
    for e in entries:
        wt = e.get("worktree", "")
        if not wt:
            continue
        try:
            rel = Path(wt).resolve().relative_to(WORKTREE_PARENT.resolve())
        except ValueError:
            continue
        if rel.parts and rel.parts[0].startswith(WT_PREFIX):
            nuclei.append(rel.parts[0][len(WT_PREFIX):])

    # Also pick up branches with no worktree (orphans).
    rc, out, _ = _git(["for-each-ref", "--format=%(refname:short)", "refs/heads/worktree/"])
    if rc == 0:
        for b in out.splitlines():
            b = b.strip()
            if b.startswith(BRANCH_PREFIX + WT_PREFIX):
                n = b[len(BRANCH_PREFIX + WT_PREFIX):]
                if n not in nuclei:
                    nuclei.append(n)

    if not nuclei:
        print("[OK] no per-cell worktrees or branches to clean")
        return 0

    print(f"[cleanup-all] targets: {', '.join(nuclei)}")
    for n in nuclei:
        print(f"\n--- cleanup {n} ---")
        _cleanup_one(n)
    print("\n[OK] cleanup-all complete")
    return 0


# ----------------------- main -----------------------

VERB_HELP = {
    "create":      "Create one git worktree per nucleus at .cex/worktrees/wt_<n0X> on branch worktree/wt_<n0X>. Idempotent: existing worktrees are kept (reattach), missing branches are created.",
    "list":        "Tabular view of every per-cell worktree under .cex/worktrees/: nucleus, branch, last commit, dirty flag, full path.",
    "merge":       "Checkout main, then merge worktree/wt_<nucleus> --no-ff. Exit 0 on clean merge, exit 2 on conflict (with file list emitted to stderr).",
    "merge-all":   "Sequentially merge every worktree/wt_* branch into main. Stops on the first conflict; does NOT auto-resolve.",
    "cleanup":     "Remove the worktree for <nucleus> and delete its branch. Idempotent (no error if either is already gone).",
    "cleanup-all": "Run cleanup for every wt_* worktree and every orphan worktree/wt_* branch.",
}


def main():
    ap = argparse.ArgumentParser(
        prog="cex_worktree_manager",
        description="Per-cell git worktree manager for CEX grid dispatch (spec_n07_per_cell_worktrees).",
    )
    sub = ap.add_subparsers(dest="cmd", required=True)

    sp_create = sub.add_parser("create", help="Create worktrees for the named nuclei")
    sp_create.add_argument("nuclei", nargs="+", help="Nucleus names (e.g. n01 n02 n03)")
    sp_create.add_argument("--dry-run", action="store_true", help="Print plan without touching git")
    sp_create.set_defaults(func=cmd_create)

    sp_list = sub.add_parser("list", help="List per-cell worktrees")
    sp_list.set_defaults(func=cmd_list)

    sp_merge = sub.add_parser("merge", help="Merge one worktree branch into main")
    sp_merge.add_argument("nucleus", help="Nucleus name (e.g. n03)")
    sp_merge.set_defaults(func=cmd_merge)

    sp_merge_all = sub.add_parser("merge-all", help="Merge every worktree/wt_* branch into main")
    sp_merge_all.set_defaults(func=cmd_merge_all)

    sp_cleanup = sub.add_parser("cleanup", help="Remove one worktree + branch")
    sp_cleanup.add_argument("nucleus", help="Nucleus name (e.g. n03)")
    sp_cleanup.set_defaults(func=cmd_cleanup)

    sp_cleanup_all = sub.add_parser("cleanup-all", help="Cleanup all wt_* worktrees and branches")
    sp_cleanup_all.set_defaults(func=cmd_cleanup_all)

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
