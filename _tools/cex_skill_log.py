#!/usr/bin/env python3
# -*- coding: ascii -*-
"""CEX Skill Log -- captures skill auto-fire telemetry.

Each skill in .claude/skills/ and .cex/skills/ calls this tool as its first
action via a Bash hook. Result: `.cex/runtime/skill_log.jsonl` parallel to
hook_log.jsonl, queryable by cex_runtime_health.py.

Usage:
  python _tools/cex_skill_log.py <skill_id> [--session SID] [--note TEXT]

Examples:
  python _tools/cex_skill_log.py intent_resolution
  python _tools/cex_skill_log.py council_on_high_score --note "score=9.8"

Env:
  CEX_NUCLEUS    -- nucleus the skill fired in (default n07)
  CEX_SESSION_ID -- session id (else random uuid hex8)

Never raises. Best-effort logging; failures are silent (tool runs in skill
hot path -- a logging crash must not block the user's work).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / ".cex" / "runtime" / "skill_log.jsonl"


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _session_id() -> str:
    return os.environ.get("CEX_SESSION_ID") or uuid.uuid4().hex[:8]


def log_fire(skill_id: str, note: str = "", session: str | None = None) -> int:
    """Append one line to skill_log.jsonl. Best-effort; never raises upward."""
    try:
        LOG.parent.mkdir(parents=True, exist_ok=True)
        entry = {
            "ts": _now_iso(),
            "skill": skill_id,
            "nucleus": os.environ.get("CEX_NUCLEUS", "n07"),
            "session": session or _session_id(),
        }
        if note:
            entry["note"] = note[:500]  # cap to keep log lines bounded
        with LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=True) + "\n")
        return 0
    except Exception:
        # Skill hot path: silent failure preserves user flow.
        return 0


def main(argv: list[str]) -> int:
    # Lazy import to keep this module fast for hot-path skill calls.
    try:
        from cex_agent_io import read_content
    except Exception:
        read_content = None  # graceful degradation

    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("skill_id", help="Skill identifier (filename stem)")
    parser.add_argument("--session", default=None, help="Session id (else env / random)")
    parser.add_argument("--note", default="",
                        help="Context note. Use '-' or @path/to/file or --stdin to avoid escape hell.")
    parser.add_argument("--stdin", action="store_true",
                        help="Read note from stdin (agent-IO convention)")
    args = parser.parse_args(argv)

    note = args.note
    if read_content is not None and (args.stdin or note == "-" or note.startswith("@")):
        note = read_content(args.note, stdin_flag=args.stdin)

    return log_fire(args.skill_id, note, args.session)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
