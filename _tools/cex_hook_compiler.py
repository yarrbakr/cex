#!/usr/bin/env python3
# -*- coding: ascii -*-
"""CEX Hook Compiler -- compile hook-kind artifacts into .claude/settings.json.

Closes the gap where the hook-builder produces typed specs but those specs
never become running hooks. This tool reads any artifact with frontmatter
`kind: hook` (naming `p04_hook_*.md`) and projects it into a settings entry.

Mapping (hook artifact -> settings.json):
  trigger_event      -> hook event ("post_tool_use" -> "PostToolUse")
  script_path        -> command
  timeout (ms)       -> timeout (seconds; rounded up)
  conditions[0]      -> matcher (Write|Edit|Bash|...)
  blocking           -> reflected in command exit-code (advisory)

Usage:
  python _tools/cex_hook_compiler.py --scope path/to/p04_hook_x.md --apply
  python _tools/cex_hook_compiler.py --scope N03_engineering/P04_tools/ --apply
  python _tools/cex_hook_compiler.py --validate-all
  python _tools/cex_hook_compiler.py --list
  python _tools/cex_hook_compiler.py --json
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from copy import deepcopy
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SETTINGS_JSON = ROOT / ".claude" / "settings.json"
HOOKS_NATIVE = ROOT / "_tools" / "cex_hooks_native.py"

# Map hook-kind trigger_event -> Claude Code settings.json event name
EVENT_MAP = {
    "post_tool_use": "PostToolUse",
    "pre_tool_use": "PreToolUse",
    "session_start": "SessionStart",
    "session_end": "SessionEnd",
    "user_prompt_submit": "UserPromptSubmit",
    "stop": "Stop",
    "subagent_stop": "SubagentStop",
    "pre_compact": "PreCompact",
    "post_compact": "PostCompact",
    "permission_request": "PermissionRequest",
    "notification": "Notification",
}

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def _parse_frontmatter(path: Path) -> dict | None:
    """Light yaml front-matter parse. Returns None if missing or malformed."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return None
    m = FRONTMATTER_RE.match(text)
    if not m:
        return None
    try:
        import yaml
        data = yaml.safe_load(m.group(1)) or {}
        if not isinstance(data, dict):
            return None
        return data
    except Exception:
        return None


def find_hook_artifacts(scope: Path | None = None) -> list[Path]:
    """Walk repo for files matching `p04_hook_*.md` with kind: hook."""
    base = scope if scope and scope.is_dir() else ROOT
    if scope and scope.is_file():
        return [scope]
    found: list[Path] = []
    for path in base.rglob("p04_hook_*.md"):
        # Skip archetypes (templates, not instances)
        parts = set(path.parts)
        if "archetypes" in parts or ".cex" in parts:
            continue
        fm = _parse_frontmatter(path)
        if fm and fm.get("kind") == "hook":
            found.append(path)
    return sorted(found)


def hook_to_settings_entry(fm: dict, source: str) -> dict | None:
    """Project a hook front-matter dict into a settings.json entry.

    Returns dict with {event, entry} where entry is the hooks-list element,
    or None if the artifact does not produce a runnable hook.
    """
    trigger = (fm.get("trigger_event") or "").lower().strip()
    event = EVENT_MAP.get(trigger)
    if not event:
        return None

    script = (fm.get("script_path") or "").strip()
    if not script:
        return None

    # Convert timeout from ms (artifact convention) to seconds (settings.json)
    timeout_ms = fm.get("timeout")
    timeout_s = 20  # safe default
    if isinstance(timeout_ms, (int, float)) and timeout_ms > 0:
        # Heuristic: > 1000 -> milliseconds, else seconds
        if timeout_ms > 1000:
            timeout_s = max(1, math.ceil(timeout_ms / 1000))
        else:
            timeout_s = max(1, int(timeout_ms))

    # Decide command: use script_path as-is for relative scripts under repo root
    cmd = script
    if not cmd.startswith("python ") and script.endswith(".py"):
        cmd = f"python {script}"

    hook_entry: dict[str, Any] = {
        "type": "command",
        "command": cmd,
        "timeout": timeout_s,
        "_source": source,
    }

    # Build matcher from first condition (Write|Edit|Bash|...)
    matcher = None
    conditions = fm.get("conditions")
    if isinstance(conditions, list) and conditions:
        first = str(conditions[0]).strip()
        if first and not first.startswith("{{"):
            matcher = first

    entry: dict[str, Any] = {"hooks": [hook_entry]}
    if matcher and event in ("PostToolUse", "PreToolUse"):
        entry = {"matcher": matcher, "hooks": [hook_entry]}

    return {"event": event, "entry": entry, "id": fm.get("id") or fm.get("name")}


def load_settings() -> dict:
    if not SETTINGS_JSON.exists():
        return {"hooks": {}}
    try:
        return json.loads(SETTINGS_JSON.read_text(encoding="utf-8"))
    except Exception:
        return {"hooks": {}}


