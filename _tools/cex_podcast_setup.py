#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cex_podcast_setup -- preflight validator for the /podcast skill stack.

Probes edge-tts, Obsidian + Advanced URI, vault resolution, runtime config,
output dir, interview scripts, platform, and PowerShell MediaPlayer. Drives
the `/podcast setup` subcommand declared in .claude/skills/podcast.md.

Contract: N05_operations/P06_schema/p06_val_podcast_setup.md
Config:   .cex/config/podcast_config.yaml (schema in p09_ec_podcast.md)
Runtime:  _tools/cex_say_show.py (the tool this validates)
Skill:    .claude/skills/podcast.md (the contract this serves)

Usage:
    python _tools/cex_podcast_setup.py             # human-readable
    python _tools/cex_podcast_setup.py --json       # machine-readable
    python _tools/cex_podcast_setup.py --fix        # auto-fix supported items
    python _tools/cex_podcast_setup.py --config PATH

Exit codes:
    0  all checks OK or only warnings
    1  one or more error-severity checks failed
    2  validator itself crashed (uncaught exception)

ASCII source per .claude/rules/ascii-code-rule.md.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

# Shared Obsidian utility (cross-OS detection: Windows/Mac/Linux).
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cex_obsidian_util import find_obsidian_executable, is_obsidian_running  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG = ROOT / ".cex" / "config" / "podcast_config.yaml"
SAY_SHOW = ROOT / "_tools" / "cex_say_show.py"
COMMUNITY_PLUGINS = ROOT / ".obsidian" / "community-plugins.json"
ADVANCED_URI_ID = "obsidian-advanced-uri"

OK = "OK"
WARN = "WARN"
FAIL = "FAIL"


class Result:
    def __init__(self, name, status, detail="", fix_cmd=None, severity="info"):
        self.name = name
        self.status = status      # OK | WARN | FAIL
        self.detail = detail
        self.fix_cmd = fix_cmd    # shell string or None
        self.severity = severity  # error | warning | info

    def to_dict(self):
        d = {
            "category": "PODCAST",
            "name": self.name,
            "status": self.status,
            "severity": self.severity,
            "detail": self.detail,
        }
        if self.fix_cmd:
            d["fix_cmd"] = self.fix_cmd
        return d

    def display(self):
        tag = {"OK": "[OK]", "WARN": "[WARN]", "FAIL": "[FAIL]"}[self.status]
        return "  %s %s -- %s" % (tag, self.name, self.detail)


# ---------- helpers ----------

def load_config(path):
    if not path.exists():
        return None, "config file missing: %s" % path
    try:
        import yaml
        with open(str(path), "r", encoding="utf-8") as fh:
            data = yaml.safe_load(fh) or {}
        if not isinstance(data, dict):
            return None, "config is not a dict"
        return data, ""
    except ImportError:
        return None, "PyYAML not installed (pip install pyyaml)"
    except Exception as e:
        return None, "parse error: %s" % str(e)[:120]


def detect_vault(start, max_levels=8):
    cur = start.resolve()
    for _ in range(max_levels):
        if (cur / ".obsidian").is_dir():
            return cur.name
        if cur.parent == cur:
            break
        cur = cur.parent
    return None


# ---------- individual checks ----------

def check_edge_tts():
    try:
        import edge_tts  # noqa: F401
        return Result("edge_tts_import", OK,
                      "edge-tts importable", severity="error")
    except ImportError:
        return Result("edge_tts_import", FAIL,
                      "edge-tts not installed",
                      fix_cmd="pip install edge-tts",
                      severity="error")


def check_say_show():
    if SAY_SHOW.exists():
        return Result("say_show_tool", OK,
                      "_tools/cex_say_show.py present", severity="error")
    return Result("say_show_tool", FAIL,
                  "_tools/cex_say_show.py missing",
                  fix_cmd="git checkout _tools/cex_say_show.py",
                  severity="error")


def check_config(config_path):
    data, err = load_config(config_path)
    if data is None:
        return Result("podcast_config", FAIL,
                      err, severity="error")
    needed = ["voices", "output_dir"]
    missing = [k for k in needed if k not in data]
    if missing:
        return Result("podcast_config", FAIL,
                      "config missing keys: %s" % ", ".join(missing),
                      severity="error")
    return Result("podcast_config", OK,
                  "%s parses (%d top-level keys)" % (
                      config_path.relative_to(ROOT), len(data)),
                  severity="error")


