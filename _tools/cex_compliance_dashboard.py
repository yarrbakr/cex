#!/usr/bin/env python3
# -*- coding: ascii -*-
"""CEX Compliance Dashboard -- single-file HTML rolling 8F + cost + skill data.

Renders the same 5 telemetry layers as cex_runtime_health.py but as a
self-contained HTML page (no external CDN, no JS framework). Open the
generated file in a browser to see charts.

Subcommands:
  build  -- write .cex/runtime/dashboard.html (default)
  open   -- write + launch in default browser
  stdout -- emit HTML to stdout (for piping)

Flag form (back-compat):
  --build, --open, --stdout, --output PATH, --days N
"""
from __future__ import annotations

import argparse
import html
import json
import os
import sys
import webbrowser
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = ROOT / ".cex" / "runtime" / "dashboard.html"

# Reuse runtime_health collector if available
sys.path.insert(0, str(ROOT / "_tools"))
try:
    from cex_runtime_health import collect as collect_health  # type: ignore
except Exception:
    collect_health = None  # type: ignore


def _bar(label: str, value: int, total: int, color: str = "#4a90e2") -> str:
    pct = (value / total * 100) if total else 0
    safe_label = html.escape(label)
    return f"""
    <div class="row">
      <div class="lbl">{safe_label}</div>
      <div class="bar"><div class="fill" style="width:{pct:.1f}%;background:{color}"></div></div>
      <div class="val">{value} ({pct:.1f}%)</div>
    </div>"""


def _gauge(pct: float, target: float, label: str) -> str:
    color = "#4caf50" if pct >= target * 100 else ("#ff9800" if pct >= target * 50 else "#e74c3c")
    safe_label = html.escape(label)
    return f"""
    <div class="gauge">
      <div class="gauge-label">{safe_label}</div>
      <div class="gauge-value" style="color:{color}">{pct:.1f}%</div>
      <div class="gauge-target">target {target*100:.0f}%</div>
    </div>"""