def save_settings(data: dict) -> None:
    SETTINGS_JSON.parent.mkdir(parents=True, exist_ok=True)
    SETTINGS_JSON.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def merge_into_settings(settings: dict, event: str, entry: dict) -> bool:
    """Add entry to settings[hooks][event] unless an equivalent entry exists.

    Equivalence: same command + same matcher.
    Returns True if added, False if duplicate.
    """
    settings.setdefault("hooks", {})
    bucket = settings["hooks"].setdefault(event, [])
    new_cmds = {h.get("command") for h in entry.get("hooks", [])}
    new_matcher = entry.get("matcher")
    for existing in bucket:
        existing_cmds = {h.get("command") for h in existing.get("hooks", [])}
        if (existing.get("matcher") == new_matcher
                and existing_cmds == new_cmds):
            return False
    bucket.append(entry)
    return True


def compile_one(path: Path, apply: bool) -> dict:
    fm = _parse_frontmatter(path)
    if not fm:
        return {"path": str(path), "status": "skip",
                "reason": "no frontmatter or malformed"}
    if fm.get("kind") != "hook":
        return {"path": str(path), "status": "skip",
                "reason": f"kind={fm.get('kind')} (not hook)"}
    projected = hook_to_settings_entry(fm, source=str(path.relative_to(ROOT)))
    if not projected:
        return {"path": str(path), "status": "invalid",
                "reason": "missing trigger_event or script_path"}

    if not apply:
        return {"path": str(path), "status": "preview",
                "event": projected["event"], "entry": projected["entry"]}

    settings = load_settings()
    added = merge_into_settings(settings, projected["event"], projected["entry"])
    if added:
        save_settings(settings)
        return {"path": str(path), "status": "added",
                "event": projected["event"], "id": projected["id"]}
    return {"path": str(path), "status": "duplicate",
            "event": projected["event"], "id": projected["id"]}


def validate_all(scope: Path | None = None) -> dict:
    paths = find_hook_artifacts(scope)
    valid: list[dict] = []
    invalid: list[dict] = []
    for p in paths:
        fm = _parse_frontmatter(p)
        if not fm:
            invalid.append({"path": str(p), "reason": "no frontmatter"})
            continue
        if fm.get("kind") != "hook":
            invalid.append({"path": str(p),
                            "reason": f"kind={fm.get('kind')}"})
            continue
        projected = hook_to_settings_entry(fm, source=str(p.relative_to(ROOT)))
        if not projected:
            invalid.append({"path": str(p),
                            "reason": "missing trigger_event/script_path"})
            continue
        valid.append({"path": str(p),
                      "event": projected["event"],
                      "id": projected["id"]})
    return {"total": len(paths), "valid": valid, "invalid": invalid,
            "valid_count": len(valid), "invalid_count": len(invalid)}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compile kind=hook artifacts into .claude/settings.json.",
    )
    parser.add_argument("--scope", default=None,
                        help="Single hook artifact path or directory to scan")
    parser.add_argument("--apply", action="store_true",
                        help="Write changes (default: preview only)")
    parser.add_argument("--validate-all", action="store_true",
                        help="Validate every hook artifact in repo")
    parser.add_argument("--list", action="store_true",
                        help="List discovered hook artifacts")
    parser.add_argument("--json", action="store_true",
                        help="JSON output")
    args = parser.parse_args()

    if args.validate_all:
        report = validate_all(Path(args.scope) if args.scope else None)
        if args.json:
            print(json.dumps(report))
        else:
            print(f"=== Hook Artifacts Validation ===")
            print(f"Total: {report['total']} | "
                  f"Valid: {report['valid_count']} | "
                  f"Invalid: {report['invalid_count']}")
            for item in report["valid"]:
                print(f"  [OK] {item['path']} -> {item['event']}")
            for item in report["invalid"]:
                print(f"  [FAIL] {item['path']}: {item['reason']}")
        return 0 if report["invalid_count"] == 0 else 1

    scope_path = Path(args.scope).resolve() if args.scope else None
    paths = find_hook_artifacts(scope_path)

    if args.list:
        if args.json:
            print(json.dumps([str(p) for p in paths]))
        else:
            for p in paths:
                print(p)
        return 0

    if not paths:
        msg = "No hook artifacts found."
        if args.json:
            print(json.dumps({"status": "no-hooks", "results": []}))
        else:
            print(msg)
        return 0

    results = [compile_one(p, args.apply) for p in paths]
    if args.json:
        print(json.dumps({"applied": args.apply, "results": results}))
    else:
        mode = "APPLY" if args.apply else "PREVIEW"
        print(f"=== Hook Compile ({mode}) ===")
        for r in results:
            status = r.get("status", "?").upper()
            event = r.get("event", "")
            print(f"  [{status}] {r.get('path')} {('-> ' + event) if event else ''}")
            if r.get("reason"):
                print(f"      reason: {r['reason']}")
    return 0


if __name__ == "__main__":
    try:
        from cex_agent_io import wrap_main

        def _main_wrapper(argv):
            sys.argv = [sys.argv[0]] + argv
            return main()

        sys.exit(wrap_main(_main_wrapper, sys.argv[1:], label="cex_hook_compiler"))
    except ImportError:
        sys.exit(main())