def check_obsidian_executable():
    """Cross-OS Obsidian binary lookup via shared util.

    Replaces the old Windows-only Test-Path approach: uses
    cex_obsidian_util.find_obsidian_executable() so Mac/Linux installs
    are recognized too.
    """
    exe = find_obsidian_executable()
    running = is_obsidian_running()
    if exe:
        state = "running" if running else "installed"
        return Result("obsidian_executable", OK,
                      "%s (%s)" % (exe, state),
                      severity="warning")
    if running:
        return Result("obsidian_executable", WARN,
                      "process running but executable path not resolvable",
                      severity="warning")
    return Result("obsidian_executable", WARN,
                  "Obsidian not found via PATH/standard locations",
                  fix_cmd="install from https://obsidian.md",
                  severity="warning")


def check_advanced_uri():
    if not COMMUNITY_PLUGINS.exists():
        return Result("advanced_uri_plugin", WARN,
                      "%s missing (Obsidian community plugins not configured)"
                      % COMMUNITY_PLUGINS.relative_to(ROOT),
                      severity="warning")
    try:
        with open(str(COMMUNITY_PLUGINS), "r", encoding="utf-8") as fh:
            plugins = json.load(fh)
        if isinstance(plugins, list) and ADVANCED_URI_ID in plugins:
            return Result("advanced_uri_plugin", OK,
                          "%s registered" % ADVANCED_URI_ID,
                          severity="warning")
        return Result("advanced_uri_plugin", WARN,
                      "%s not in community-plugins.json" % ADVANCED_URI_ID,
                      severity="warning")
    except Exception as e:
        return Result("advanced_uri_plugin", WARN,
                      "community-plugins.json parse error: %s" % str(e)[:80],
                      severity="warning")


def check_vault(config):
    cfg_name = (config or {}).get("vault_name") or ""
    env_name = os.environ.get("CEX_VAULT_NAME", "")
    detected = detect_vault(ROOT)
    name = cfg_name or env_name or detected
    if name:
        source = "config" if cfg_name else ("env" if env_name else "auto-detect")
        return Result("vault_name", OK,
                      "vault: %s (source: %s)" % (name, source),
                      severity="error")
    return Result("vault_name", FAIL,
                  "no vault_name in config, no CEX_VAULT_NAME env, no .obsidian/ found",
                  fix_cmd="set CEX_VAULT_NAME or edit podcast_config.yaml",
                  severity="error")


def check_output_dir(config, fix_mode):
    rel = (config or {}).get("output_dir") or "_courses/video_series/produced"
    out = ROOT / rel
    if out.is_dir() and os.access(str(out), os.W_OK):
        return Result("output_dir", OK,
                      "%s writable" % rel, severity="error")
    if fix_mode:
        try:
            out.mkdir(parents=True, exist_ok=True)
            if os.access(str(out), os.W_OK):
                return Result("output_dir", OK,
                              "%s created" % rel, severity="error")
        except Exception as e:
            return Result("output_dir", FAIL,
                          "mkdir failed: %s" % str(e)[:80],
                          severity="error")
    return Result("output_dir", FAIL,
                  "%s missing or not writable" % rel,
                  fix_cmd="mkdir -p %s" % rel,
                  severity="error")


def check_interview_scripts(config):
    rel = (config or {}).get("interview_dir") or "_courses/video_series/interview"
    d = ROOT / rel
    if not d.is_dir():
        return Result("interview_scripts", WARN,
                      "%s missing" % rel,
                      fix_cmd="run /podcast new <topic>",
                      severity="warning")
    scripts = sorted(d.glob("int_ep*.md"))
    if scripts:
        return Result("interview_scripts", OK,
                      "%d interview script(s) in %s" % (len(scripts), rel),
                      severity="warning")
    return Result("interview_scripts", WARN,
                  "no int_ep*.md scripts in %s" % rel,
                  fix_cmd="run /podcast new <topic>",
                  severity="warning")


def check_platform():
    if sys.platform == "win32":
        return Result("platform", OK,
                      "Windows -- /podcast play supported", severity="warning")
    return Result("platform", WARN,
                  "%s -- /podcast play is Windows-only (DP3); list/new/setup work"
                  % sys.platform,
                  severity="warning")