def render_html(report: dict) -> str:
    h = report["hook"]
    b = report["boot"]
    f8 = report["f8"]
    s = report["skill"]
    c = report["cost"]

    hook_total = max(h["total"], 1)
    hook_bars = "".join(
        _bar(k, v, hook_total)
        for k, v in sorted(h["events"].items(), key=lambda x: -x[1])[:8]
    )
    skill_total = max(s["total"], 1)
    skill_bars = "".join(
        _bar(k, v, skill_total, "#9b59b6")
        for k, v in s["by_skill"].items()
    )
    nucleus_total = max(sum(b["by_nucleus"].values()), 1)
    nucleus_bars = "".join(
        _bar(k, v, nucleus_total, "#e67e22")
        for k, v in sorted(b["by_nucleus"].items(), key=lambda x: -x[1])
    )

    f8_pct = f8["compliance"] * 100
    cost_str = f"${c['total_usd']:.4f}"
    ts = report.get("ts", datetime.now(timezone.utc).isoformat())
    days = report["window_days"]

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>CEX Compliance Dashboard</title>
<style>
* {{ box-sizing:border-box; }}
body {{ font:14px/1.5 -apple-system,Segoe UI,sans-serif; max-width:980px;
       margin:30px auto; padding:0 20px; color:#222; background:#f7f8fa; }}
header {{ border-bottom:2px solid #e1e4e8; padding-bottom:12px; margin-bottom:24px; }}
h1 {{ margin:0; font-size:24px; }}
.subtitle {{ color:#666; font-size:13px; margin-top:4px; }}
.grid {{ display:grid; grid-template-columns:1fr 1fr 1fr 1fr; gap:14px; margin-bottom:24px; }}
.card {{ background:white; border:1px solid #e1e4e8; border-radius:6px; padding:16px; }}
.card h2 {{ margin:0 0 12px 0; font-size:13px; color:#586069; text-transform:uppercase; letter-spacing:0.5px; }}
.metric {{ font-size:30px; font-weight:600; color:#222; }}
.metric .unit {{ font-size:14px; color:#666; font-weight:normal; margin-left:4px; }}
.section {{ background:white; border:1px solid #e1e4e8; border-radius:6px; padding:18px;
           margin-bottom:18px; }}
.section h2 {{ margin:0 0 14px 0; font-size:15px; }}
.row {{ display:grid; grid-template-columns:160px 1fr 110px; gap:10px; align-items:center;
        margin-bottom:6px; font-size:13px; }}
.lbl {{ color:#444; }}
.bar {{ background:#eef0f3; height:14px; border-radius:7px; overflow:hidden; }}
.fill {{ height:100%; }}
.val {{ text-align:right; color:#666; font-variant-numeric:tabular-nums; }}
.gauge {{ text-align:center; }}
.gauge-label {{ font-size:12px; color:#586069; text-transform:uppercase; }}
.gauge-value {{ font-size:32px; font-weight:600; margin-top:4px; }}
.gauge-target {{ font-size:11px; color:#888; }}
footer {{ margin-top:30px; color:#999; font-size:11px; text-align:center; }}
</style></head><body>
<header>
  <h1>CEX Compliance Dashboard</h1>
  <div class="subtitle">Window: last {days} day(s) -- generated {html.escape(ts)}</div>
</header>

<div class="grid">
  <div class="card">
    <h2>Hook Events</h2>
    <div class="metric">{h['total']:,}<span class="unit">total</span></div>
  </div>
  <div class="card">
    <h2>Boot Resolves</h2>
    <div class="metric">{b['resolves']:,}<span class="unit">cache_hit {b['cache_hits']}</span></div>
  </div>
  <div class="card">
    <h2>Skill Fires</h2>
    <div class="metric">{s['total']:,}</div>
  </div>
  <div class="card">
    <h2>Cost</h2>
    <div class="metric">{cost_str}<span class="unit">{c['calls']} calls</span></div>
  </div>
</div>

<div class="section">
  <h2>8F Compliance</h2>
  {_gauge(f8_pct, f8['target'], f"{f8['complete']}/{f8['sessions']} sessions complete")}
</div>

<div class="section">
  <h2>Hook events by type</h2>
  {hook_bars or "<em>No events.</em>"}
</div>

<div class="section">
  <h2>Skill auto-fire by skill</h2>
  {skill_bars if s['by_skill'] else "<em>No skill fires recorded.</em>"}
</div>

<div class="section">
  <h2>Boot resolves by nucleus</h2>
  {nucleus_bars if b['by_nucleus'] else "<em>No boot resolves.</em>"}
</div>

<footer>cex_compliance_dashboard.py -- v1.2.0</footer>
</body></html>
"""


def build(output: Path, days: int, verbose: bool = True) -> int:
    if collect_health is None:
        print("[FAIL] cex_runtime_health not importable; cannot collect data.",
              file=sys.stderr)
        return 1
    report = collect_health(days)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_html(report), encoding="utf-8")
    if verbose:
        print(f"[OK] Wrote {output}")
        # Single-line summary
        h = report["hook"]
        f8 = report["f8"]
        print(f"     {h['total']} hook events / {report['boot']['resolves']} boot resolves / "
              f"{f8['compliance']*100:.0f}% 8F compliance")
    return 0


VERB_HELP = {
    "build":  "Render the dashboard to .cex/runtime/dashboard.html (or --output PATH). "
              "Self-contained HTML, no external CDN. Reuses cex_runtime_health.collect().",
    "open":   "Same as `build` but launches the file in the default browser via "
              "webbrowser.open(). Convenient for local inspection.",
    "stdout": "Emit the rendered HTML to stdout (no file). Pipe to a server or "
              "static-site uploader. Useful for CI-driven dashboard hosting.",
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
    parser.add_argument("verb", nargs="?", default="build",
                        choices=("build", "open", "stdout"),
                        help="Subcommand (default: build). Try `tool <verb> --help`.")
    parser.add_argument("--build", action="store_true", help="Alias for `build`")
    parser.add_argument("--open", action="store_true", help="Alias for `open`")
    parser.add_argument("--stdout", action="store_true", help="Alias for `stdout`")
    parser.add_argument("--output", default=str(DEFAULT_OUTPUT),
                        help=f"Output path (default {DEFAULT_OUTPUT.relative_to(ROOT)})")
    parser.add_argument("--days", type=int, default=7, help="Window in days (default 7)")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)

    output = Path(args.output)
    if not output.is_absolute():
        output = ROOT / output

    do_open = args.open or args.verb == "open"
    do_stdout = args.stdout or args.verb == "stdout"

    if do_stdout:
        if collect_health is None:
            return 1
        print(render_html(collect_health(args.days)))
        return 0

    rc = build(output, args.days, verbose=not args.quiet)
    if rc != 0:
        return rc

    if do_open:
        try:
            webbrowser.open(output.as_uri())
        except Exception as exc:
            print(f"[WARN] could not open browser: {exc}")
    return 0


if __name__ == "__main__":
    try:
        from cex_agent_io import wrap_main
        sys.exit(wrap_main(main, sys.argv[1:], label="compliance_dashboard"))
    except ImportError:
        sys.exit(main(sys.argv[1:]))
