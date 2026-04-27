#!/usr/bin/env python3
# -*- coding: ascii -*-
"""CEX Skill Sync -- ensure .claude/skills/ and .cex/skills/ stay in lockstep.

Claude Code reads skills from .claude/skills/. Other runtimes (Codex, Gemini,
Ollama) read from .cex/skills/. They must stay identical or skills auto-fire
unevenly across runtimes.

Subcommands:
  status   -- show drift report (default; read-only)
  apply    -- mirror .claude/skills/ -> .cex/skills/ (one-way; .claude is source)
  diff     -- show line-level diff for files that exist in both but differ

Flag form (back-compat):
  --status, --apply, --diff

Exit codes:
  0  no drift OR apply succeeded
  1  drift detected (status mode)
  2  apply failed (mid-way error)
"""
from __future__ import annotations

import argparse
import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLAUDE_SKILLS = ROOT / ".claude" / "skills"
CEX_SKILLS = ROOT / ".cex" / "skills"


def _list_skills(path: Path) -> set[str]:
    if not path.exists():
        return set()
    return {p.name for p in path.glob("*.md")}


def status() -> int:
    """Report drift. Returns 1 if drift exists, else 0."""
    a = _list_skills(CLAUDE_SKILLS)
    b = _list_skills(CEX_SKILLS)
    only_claude = sorted(a - b)
    only_cex = sorted(b - a)
    in_both = sorted(a & b)

    differ = []
    for name in in_both:
        if not filecmp.cmp(CLAUDE_SKILLS / name, CEX_SKILLS / name, shallow=False):
            differ.append(name)

    print("=== Skill Sync Status ===")
    print(f"  .claude/skills/   : {len(a)} files")
    print(f"  .cex/skills/      : {len(b)} files")
    print(f"  Both              : {len(in_both)}")
    print(f"  Content differs   : {len(differ)}")

    if only_claude:
        print(f"\n  Only in .claude/  ({len(only_claude)}):")
        for n in only_claude:
            print(f"    + {n}")
    if only_cex:
        print(f"\n  Only in .cex/     ({len(only_cex)}):")
        for n in only_cex:
            print(f"    - {n}")
    if differ:
        print(f"\n  Differ            ({len(differ)}):")
        for n in differ:
            print(f"    ~ {n}")

    drift = bool(only_claude or only_cex or differ)
    if drift:
        print("\n  [WARN] Drift detected. Run with `apply` to mirror.")
        return 1
    print("\n  [OK] No drift.")
    return 0


def apply(dry_run: bool = False) -> int:
    """Mirror .claude/skills/ -> .cex/skills/. One-way; .claude is source of truth."""
    if not CLAUDE_SKILLS.exists():
        print(f"[FAIL] Source missing: {CLAUDE_SKILLS}", file=sys.stderr)
        return 2

    CEX_SKILLS.mkdir(parents=True, exist_ok=True)
    a = _list_skills(CLAUDE_SKILLS)
    b = _list_skills(CEX_SKILLS)

    actions = []
    for name in sorted(a):
        src = CLAUDE_SKILLS / name
        dst = CEX_SKILLS / name
        if not dst.exists():
            actions.append(("CREATE", src, dst))
        elif not filecmp.cmp(src, dst, shallow=False):
            actions.append(("UPDATE", src, dst))
    for name in sorted(b - a):
        actions.append(("REMOVE", None, CEX_SKILLS / name))

    if not actions:
        print("[OK] Already in sync. No action.")
        return 0

    print(f"=== Skill Sync Apply ({'dry-run' if dry_run else 'live'}) ===")
    for verb, src, dst in actions:
        rel = dst.relative_to(ROOT)
        print(f"  {verb:6s}  {rel}")
        if dry_run:
            continue
        try:
            if verb == "REMOVE":
                dst.unlink()
            else:
                shutil.copy2(src, dst)
        except Exception as exc:
            print(f"    [FAIL] {exc}", file=sys.stderr)
            return 2

    print(f"\n[OK] {len(actions)} actions {'planned' if dry_run else 'applied'}.")
    return 0


def diff_view() -> int:
    """Show line-level diff for files present in both but differing."""
    import difflib
    a = _list_skills(CLAUDE_SKILLS)
    b = _list_skills(CEX_SKILLS)
    in_both = sorted(a & b)
    shown = 0
    for name in in_both:
        ap = CLAUDE_SKILLS / name
        bp = CEX_SKILLS / name
        if filecmp.cmp(ap, bp, shallow=False):
            continue
        shown += 1
        print(f"\n=== {name} ===")
        a_lines = ap.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True)
        b_lines = bp.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True)
        diff = difflib.unified_diff(b_lines, a_lines,
                                    fromfile=f".cex/skills/{name}",
                                    tofile=f".claude/skills/{name}",
                                    lineterm="")
        for line in list(diff)[:40]:
            print(line.rstrip())
    if not shown:
        print("[OK] No content drift.")
        return 0
    print(f"\n=== {shown} file(s) differ ===")
    return 1


VERB_HELP = {
    "status": "Read-only drift report. Returns rc=1 if drift detected, 0 otherwise. "
              "Compares filename set + content hashes between .claude/skills/ and "
              ".cex/skills/. Suitable for CI gate.",
    "apply":  "Mirror .claude/skills/ -> .cex/skills/ (one-way; .claude is canonical). "
              "Use --dry-run to preview. Adds missing files, updates differing files, "
              "removes orphans in .cex/skills/. rc=0 on success, 2 on file error.",
    "diff":   "Show line-level unified diff for files present in both but with "
              "differing content. Useful before running `apply` to see what would "
              "change. rc=1 if any diffs exist.",
}


def main(argv: list[str]) -> int:
    # Article Sec 2.1: per-verb help.
    try:
        from cex_agent_io import maybe_print_verb_help
        if maybe_print_verb_help(argv, VERB_HELP):
            return 0
    except ImportError:
        pass
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("verb", nargs="?", default="status",
                        choices=("status", "apply", "diff"),
                        help="Subcommand (default: status). Try `tool <verb> --help` for verb-specific help.")
    parser.add_argument("--status", action="store_true", help="Alias for `status`")
    parser.add_argument("--apply", action="store_true", help="Alias for `apply`")
    parser.add_argument("--diff", action="store_true", help="Alias for `diff`")
    parser.add_argument("--dry-run", action="store_true",
                        help="With apply: print actions, don't execute")
    args = parser.parse_args(argv)

    # Flag form takes precedence (back-compat for existing callers)
    if args.apply:
        return apply(dry_run=args.dry_run)
    if args.diff:
        return diff_view()
    if args.status:
        return status()

    # Positional verb (canonical v1.2.0+ form)
    if args.verb == "apply":
        return apply(dry_run=args.dry_run)
    if args.verb == "diff":
        return diff_view()
    return status()


if __name__ == "__main__":
    try:
        from cex_agent_io import wrap_main
        sys.exit(wrap_main(main, sys.argv[1:], label="skill_sync"))
    except ImportError:
        sys.exit(main(sys.argv[1:]))
