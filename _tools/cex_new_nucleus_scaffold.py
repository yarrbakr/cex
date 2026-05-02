#!/usr/bin/env python3
# -*- coding: ascii -*-
"""DEPRECATED -- backward-compat shim for the legacy nucleus scaffolder.

The canonical scaffolder is now `_tools/cex_new_nucleus.py`. This module
remains as a thin deprecation shim so that:

  - Legacy CLI users (`--id n08 --domain ... --sin "..." --apply`) keep
    working unchanged.
  - The existing test suite (`_tools/tests/test_new_nucleus_scaffold.py`)
    continues to pass against the same public API surface
    (`NUCLEUS_ID_RE`, `PILLARS`, `SIN_FAMILIES`, `scaffold`,
    `validate_inputs`).

All actual scaffolding work delegates to `cex_new_nucleus.py` (the W2
canonical entrypoint with positional CLI). When you call this shim, you
get a stderr deprecation notice plus the canonical behavior.

Migration path for external callers:

  Legacy:   python _tools/cex_new_nucleus_scaffold.py \
                --id n08 --domain healthcare --sin "Compassion Wrath" --apply
  Canonical: python _tools/cex_new_nucleus.py 08 healthcare wrath

Both produce identical scaffolds. The canonical CLI is positional, faster
to type, and has `--dry-run` / `--json` output for CI use.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import warnings
from pathlib import Path
from typing import Any

# Import canonical scaffolder. Use sys.path so this works whether invoked
# as a module or as a script.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cex_new_nucleus as canonical  # noqa: E402

# ---------------------------------------------------------------------------
# Backward-compat re-exports
# ---------------------------------------------------------------------------
# ROOT is mutable in the test suite (monkeypatched). We forward to the
# canonical module's REPO so behavior stays in sync, but expose ROOT here
# for legacy import sites.
ROOT = canonical.REPO

# Legacy constants (re-exported from canonical when shapes match, recreated
# here when the canonical module uses a different naming convention).
PILLARS = canonical.PILLARS  # identical shape: list[(code, label)]

# The legacy validator accepted any sin LABEL ending in one of the seven
# family names. The canonical CLI takes only the family key. We keep both
# surfaces supported here.
SIN_FAMILIES = set(canonical.SIN_LENS.keys())

# Legacy id regex: n08..n99 inclusive (n00..n07 reserved).
NUCLEUS_ID_RE = re.compile(r"^n0[8-9]$|^n[1-9][0-9]$")

# Legacy "duplicate sin" guard list. The canonical tool does not enforce
# this (it accepts a family key, not a label), but legacy tests assert
# that "Analytical Envy" is rejected without --allow-duplicate-sin.
EXISTING_SINS = {
    "Analytical Envy", "Creative Lust", "Inventive Pride",
    "Knowledge Gluttony", "Gating Wrath", "Strategic Greed",
    "Orchestrating Sloth",
}


def _emit_deprecation_notice() -> None:
    """Print a one-line deprecation notice to stderr (CLI invocations)."""
    print(
        "[DEPRECATED] cex_new_nucleus_scaffold.py is a shim. "
        "Use: python _tools/cex_new_nucleus.py <num> <domain> <sin>",
        file=sys.stderr,
    )


# ---------------------------------------------------------------------------
# Legacy API: validate_inputs
# ---------------------------------------------------------------------------

def validate_inputs(nuc_id: str, domain: str, sin: str,
                    allow_duplicate_sin: bool = False) -> dict[str, Any]:
    """Legacy validator -- preserves test contract.

    Returns a dict with keys: errors, nuc_id, domain, sin, target_dir.
    """
    errors: list[str] = []
    nuc_id = (nuc_id or "").lower().strip()
    if not NUCLEUS_ID_RE.match(nuc_id):
        errors.append(f"id must match n08..n99 (got '{nuc_id}')")
    if not re.match(r"^[a-z][a-z0-9_-]{1,40}$", domain or ""):
        errors.append(f"domain must be lowercase slug (got '{domain}')")
    if not (sin or "").strip():
        errors.append("sin cannot be empty")
    family = sin.split()[-1].lower() if (sin or "").strip() else ""
    if family and family not in SIN_FAMILIES:
        errors.append(
            f"sin must end in one of {sorted(SIN_FAMILIES)} "
            f"(got family '{family}')"
        )
    if not allow_duplicate_sin and sin in EXISTING_SINS:
        errors.append(
            f"sin '{sin}' already taken by an existing nucleus. "
            f"Use --allow-duplicate-sin to override."
        )
    target_dir = ROOT / f"N{nuc_id[1:]}_{domain}" if nuc_id and domain else ROOT
    if isinstance(target_dir, Path) and target_dir.exists() and target_dir != ROOT:
        errors.append(f"target directory already exists: {target_dir}")
    boot_ps1 = ROOT / "boot" / f"{nuc_id}.ps1"
    if boot_ps1.exists():
        errors.append(f"boot script already exists: {boot_ps1}")
    return {
        "errors": errors,
        "nuc_id": nuc_id,
        "domain": domain,
        "sin": sin,
        "target_dir": str(target_dir),
    }


# ---------------------------------------------------------------------------
# Legacy API: scaffold
# ---------------------------------------------------------------------------

def scaffold(nuc_id: str, domain: str, sin: str, model: str = "sonnet",
             context: int = 200000, apply: bool = False,
             allow_duplicate_sin: bool = False) -> dict[str, Any]:
    """Legacy entrypoint -- delegates to canonical cex_new_nucleus.

    The canonical tool takes a sin FAMILY KEY (e.g. "wrath"); the legacy
    API took a sin LABEL ("Compassion Wrath"). We extract the family from
    the legacy label and dispatch to the canonical module.
    """
    validation = validate_inputs(
        nuc_id, domain, sin,
        allow_duplicate_sin=allow_duplicate_sin,
    )
    if validation["errors"]:
        return {"status": "error", "errors": validation["errors"]}

    nuc_id = validation["nuc_id"]
    family = sin.split()[-1].lower()  # "Compassion Wrath" -> "wrath"

    # Canonical takes 2-digit nucleus number (no leading 'n').
    num = nuc_id[1:]

    # Re-bind canonical.REPO to legacy ROOT for the duration of this call
    # so monkeypatched test paths take effect inside canonical.build_plan.
    saved_repo = canonical.REPO
    canonical.REPO = ROOT
    try:
        nuc_id_v, dom_v, sin_v, errs = canonical.validate_args(num, domain, family)
        if errs:
            return {"status": "error", "errors": errs}
        plan = canonical.build_plan(nuc_id_v, dom_v, sin_v)

        if not apply:
            return {
                "status": "preview",
                "nucleus": nuc_id_v,
                "domain": dom_v,
                "sin": sin,
                "actions": len(plan),
                "plan": plan,
            }

        counts = canonical.apply_plan(plan)
        return {
            "status": "applied",
            "nucleus": nuc_id_v,
            "domain": dom_v,
            "sin": sin,
            "model": model,
            "mkdirs": counts["mkdirs"],
            "written": counts["written"],
            "appended": counts["appended"],
            "summary": {
                "target_dir": str(
                    Path(f"N{nuc_id_v[1:]}_{dom_v}").as_posix()
                ),
            },
        }
    finally:
        canonical.REPO = saved_repo


# ---------------------------------------------------------------------------
# Legacy CLI surface
# ---------------------------------------------------------------------------

def main() -> int:
    _emit_deprecation_notice()

    parser = argparse.ArgumentParser(
        description=(
            "DEPRECATED shim -- delegates to cex_new_nucleus.py. "
            "Use the canonical CLI directly: "
            "python _tools/cex_new_nucleus.py <num> <domain> <sin>"
        ),
    )
    parser.add_argument("--id", required=True, help="Nucleus id (n08, n09, ...)")
    parser.add_argument("--domain", required=True,
                        help="Lowercase domain slug (healthcare, fintech, ...)")
    parser.add_argument("--sin", required=True,
                        help=("Sin label (e.g. 'Compassion Wrath'). "
                              "Must end in envy/lust/pride/gluttony/wrath/greed/sloth."))
    parser.add_argument("--model", default="sonnet",
                        help="(Ignored -- model lives in nucleus_models.yaml)")
    parser.add_argument("--context", type=int, default=200000,
                        help="(Ignored -- context lives in nucleus_models.yaml)")
    parser.add_argument("--apply", action="store_true",
                        help="Write files (default: preview)")
    parser.add_argument("--allow-duplicate-sin", action="store_true",
                        help="Allow a sin label that already exists in N01-N07")
    parser.add_argument("--json", action="store_true", help="JSON output")
    args = parser.parse_args()

    result = scaffold(
        args.id, args.domain, args.sin,
        model=args.model, context=args.context,
        apply=args.apply,
        allow_duplicate_sin=args.allow_duplicate_sin,
    )

    if args.json:
        print(json.dumps(result))
        return 0 if result.get("status") in ("preview", "applied") else 1

    if result["status"] == "error":
        for e in result["errors"]:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if result["status"] == "preview":
        print(f"=== Preview: scaffold {result['nucleus']} ({result['domain']}) ===")
        print(f"Sin: {result['sin']}")
        print(f"Total actions: {result['actions']}")
        print("Run again with --apply to execute.")
        print("Or migrate to: "
              f"python _tools/cex_new_nucleus.py {result['nucleus'][1:]} "
              f"{result['domain']} {result['sin'].split()[-1].lower()} --dry-run")
        return 0

    print(f"=== {result['nucleus'].upper()} scaffolded ===")
    print(f"Domain: {result['domain']}")
    print(f"Sin:    {result['sin']}")
    print(
        f"Mkdirs: {result['mkdirs']} | Written: {result['written']} | "
        f"Appended: {result['appended']}"
    )
    print(f"Target: {result['summary']['target_dir']}")
    return 0


if __name__ == "__main__":
    try:
        from cex_agent_io import wrap_main

        def _main_wrapper(argv):
            sys.argv = [sys.argv[0]] + argv
            return main()

        sys.exit(wrap_main(_main_wrapper, sys.argv[1:],
                           label="cex_new_nucleus_scaffold"))
    except ImportError:
        sys.exit(main())
