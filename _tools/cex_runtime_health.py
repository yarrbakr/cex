#!/usr/bin/env python3
# -*- coding: ascii -*-
"""CEX Runtime Health -- single dashboard rolling up 5 telemetry layers.

Aggregates and prints health for: hook fan-out, boot pipeline, 8F compliance,
skill auto-fire, cost tracking. Answers "is autowire actually doing the work?"
in one command.

Subcommands:
  status   -- print one-screen health report (default)
  json     -- emit JSON for downstream tools / dashboards
  watch    -- poll every N seconds (advisory; use a cron for production)

Flag form (back-compat):
  --status, --json, --days N, --watch INTERVAL
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOOK_LOG = ROOT / ".cex" / "runtime" / "hook_log.jsonl"
BOOT_LOG = ROOT / ".cex" / "runtime" / "boot_log.jsonl"
SKILL_LOG = ROOT / ".cex" / "runtime" / "skill_log.jsonl"
F8_STATE = ROOT / ".cex" / "runtime" / "8f_state"
COST_LOG = ROOT / ".cex" / "runtime" / "cost_log.jsonl"

EXPECTED_F = ("F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8")
TARGET_8F_COMPLIANCE = 0.80


def _iter_jsonl(path: Path, since: datetime | None = None) -> list[dict]:
    if not path.exists():
        return []
    out = []
    cutoff_ts = since.timestamp() if since else None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
        except Exception:
            continue
        if cutoff_ts is not None:
            ts = entry.get("ts")
            if isinstance(ts, str):
                try:
                    et = datetime.fromisoformat(ts.replace("Z", "+00:00"))
                    if et.timestamp() < cutoff_ts:
                        continue
                except Exception:
                    pass
            elif isinstance(ts, (int, float)):
                if ts < cutoff_ts:
                    continue
        out.append(entry)
    return out


def hook_layer(days: int) -> dict:
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    rows = _iter_jsonl(HOOK_LOG, since=cutoff)
    by_event = Counter(r.get("event", "?") for r in rows)
    return {
        "total": len(rows),
        "events": dict(by_event),
        "degraded": sum(1 for r in rows if r.get("payload", {}).get("degraded")),
    }


def boot_layer(days: int) -> dict:
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    rows = _iter_jsonl(BOOT_LOG, since=cutoff)
    resolves = [r for r in rows if r.get("event") == "resolve"]
    cache_hits = [r for r in rows if r.get("event") == "cache_hit"]
    errors = [r for r in rows if "error" in (r.get("event") or "")]
    by_nucleus = Counter(r.get("nucleus", "?") for r in resolves)
    return {
        "resolves": len(resolves),
        "cache_hits": len(cache_hits),
        "errors": len(errors),
        "by_nucleus": dict(by_nucleus),
    }


def f8_layer() -> dict:
    """Reads .cex/runtime/8f_state/*.json. Reports compliance percentage."""
    if not F8_STATE.exists():
        return {"sessions": 0, "complete": 0, "compliance": 0.0,
                "target": TARGET_8F_COMPLIANCE}
    sessions = list(F8_STATE.glob("*.json"))
    complete = 0
    for s in sessions:
        try:
            d = json.loads(s.read_text(encoding="utf-8"))
            stages = set((d.get("stages") or {}).keys())
            if all(f in stages for f in EXPECTED_F):
                complete += 1
        except Exception:
            continue
    compliance = (complete / len(sessions)) if sessions else 0.0
    return {
        "sessions": len(sessions),
        "complete": complete,
        "compliance": round(compliance, 3),
        "target": TARGET_8F_COMPLIANCE,
    }


def skill_layer(days: int) -> dict:
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    rows = _iter_jsonl(SKILL_LOG, since=cutoff)
    by_skill = Counter(r.get("skill", "?") for r in rows)
    return {
        "total": len(rows),
        "by_skill": dict(by_skill.most_common(8)),
    }


def cost_layer(days: int) -> dict:
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    rows = _iter_jsonl(COST_LOG, since=cutoff)
    total_usd = sum(float(r.get("usd", 0) or 0) for r in rows)
    by_provider = defaultdict(float)
    for r in rows:
        by_provider[r.get("provider", "?")] += float(r.get("usd", 0) or 0)
    return {
        "calls": len(rows),
        "total_usd": round(total_usd, 4),
        "by_provider": {k: round(v, 4) for k, v in by_provider.items()},
    }


def collect(days: int) -> dict:
    return {
        "ts": datetime.now(timezone.utc).isoformat(),
        "window_days": days,
        "hook": hook_layer(days),
        "boot": boot_layer(days),
        "f8": f8_layer(),
        "skill": skill_layer(days),
        "cost": cost_layer(days),
    }


def _verdict(report: dict) -> tuple[str, list[str]]:
    """Return (status, warnings_list). status in {GREEN, YELLOW, RED}."""
    warnings = []
    if report["hook"]["total"] == 0:
        warnings.append("hook fan-out: 0 events (autowire inactive?)")
    if report["boot"]["resolves"] == 0:
        warnings.append("boot pipeline: 0 resolves")
    f8 = report["f8"]
    if f8["sessions"] > 0 and f8["compliance"] < f8["target"]:
        warnings.append(f"8F compliance: {f8['compliance']*100:.1f}% < target {f8['target']*100:.0f}%")
    if report["skill"]["total"] == 0:
        warnings.append("skill auto-fire: 0 events (PreToolUse Skill matcher wired?)")

    if not warnings:
        return ("GREEN", warnings)
    if len(warnings) >= 3:
        return ("RED", warnings)
    return ("YELLOW", warnings)


def print_report(report: dict) -> None:
    print("=== CEX Runtime Health ===")
    print(f"  Window: last {report['window_days']} day(s)")
    print()

    h = report["hook"]
    print(f"  Hook fan-out:    {h['total']:>6} events", end="")
    if h["events"]:
        top = sorted(h["events"].items(), key=lambda x: -x[1])[:3]
        sample = ", ".join(f"{k}={v}" for k, v in top)
        print(f"  ({sample})")
    else:
        print()
    if h["degraded"]:
        print(f"                   {h['degraded']:>6} degraded sub-steps")

    b = report["boot"]
    print(f"  Boot pipeline:   {b['resolves']:>6} resolves  "
          f"(cache_hit {b['cache_hits']}, errors {b['errors']})")

    f8 = report["f8"]
    pct = f8["compliance"] * 100
    print(f"  8F compliance:   {pct:>5.1f}%  ({f8['complete']}/{f8['sessions']} sessions)  "
          f"target {f8['target']*100:.0f}%")

    s = report["skill"]
    print(f"  Skill auto-fire: {s['total']:>6} invocations", end="")
    if s["by_skill"]:
        top = list(s["by_skill"].items())[:3]
        sample = ", ".join(f"{k}={v}" for k, v in top)
        print(f"  ({sample})")
    else:
        print()

    c = report["cost"]
    print(f"  Cost (provider): {c['calls']:>6} calls   ${c['total_usd']:.4f}")

    print()
    verdict, warns = _verdict(report)
    if verdict == "GREEN":
        print("  [OK] All telemetry layers active.")
    else:
        print(f"  [{verdict}] {len(warns)} concern(s):")
        for w in warns:
            print(f"    - {w}")


def watch_loop(interval: int, days: int) -> int:
    print(f"=== watch every {interval}s (Ctrl+C to stop) ===")
    try:
        while True:
            os.system("cls" if os.name == "nt" else "clear")
            print_report(collect(days))
            time.sleep(interval)
    except KeyboardInterrupt:
        return 0


VERB_HELP = {
    "status": "Print one-screen health report rolling 5 telemetry layers (hook, "
              "boot, 8F compliance, skill auto-fire, cost). Verdict: GREEN/YELLOW/RED "
              "with concerns enumerated. Use --days N to set window (default 7).",
    "json":   "Emit collected metrics as a JSON object. Same data as `status`, "
              "machine-readable. Pipe to jq or another tool. Use --days for window.",
    "watch":  "Refresh `status` every 30 seconds (or pass --watch SEC for a custom "
              "interval). Ctrl+C to exit. For production, prefer a cron pulling "
              "`json` instead.",
}


def main(argv: list[str]) -> int:
    try:
        from cex_agent_io import maybe_print_verb_help
        if maybe_print_verb_help(argv, VERB_HELP):
            return 0
    except ImportError:
        pass
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("verb", nargs="?", default="status",
                        choices=("status", "json", "watch"),
                        help="Subcommand (default: status). Try `tool <verb> --help` for details.")
    parser.add_argument("--status", action="store_true", help="Alias for `status`")
    parser.add_argument("--json", action="store_true", help="Alias for `json`")
    parser.add_argument("--watch", type=int, metavar="SEC", help="Watch loop, refresh every SEC seconds")
    parser.add_argument("--days", type=int, default=7, help="Window in days (default 7)")
    args = parser.parse_args(argv)

    # Flag form takes precedence
    if args.watch is not None:
        return watch_loop(args.watch, args.days)
    if args.json:
        print(json.dumps(collect(args.days), indent=2))
        return 0
    if args.status:
        print_report(collect(args.days))
        return 0

    # Positional
    if args.verb == "json":
        print(json.dumps(collect(args.days), indent=2))
        return 0
    if args.verb == "watch":
        return watch_loop(30, args.days)
    print_report(collect(args.days))
    return 0


if __name__ == "__main__":
    try:
        from cex_agent_io import wrap_main
        sys.exit(wrap_main(main, sys.argv[1:], label="runtime_health"))
    except ImportError:
        sys.exit(main(sys.argv[1:]))
