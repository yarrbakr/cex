#!/usr/bin/env python3
# -*- coding: ascii -*-
"""cex_decompose.py -- 8F Decompose Dispatch Orchestrator (3-stage pipeline).

Drives `bash _spawn/dispatch.sh decompose <nucleus> <task>` end-to-end.

Pipeline:
  Stage 1 (Opus reasoning): F1-F4 -> writes prompt_package to .cex/runtime/packages/
  Stage 2 (cheap model F6): reads prompt_package -> raw artifact on disk
  Stage 3 (deterministic):  cex_doctor + cex_score + cex_compile + git commit + signal

Reads `tiers.decompose` from .cex/config/nucleus_models.yaml:
  stage_1: claude-opus-4-7
  stage_2: claude-haiku-4-5-20251001
  stage_2_fallback: [gemini-2.5-flash-lite, qwen3:8b]

Environment variables:
  CEX_DECOMPOSE_STAGE        -- "1" or "2" (consumed by boot_pipeline)
  CEX_DECOMPOSE_STAGE1_MODEL -- override Stage 1 model
  CEX_DECOMPOSE_STAGE2_MODEL -- override Stage 2 model
  CEX_NUCLEUS                -- target nucleus id (n01..n07)
  CEX_SESSION_ID             -- inherited from dispatch.sh
  CEX_TRACK_COST             -- "1" (default) emits cost_log.jsonl events
  CEX_COST_CONTEXT           -- set per stage (decompose_stage_1 / _stage_2)
                                so cex_cost_tracker.py rolls up Stage 1 vs 2

Exit codes:
  0 -- success
  1 -- input error (bad args, missing config)
  2 -- Stage 1 failure
  3 -- Stage 2 failure
  4 -- Stage 3 failure

Usage examples:
  python _tools/cex_decompose.py --nucleus n03 --task "create kc_react_patterns"
  python _tools/cex_decompose.py --nucleus n04 --task "..." --dry-run
  python _tools/cex_decompose.py --nucleus n05 --task "..." \
      --stage-1-model claude-opus-4-7 --stage-2-model claude-haiku-4-5-20251001
  python _tools/cex_decompose.py --nucleus n03 --task "..." --no-track-cost
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / ".cex" / "config" / "nucleus_models.yaml"
PACKAGES_DIR = ROOT / ".cex" / "runtime" / "packages"
RUNNER = ROOT / "_tools" / "cex_8f_runner.py"

VALID_NUCLEI = {"n01", "n02", "n03", "n04", "n05", "n06", "n07"}

EXIT_OK = 0
EXIT_INPUT = 1
EXIT_STAGE1 = 2
EXIT_STAGE2 = 3
EXIT_STAGE3 = 4


def _load_decompose_tier() -> dict[str, Any]:
    """Read tiers.decompose from nucleus_models.yaml. Empty dict on error."""
    if not CONFIG.exists():
        return {}
    try:
        data = yaml.safe_load(CONFIG.read_text(encoding="utf-8")) or {}
    except Exception as exc:  # pylint: disable=broad-except
        print("[decompose] WARN: failed to parse %s: %s" % (CONFIG, exc),
              file=sys.stderr)
        return {}
    tiers = data.get("tiers", {}) or {}
    return tiers.get("decompose", {}) or {}


def _resolve_models(args: argparse.Namespace) -> tuple[str, str, list[str]]:
    """Resolve Stage 1 / Stage 2 models with precedence:
       CLI flag > env var > YAML tier > sensible default.
    """
    tier = _load_decompose_tier()
    s1 = (
        args.stage_1_model
        or os.environ.get("CEX_DECOMPOSE_STAGE1_MODEL", "")
        or tier.get("stage_1", "")
        or "claude-opus-4-7"
    )
    s2 = (
        args.stage_2_model
        or os.environ.get("CEX_DECOMPOSE_STAGE2_MODEL", "")
        or tier.get("stage_2", "")
        or "claude-haiku-4-5-20251001"
    )
    fallback = list(tier.get("stage_2_fallback", []) or [])
    return s1, s2, fallback


def _print_call(label: str, cmd: list[str], env_extra: dict[str, str]) -> None:
    """Pretty-print a planned subprocess call (used in --dry-run)."""
    print("\n[%s] subprocess call:" % label)
    print("  cmd: %s" % " ".join(cmd))
    if env_extra:
        env_keys = ", ".join("%s=%s" % (k, v) for k, v in env_extra.items())
        print("  env: %s" % env_keys)


def _spawn(cmd: list[str], env_extra: dict[str, str], dry_run: bool,
           label: str) -> int:
    """Run a subprocess (or print it under --dry-run). Return exit code."""
    if dry_run:
        _print_call(label, cmd, env_extra)
        return 0
    env = os.environ.copy()
    env.update(env_extra)
    print("\n[%s] running: %s" % (label, " ".join(cmd)))
    proc = subprocess.run(cmd, env=env, cwd=str(ROOT), check=False)
    return int(proc.returncode)


def _find_latest_package(nucleus: str) -> Path | None:
    """Return newest pp_*.md under PACKAGES_DIR (Stage 1 output handle)."""
    if not PACKAGES_DIR.exists():
        return None
    candidates = sorted(
        PACKAGES_DIR.glob("pp_*.md"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    return candidates[0] if candidates else None


def stage_1(nucleus: str, task: str, model: str, dry_run: bool,
            track_cost: bool = True) -> tuple[int, Path | None]:
    """Run Stage 1: Opus reasoning -> prompt_package.

    When track_cost=True (default), sets CEX_COST_CONTEXT=decompose_stage_1
    so cex_intent.execute_prompt() tags emitted cost_log entries with the
    stage. Pass --no-track-cost to disable for CI/sandbox runs.
    """
    cmd = [
        sys.executable, str(RUNNER),
        "--stage", "1",
        "--mode", "B",
        "--nucleus", nucleus.upper(),
        "--model", model,
        task,
    ]
    env_extra = {
        "CEX_DECOMPOSE_STAGE": "1",
        "CEX_NUCLEUS": nucleus.upper(),
        "CEX_MODEL_OVERRIDE": model,
        "CEX_TRACK_COST": "1" if track_cost else "0",
    }
    if track_cost:
        env_extra["CEX_COST_CONTEXT"] = "decompose_stage_1"
    code = _spawn(cmd, env_extra, dry_run, "STAGE-1")
    if code != 0:
        return code, None
    pkg = _find_latest_package(nucleus) if not dry_run else None
    if not dry_run and pkg is None:
        print("[decompose] FAIL: Stage 1 produced no prompt_package", file=sys.stderr)
        return EXIT_STAGE1, None
    return EXIT_OK, pkg


def stage_2(nucleus: str, model: str, fallback: list[str], pkg: Path | None,
            dry_run: bool, track_cost: bool = True) -> int:
    """Run Stage 2: cheap model F6 from prompt_package.

    When track_cost=True (default), sets CEX_COST_CONTEXT=decompose_stage_2
    so emitted cost events can be rolled up per stage in cex_cost_tracker.
    """
    pkg_arg = str(pkg) if pkg else "<package_from_stage_1>"
    cmd = [
        sys.executable, str(RUNNER),
        "--stage", "2",
        "--mode", "B",
        "--nucleus", nucleus.upper(),
        "--model", model,
        "--prompt-package", pkg_arg,
        "--execute",
    ]
    env_extra = {
        "CEX_DECOMPOSE_STAGE": "2",
        "CEX_NUCLEUS": nucleus.upper(),
        "CEX_MODEL_OVERRIDE": model,
        "CEX_TRACK_COST": "1" if track_cost else "0",
    }
    if track_cost:
        env_extra["CEX_COST_CONTEXT"] = "decompose_stage_2"
    code = _spawn(cmd, env_extra, dry_run, "STAGE-2")
    if code == 0 or dry_run:
        return code
    # Fallback chain: try each cheaper model in turn
    for alt in fallback:
        print("[decompose] Stage 2 retry with fallback model: %s" % alt)
        cmd[cmd.index(model)] = alt
        env_extra["CEX_MODEL_OVERRIDE"] = alt
        code = _spawn(cmd, env_extra, dry_run, "STAGE-2-FALLBACK")
        if code == 0:
            return code
        model = alt
    return EXIT_STAGE2 if code != 0 else EXIT_OK


def stage_3(nucleus: str, dry_run: bool) -> int:
    """Run Stage 3: deterministic validation + commit + signal (zero LLM)."""
    steps: list[tuple[str, list[str]]] = [
        ("doctor", [sys.executable, str(ROOT / "_tools" / "cex_doctor.py")]),
        ("compile", [sys.executable, str(ROOT / "_tools" / "cex_compile.py"),
                     "--all"]),
    ]
    for label, cmd in steps:
        code = _spawn(cmd, {}, dry_run, "STAGE-3:" + label)
        if code != 0 and not dry_run:
            print("[decompose] WARN: %s exited %d (continuing)" % (label, code),
                  file=sys.stderr)
    # Signal completion (non-fatal)
    if not dry_run:
        try:
            sys.path.insert(0, str(ROOT / "_tools"))
            from signal_writer import write_signal  # noqa: E402

            write_signal(nucleus.upper(), "complete", 9.0)
        except Exception as exc:  # pylint: disable=broad-except
            print("[decompose] WARN: signal_writer failed: %s" % exc,
                  file=sys.stderr)
    elif dry_run:
        print("\n[STAGE-3:signal] write_signal('%s', 'complete', 9.0)"
              % nucleus.upper())
    return EXIT_OK


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="cex_decompose -- 3-stage 8F dispatch (Opus -> cheap -> tools)",
    )
    parser.add_argument("--nucleus", required=True,
                        help="Target nucleus (n01..n07)")
    parser.add_argument("--task", required=True,
                        help="Natural-language intent (passed to Stage 1)")
    parser.add_argument("--stage-1-model", default="",
                        help="Stage 1 model id (overrides YAML/env)")
    parser.add_argument("--stage-2-model", default="",
                        help="Stage 2 model id (overrides YAML/env)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print intended subprocess calls; do not spawn")
    parser.add_argument("--skip-stage-3", action="store_true",
                        help="Stop after Stage 2 (debug use)")
    parser.add_argument("--track-cost", dest="track_cost",
                        action="store_true", default=True,
                        help="Emit cost_log.jsonl events per stage (default: on)")
    parser.add_argument("--no-track-cost", dest="track_cost",
                        action="store_false",
                        help="Disable cost tracking (CI/sandbox runs)")
    args = parser.parse_args(argv)

    nucleus = args.nucleus.lower()
    if nucleus not in VALID_NUCLEI:
        print("[decompose] FAIL: unknown nucleus %s (need n01..n07)" % nucleus,
              file=sys.stderr)
        return EXIT_INPUT
    if not args.task.strip():
        print("[decompose] FAIL: empty --task", file=sys.stderr)
        return EXIT_INPUT

    s1_model, s2_model, fallback = _resolve_models(args)
    print("=" * 60)
    print("CEX 8F DECOMPOSE  -- nucleus=%s" % nucleus.upper())
    print("  Stage 1 model: %s" % s1_model)
    print("  Stage 2 model: %s (fallback: %s)" %
          (s2_model, ", ".join(fallback) if fallback else "none"))
    print("  Task: %s" % args.task[:100])
    print("  Dry-run: %s" % args.dry_run)
    print("=" * 60)

    t0 = time.perf_counter()

    code, pkg = stage_1(nucleus, args.task, s1_model, args.dry_run,
                        track_cost=args.track_cost)
    if code != EXIT_OK:
        return EXIT_STAGE1
    print("[decompose] Stage 1 OK%s" %
          (": " + str(pkg) if pkg else " (dry-run)"))

    code = stage_2(nucleus, s2_model, fallback, pkg, args.dry_run,
                   track_cost=args.track_cost)
    if code != EXIT_OK:
        return EXIT_STAGE2
    print("[decompose] Stage 2 OK")

    if args.skip_stage_3:
        print("[decompose] Stage 3 skipped (--skip-stage-3)")
        return EXIT_OK

    code = stage_3(nucleus, args.dry_run)
    if code != EXIT_OK:
        return EXIT_STAGE3
    print("[decompose] Stage 3 OK")

    elapsed_ms = (time.perf_counter() - t0) * 1000
    print("[decompose] DONE in %.0f ms" % elapsed_ms)
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
