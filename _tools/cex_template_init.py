#!/usr/bin/env python3
# -*- coding: ascii -*-
"""CEX Template Init -- first-run setup for users of GitHub Template Repository.

When a user clicks "Use this template" on GitHub (vs fork/clone), the new
repo has a different origin and an unbootstrapped state. This tool:

  1. Detects the unbootstrapped state (.cex/brand/.bootstrapped missing AND
     git remote origin != upstream).
  2. Prompts for minimal brand identity (or reads from --from-file).
  3. Generates .cex/brand/brand_config.yaml from the template.
  4. Calls cex_bootstrap.py --propagate to push brand into the system.
  5. Runs cex_doctor.py --quick for an initial health baseline.
  6. Writes the .cex/brand/.bootstrapped lock so this never re-fires.

Triggered by SessionStart hook (see .claude/settings.json after wiring).

Usage:
  python _tools/cex_template_init.py --check
  python _tools/cex_template_init.py --interactive
  python _tools/cex_template_init.py --from-file my_brand.yaml --apply
  python _tools/cex_template_init.py --upstream GatoaoCubo/cex --apply
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
BRAND_DIR = ROOT / ".cex" / "brand"
BRAND_CONFIG = BRAND_DIR / "brand_config.yaml"
BRAND_TEMPLATE = BRAND_DIR / "brand_config_template.yaml"
LOCK_FILE = BRAND_DIR / ".bootstrapped"
DEFAULT_UPSTREAM = "GatoaoCubo/cex"

# Minimum required fields when reading --from-file
REQUIRED_KEYS = {"BRAND_NAME", "BRAND_TAGLINE", "BRAND_VALUES",
                 "BRAND_ARCHETYPE", "BRAND_VOICE_TONE", "BRAND_LANGUAGE"}


def _git_origin() -> str:
    """Return repo origin URL, or empty string on failure."""
    try:
        result = subprocess.run(
            ["git", "remote", "get-url", "origin"],
            capture_output=True, text=True, timeout=5, cwd=ROOT,
        )
        return result.stdout.strip() if result.returncode == 0 else ""
    except Exception:
        return ""


def is_template_fork(upstream: str = DEFAULT_UPSTREAM) -> bool:
    """True if repo origin differs from upstream (= user used 'Use template')."""
    origin = _git_origin()
    if not origin:
        return False
    return upstream.lower() not in origin.lower()


def is_bootstrapped() -> bool:
    return LOCK_FILE.exists()


def detect_state(upstream: str = DEFAULT_UPSTREAM) -> dict:
    return {
        "git_origin": _git_origin(),
        "is_template_fork": is_template_fork(upstream),
        "is_bootstrapped": is_bootstrapped(),
        "brand_config_exists": BRAND_CONFIG.exists(),
        "needs_init": (not is_bootstrapped()) and is_template_fork(upstream),
    }


def _prompt(field: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    try:
        value = input(f"  {field}{suffix}: ").strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return default
    return value or default


def gather_interactive() -> dict:
    """Minimal interactive Q&A. Builds a dict matching brand_config schema."""
    print("=== CEX Template Init ===")
    print("This is the first time this CEX instance is being configured.")
    print("Answer 6 questions (~2 min) and the brand will propagate everywhere.")
    print()
    name = _prompt("Brand name") or "MyBrand"
    tagline = _prompt("One-line tagline") or "Building with intent"
    domain = _prompt("Primary domain (e.g. fintech, edtech, b2b-saas)") or "general"
    voice = _prompt("Voice tone (e.g. technical-confident, warm-direct)") or "neutral"
    archetype = _prompt(
        "Archetype (creator|hero|sage|explorer|rebel|magician|lover|caregiver|jester|ruler|innocent|everyman)"
    ) or "creator"
    values_raw = _prompt("Three core values (comma-separated)") or "quality,clarity,impact"
    values = [v.strip() for v in values_raw.split(",") if v.strip()][:3]
    while len(values) < 3:
        values.append(f"value_{len(values)+1}")

    return {
        "BRAND_NAME": name,
        "BRAND_TAGLINE": tagline,
        "BRAND_DOMAIN": domain,
        "BRAND_VALUES": values,
        "BRAND_ARCHETYPE": archetype,
        "BRAND_VOICE_TONE": voice,
        "BRAND_LANGUAGE": "en",
    }


def _load_yaml(path: Path) -> dict:
    import yaml
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def _save_yaml(path: Path, data: dict) -> None:
    import yaml
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")


def render_brand_config(values: dict) -> dict:
    """Take user values + load template, fill placeholders, return final dict."""
    if not BRAND_TEMPLATE.exists():
        # Build minimal config inline if template absent
        return {
            "identity": {k: values.get(k, "") for k in REQUIRED_KEYS if k != "BRAND_VALUES"},
            "archetype": {"BRAND_ARCHETYPE": values["BRAND_ARCHETYPE"]},
            "voice": {"BRAND_VOICE_TONE": values["BRAND_VOICE_TONE"],
                      "BRAND_LANGUAGE": values["BRAND_LANGUAGE"]},
            "_meta": {"bootstrapped_at": datetime.now(timezone.utc).isoformat(),
                      "method": "template_init_minimal"},
        }
    text = BRAND_TEMPLATE.read_text(encoding="utf-8")
    # Replace {{KEY}} placeholders. Lists are handled by YAML structure.
    for key, val in values.items():
        if isinstance(val, list):
            for i, item in enumerate(val, start=1):
                text = text.replace(f"{{{{VALUE_{i}}}}}", str(item))
        else:
            text = text.replace(f"{{{{{key}}}}}", str(val))
    import yaml
    try:
        return yaml.safe_load(text) or {}
    except Exception:
        return {}


def write_lock(method: str) -> None:
    LOCK_FILE.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "bootstrapped_at": datetime.now(timezone.utc).isoformat(),
        "method": method,
        "tool": "cex_template_init",
    }
    LOCK_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def run_propagate() -> dict:
    """Call cex_bootstrap.py --propagate (best-effort, non-blocking)."""
    try:
        result = subprocess.run(
            [sys.executable, str(ROOT / "_tools" / "cex_bootstrap.py"),
             "--propagate"],
            capture_output=True, text=True, timeout=120, cwd=ROOT,
        )
        return {"returncode": result.returncode,
                "stdout_tail": result.stdout[-500:],
                "stderr_tail": result.stderr[-500:]}
    except Exception as exc:
        return {"error": str(exc)}


def run_doctor_quick() -> dict:
    """Best-effort baseline call; never blocks bootstrap if doctor errors."""
    try:
        result = subprocess.run(
            [sys.executable, str(ROOT / "_tools" / "cex_doctor.py"), "--quick"],
            capture_output=True, text=True, timeout=60, cwd=ROOT,
        )
        return {"returncode": result.returncode,
                "stdout_tail": result.stdout[-500:]}
    except Exception as exc:
        return {"error": str(exc)}


def init_from_values(values: dict, apply: bool, method: str) -> dict:
    missing = REQUIRED_KEYS - set(values)
    if missing:
        return {"status": "error",
                "reason": f"missing required keys: {sorted(missing)}"}
    config = render_brand_config(values)
    if not apply:
        return {"status": "preview", "config_keys": list(config.keys()),
                "method": method}
    _save_yaml(BRAND_CONFIG, config)
    propagate = run_propagate()
    doctor = run_doctor_quick()
    write_lock(method)
    return {"status": "applied",
            "brand_config": str(BRAND_CONFIG.relative_to(ROOT)),
            "lock": str(LOCK_FILE.relative_to(ROOT)),
            "propagate": propagate,
            "doctor_quick": doctor,
            "method": method}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="CEX Template Init -- bootstrap brand for template-fork users.",
    )
    parser.add_argument("--check", action="store_true",
                        help="Print state JSON; exit 0 if bootstrapped, 1 otherwise")
    parser.add_argument("--interactive", action="store_true",
                        help="Prompt user for brand identity")
    parser.add_argument("--from-file", default=None,
                        help="YAML file with brand keys (skip prompts)")
    parser.add_argument("--apply", action="store_true",
                        help="Write brand_config.yaml + propagate (default: preview)")
    parser.add_argument("--upstream", default=DEFAULT_UPSTREAM,
                        help=f"Upstream owner/repo to compare origin against (default: {DEFAULT_UPSTREAM})")
    parser.add_argument("--json", action="store_true",
                        help="JSON output")
    args = parser.parse_args()

    state = detect_state(args.upstream)

    if args.check:
        if args.json:
            print(json.dumps(state))
        else:
            for k, v in state.items():
                print(f"{k}: {v}")
        return 0 if state["is_bootstrapped"] else 1

    if state["is_bootstrapped"]:
        msg = "Already bootstrapped. Remove .cex/brand/.bootstrapped to re-run."
        if args.json:
            print(json.dumps({"status": "noop", "reason": msg, "state": state}))
        else:
            print(msg)
        return 0

    values: dict = {}
    method = "interactive"
    if args.from_file:
        path = Path(args.from_file)
        if not path.exists():
            print(f"ERROR: file not found: {path}", file=sys.stderr)
            return 2
        try:
            values = _load_yaml(path)
            method = "from_file"
        except Exception as exc:
            print(f"ERROR: failed to parse {path}: {exc}", file=sys.stderr)
            return 2
    elif args.interactive:
        values = gather_interactive()
    else:
        if args.json:
            print(json.dumps({"status": "needs_input",
                              "hint": "use --interactive or --from-file PATH",
                              "state": state}))
        else:
            print("Needs input. Use --interactive or --from-file PATH.")
            print("Run with --check for current state.")
        return 0

    result = init_from_values(values, args.apply, method)
    if args.json:
        print(json.dumps(result))
    else:
        for k, v in result.items():
            print(f"{k}: {v}")
    return 0 if result.get("status") in ("applied", "preview") else 1


if __name__ == "__main__":
    try:
        from cex_agent_io import wrap_main

        def _main_wrapper(argv):
            sys.argv = [sys.argv[0]] + argv
            return main()

        sys.exit(wrap_main(_main_wrapper, sys.argv[1:], label="cex_template_init"))
    except ImportError:
        sys.exit(main())
