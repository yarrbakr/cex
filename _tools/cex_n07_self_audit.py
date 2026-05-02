"""cex_n07_self_audit -- check N07 wiring state.

Runs cross-platform. No hardcoded paths. Auto-detects repo root.

Checks:
1.  agent_card_n07 exists at canonical P08 path
2.  nucleus_def_n07 exists at canonical P08 path
3.  .claude/nucleus-settings/n07.json exists
4.  .claude/rules/n07-orchestrator.md exists
5.  Boot script for current platform (cex.ps1 on win32, cex.sh elsewhere)
6.  resolve_model("n07") returns the current opus alias
7.  .cex/runtime/{handoffs,signals,decisions,pids} dirs exist
8.  .cex/config/nucleus_models.yaml has an n07 entry
9.  .claude/settings.json has hook keys (PreToolUse + PostToolUse)
10. _tools/cex_hooks_native.py exists

Output:
- Each check: [OK] / [WARN] / [FAIL] with one-line message
- Summary: N OK / M WARN / K FAIL
- Exit 0 if 0 FAIL, exit 1 otherwise (exit 2 on dependency error)

Usage:
    python _tools/cex_n07_self_audit.py
    python _tools/cex_n07_self_audit.py --json    # machine-readable
    python _tools/cex_n07_self_audit.py --fix     # auto-create missing runtime dirs
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path


# ---------------------------------------------------------------------------
# Repo root resolution -- no hardcoded paths
# ---------------------------------------------------------------------------

def find_repo_root() -> Path:
    """Resolve repo root.

    Priority:
    1. CLAUDE_PROJECT_DIR env var (set by Claude Code harness)
    2. CEX_ROOT env var
    3. Path(__file__).resolve().parent.parent (this file lives in _tools/)
    """
    for var in ("CLAUDE_PROJECT_DIR", "CEX_ROOT"):
        val = os.environ.get(var)
        if val and Path(val).is_dir():
            return Path(val).resolve()
    return Path(__file__).resolve().parent.parent


REPO = find_repo_root()


# ---------------------------------------------------------------------------
# Check primitives
# ---------------------------------------------------------------------------

OK = "OK"
WARN = "WARN"
FAIL = "FAIL"


def _result(status: str, name: str, message: str) -> dict:
    return {"status": status, "name": name, "message": message}


def check_file(name: str, rel_path: str) -> dict:
    p = REPO / rel_path
    if p.is_file():
        return _result(OK, name, f"{rel_path} exists")
    return _result(FAIL, name, f"missing: {rel_path}")


def check_dir(name: str, rel_path: str, fix: bool = False) -> dict:
    p = REPO / rel_path
    if p.is_dir():
        return _result(OK, name, f"{rel_path}/ exists")
    if fix:
        try:
            p.mkdir(parents=True, exist_ok=True)
            return _result(OK, name, f"{rel_path}/ created (--fix)")
        except OSError as e:
            return _result(FAIL, name, f"could not create {rel_path}/: {e}")
    return _result(WARN, name, f"missing dir: {rel_path}/ (re-run with --fix)")


def check_boot_script() -> dict:
    if sys.platform == "win32":
        rel = "boot/cex.ps1"
    else:
        rel = "boot/cex.sh"
    p = REPO / rel
    if p.is_file():
        return _result(OK, "boot_script", f"{rel} present (platform={sys.platform})")
    return _result(FAIL, "boot_script", f"missing boot script for platform: {rel}")


def check_resolved_model() -> dict:
    """Confirm cex_model_resolver returns a non-empty model for n07."""
    sys.path.insert(0, str(REPO / "_tools"))
    try:
        from cex_model_resolver import resolve_model
    except ImportError as e:
        return _result(FAIL, "model_resolver", f"cannot import cex_model_resolver: {e}")
    try:
        cfg = resolve_model("n07")
    except Exception as e:  # noqa: BLE001 -- diagnostic tool, surface any error
        return _result(FAIL, "model_resolver", f"resolve_model('n07') raised: {e}")
    model = cfg.get("model", "") if isinstance(cfg, dict) else ""
    if not model:
        return _result(FAIL, "model_resolver", "resolve_model('n07') returned empty model")
    if "opus" not in model.lower():
        return _result(WARN, "model_resolver", f"resolved model is not opus tier: {model}")
    return _result(OK, "model_resolver", f"resolve_model('n07') -> {model}")


def check_yaml_has_n07() -> dict:
    rel = ".cex/config/nucleus_models.yaml"
    p = REPO / rel
    if not p.is_file():
        return _result(FAIL, "yaml_n07_entry", f"missing {rel}")
    try:
        # Minimal parse: grep for "n07:" at column 0. Avoids pyyaml dependency.
        with p.open("r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("n07:"):
                    return _result(OK, "yaml_n07_entry", f"{rel} has n07 entry")
    except OSError as e:
        return _result(FAIL, "yaml_n07_entry", f"cannot read {rel}: {e}")
    return _result(FAIL, "yaml_n07_entry", f"{rel} present but has no 'n07:' top-level key")


def check_hooks_wired() -> dict:
    rel = ".claude/settings.json"
    p = REPO / rel
    if not p.is_file():
        return _result(FAIL, "hooks_wired", f"missing {rel}")
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        return _result(FAIL, "hooks_wired", f"cannot parse {rel}: {e}")
    hooks = data.get("hooks", {})
    if not isinstance(hooks, dict):
        return _result(FAIL, "hooks_wired", "settings.json 'hooks' is not an object")
    missing = [k for k in ("PreToolUse", "PostToolUse") if k not in hooks]
    if missing:
        return _result(FAIL, "hooks_wired", f"missing hook keys: {', '.join(missing)}")
    return _result(OK, "hooks_wired", "PreToolUse + PostToolUse keys present")


# ---------------------------------------------------------------------------
# Audit runner
# ---------------------------------------------------------------------------

def run_audit(fix: bool = False) -> list[dict]:
    return [
        check_file("agent_card_n07", "N07_admin/P08_architecture/agent_card_n07.md"),
        check_file("nucleus_def_n07", "N07_admin/P08_architecture/nucleus_def_n07.md"),
        check_file("nucleus_settings", ".claude/nucleus-settings/n07.json"),
        check_file("orchestrator_rule", ".claude/rules/n07-orchestrator.md"),
        check_boot_script(),
        check_resolved_model(),
        check_dir("runtime_handoffs", ".cex/runtime/handoffs", fix=fix),
        check_dir("runtime_signals", ".cex/runtime/signals", fix=fix),
        check_dir("runtime_decisions", ".cex/runtime/decisions", fix=fix),
        check_dir("runtime_pids", ".cex/runtime/pids", fix=fix),
        check_yaml_has_n07(),
        check_hooks_wired(),
        check_file("hooks_native_tool", "_tools/cex_hooks_native.py"),
    ]


def render_text(results: list[dict]) -> str:
    lines = ["CEX N07 Self-Audit", "=" * 60, f"repo: {REPO}", ""]
    counts = {OK: 0, WARN: 0, FAIL: 0}
    for r in results:
        status = r["status"]
        counts[status] = counts.get(status, 0) + 1
        lines.append(f"  [{status:<4}] {r['name']:<20} {r['message']}")
    lines.append("")
    lines.append(
        f"Summary: {counts.get(OK, 0)} OK / {counts.get(WARN, 0)} WARN / {counts.get(FAIL, 0)} FAIL"
    )
    return "\n".join(lines)


def render_json(results: list[dict]) -> str:
    counts = {OK: 0, WARN: 0, FAIL: 0}
    for r in results:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    payload = {
        "repo_root": str(REPO),
        "platform": sys.platform,
        "checks": results,
        "summary": {
            "ok": counts.get(OK, 0),
            "warn": counts.get(WARN, 0),
            "fail": counts.get(FAIL, 0),
        },
    }
    return json.dumps(payload, indent=2)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit N07 wiring state.")
    parser.add_argument("--json", action="store_true", help="emit JSON instead of text")
    parser.add_argument("--fix", action="store_true", help="create missing runtime dirs")
    args = parser.parse_args(argv)

    try:
        results = run_audit(fix=args.fix)
    except Exception as e:  # noqa: BLE001
        print(f"[FAIL] audit aborted: {e}", file=sys.stderr)
        return 2

    output = render_json(results) if args.json else render_text(results)
    print(output)

    fails = sum(1 for r in results if r["status"] == FAIL)
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