def check_powershell_mediaplayer():
    if sys.platform != "win32":
        return Result("ps_mediaplayer", WARN,
                      "skipped (non-Windows)", severity="warning")
    if not shutil.which("powershell"):
        return Result("ps_mediaplayer", FAIL,
                      "powershell not on PATH",
                      fix_cmd="install Windows PowerShell 5.1+",
                      severity="error")
    probe = (
        "Add-Type -AssemblyName presentationCore; "
        "[void](New-Object System.Windows.Media.MediaPlayer); "
        "Write-Output OK"
    )
    try:
        r = subprocess.run(
            ["powershell", "-NoProfile", "-Command", probe],
            capture_output=True, text=True, timeout=15,
        )
        if r.returncode == 0 and "OK" in (r.stdout or ""):
            return Result("ps_mediaplayer", OK,
                          "PowerShell MediaPlayer loadable", severity="error")
        return Result("ps_mediaplayer", FAIL,
                      "MediaPlayer load failed: %s" % (r.stderr or r.stdout)[:80],
                      severity="error")
    except Exception as e:
        return Result("ps_mediaplayer", FAIL,
                      "probe failed: %s" % str(e)[:80],
                      severity="error")


def check_voice_catalog():
    try:
        import asyncio
        import edge_tts
        voices = asyncio.run(edge_tts.list_voices())
        if voices:
            return Result("voice_catalog", OK,
                          "edge-tts voice catalog: %d voices reachable"
                          % len(voices),
                          severity="warning")
        return Result("voice_catalog", WARN,
                      "edge-tts returned empty voice list",
                      severity="warning")
    except ImportError:
        return Result("voice_catalog", WARN,
                      "skipped (edge-tts not importable)",
                      severity="warning")
    except Exception as e:
        return Result("voice_catalog", WARN,
                      "voice list unreachable: %s" % str(e)[:80],
                      severity="warning")


# ---------- auto-fix ----------

def apply_fixes(results):
    fixed = 0
    for r in results:
        if r.status == OK or not r.fix_cmd:
            continue
        cmd = r.fix_cmd
        if cmd.startswith("pip install"):
            pkg = cmd.split()[-1]
            rr = subprocess.run(
                [sys.executable, "-m", "pip", "install", pkg],
                capture_output=True, text=True, timeout=180,
            )
            if rr.returncode == 0:
                print("  [FIXED] %s" % cmd)
                fixed += 1
            else:
                print("  [SKIP]  %s failed: %s" % (cmd, (rr.stderr or "")[:80]))
        elif cmd.startswith("mkdir -p "):
            target = ROOT / cmd[len("mkdir -p "):].strip()
            try:
                target.mkdir(parents=True, exist_ok=True)
                print("  [FIXED] mkdir -p %s" % target.relative_to(ROOT))
                fixed += 1
            except Exception as e:
                print("  [SKIP]  mkdir failed: %s" % str(e)[:80])
        else:
            print("  [SKIP]  manual: %s" % cmd)
    return fixed


# ---------- main ----------

def run_all(config_path, fix_mode):
    cfg, _ = load_config(config_path) if config_path.exists() else (None, "")
    checks = [
        check_edge_tts(),
        check_say_show(),
        check_config(config_path),
        check_obsidian_executable(),
        check_advanced_uri(),
        check_vault(cfg),
        check_output_dir(cfg, fix_mode),
        check_interview_scripts(cfg),
        check_platform(),
        check_powershell_mediaplayer(),
        check_voice_catalog(),
    ]
    return checks


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="cex_podcast_setup",
        description=("Preflight validator for /podcast (edge-tts + Obsidian "
                     "Advanced URI). Contract: p06_val_podcast_setup."),
    )
    p.add_argument("--json", action="store_true", help="machine-readable output")
    p.add_argument("--fix", action="store_true", help="auto-fix supported failures")
    p.add_argument("--config", default=str(DEFAULT_CONFIG),
                   help="podcast_config.yaml path (default: .cex/config/podcast_config.yaml)")
    args = p.parse_args(argv)

    config_path = Path(args.config)
    try:
        results = run_all(config_path, args.fix)
        if args.fix:
            apply_fixes(results)
            results = run_all(config_path, False)  # re-probe after fixes
    except Exception as e:
        print("[FATAL] validator crashed: %s" % e, file=sys.stderr)
        return 2

    if args.json:
        out = {
            "category": "PODCAST",
            "checks": [r.to_dict() for r in results],
        }
        out["summary"] = {
            "ok":   sum(1 for r in results if r.status == OK),
            "warn": sum(1 for r in results if r.status == WARN),
            "fail": sum(1 for r in results if r.status == FAIL),
        }
        print(json.dumps(out, indent=2))
    else:
        print("=== /podcast setup ===")
        for r in results:
            print(r.display())
        ok = sum(1 for r in results if r.status == OK)
        warn = sum(1 for r in results if r.status == WARN)
        fail = sum(1 for r in results if r.status == FAIL)
        print("---")
        print("Summary: %d OK, %d WARN, %d FAIL" % (ok, warn, fail))

    errors = [r for r in results if r.status == FAIL and r.severity == "error"]
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
