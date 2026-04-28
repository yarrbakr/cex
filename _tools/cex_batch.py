#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
cex_batch.py -- Batch artifact production via 8F pipeline.

Reads intents from a file (one per line) or stdin, runs 8F for each.

Usage:
  python _tools/cex_batch.py intents.txt                # from file
  python _tools/cex_batch.py intents.txt --dry-run      # preview only
  echo "create agent for X" | python _tools/cex_batch.py -  # from stdin
  python _tools/cex_batch.py --from-mission mission.md  # extract intents from mission

Format of intents file:
  # Comments start with #
  create a knowledge card about RAG chunking
  create a workflow for CI/CD deployment
  kind:agent | create agent for sales automation
  kind:dispatch_rule | create routing for research tasks

Lines starting with "kind:" specify the kind explicitly.
"""

import json
import subprocess
import sys
import time
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

CEX_ROOT = Path(__file__).resolve().parent.parent


def parse_intents(source: str) -> list[dict]:
    """Parse intents from file or stdin."""
    if source == "-":
        lines = sys.stdin.read().strip().split("\n")
    else:
        path = Path(source)
        if not path.exists():
            print(f"ERROR: {source} not found", file=sys.stderr)
            sys.exit(1)
        lines = path.read_text(encoding="utf-8").strip().split("\n")

    intents = []
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        intent = {"text": line, "kind": None}
        # Parse "kind:X | intent text" format
        if line.startswith("kind:") and "|" in line:
            parts = line.split("|", 1)
            intent["kind"] = parts[0].replace("kind:", "").strip()
            intent["text"] = parts[1].strip()

        intents.append(intent)

    return intents


def run_8f(
    intent: str,
    kind: str = None,
    dry_run: bool = False,
    mode: str = "auto",
    model: str = "",
) -> dict:
    """Run 8F Runner for a single intent. Returns result dict."""
    cmd = [sys.executable, str(CEX_ROOT / "_tools" / "cex_8f_runner.py"), intent]
    if kind:
        cmd.extend(["--kind", kind])
    if dry_run:
        cmd.append("--dry-run")
    else:
        cmd.append("--execute")
    if mode and mode != "auto":
        cmd.extend(["--mode", mode])
    if model:
        cmd.extend(["--model", model])
    cmd.append("--verbose")

    t0 = time.time()
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        elapsed = time.time() - t0
        output = result.stdout + result.stderr

        passed = "PASS" in output and "Verdict" in output
        # Extract output path
        path_match = None
        for line in output.split("\n"):
            if "Output:" in line:
                path_match = line.split("Output:")[-1].strip()
                break

        return {
            "intent": intent,
            "kind": kind or "auto",
            "passed": passed,
            "path": path_match,
            "elapsed_s": round(elapsed, 1),
            "returncode": result.returncode,
        }
    except subprocess.TimeoutExpired:
        return {
            "intent": intent,
            "kind": kind or "auto",
            "passed": False,
            "path": None,
            "elapsed_s": 180,
            "returncode": -1,
            "error": "TIMEOUT",
        }
    except Exception as e:
        return {
            "intent": intent,
            "kind": kind or "auto",
            "passed": False,
            "path": None,
            "elapsed_s": 0,
            "returncode": -1,
            "error": str(e),
        }


def _run_one(args_tuple):
    """Worker function for parallel execution."""
    idx, total, intent, dry_run, mode, model = args_tuple
    label = "[%d/%d]" % (idx, total)
    result = run_8f(intent["text"], intent["kind"], dry_run, mode=mode, model=model)
    status = "[OK]" if result["passed"] else "[FAIL]"
    print("%s %s %s (%.1fs) -> %s" % (
        label, status, intent["text"][:50],
        result["elapsed_s"], result.get("path", "N/A")))
    return result


def main():
    import argparse
    parser = argparse.ArgumentParser(description="CEX Batch Runner")
    parser.add_argument("source", help="Intents file (or - for stdin)")
    parser.add_argument("--dry-run", action="store_true", help="Preview only")
    parser.add_argument("--max", type=int, default=50, help="Max intents to process")
    parser.add_argument("--workers", type=int, default=1,
                        help="Parallel workers (default 1=sequential, 3 for Ollama, 6 for cloud)")
    parser.add_argument("--mode", choices=["auto", "A", "B"], default="auto",
                        help="8F pipeline mode (auto detects from model tier)")
    parser.add_argument("--model", default="",
                        help="Model override for all intents (e.g. ollama/llama3.1:8b)")
    parser.add_argument("--timeout", type=int, default=180,
                        help="Per-task timeout in seconds (default 180)")
    args = parser.parse_args()

    intents = parse_intents(args.source)
    if not intents:
        print("No intents found.")
        return

    intents = intents[:args.max]
    run_mode = "DRY-RUN" if args.dry_run else "EXECUTE"
    workers = max(1, min(args.workers, 10))
    print("\n" + "=" * 60)
    print("  CEX BATCH RUNNER -- %s" % run_mode)
    print("  Intents: %d | Workers: %d | Mode: %s" % (len(intents), workers, args.mode))
    if args.model:
        print("  Model: %s" % args.model)
    print("=" * 60 + "\n")

    work_items = [
        (i + 1, len(intents), intent, args.dry_run, args.mode, args.model)
        for i, intent in enumerate(intents)
    ]

    if workers > 1:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=workers) as pool:
            results = list(pool.map(_run_one, work_items))
    else:
        results = [_run_one(item) for item in work_items]

    passed = sum(1 for r in results if r["passed"])
    failed = len(results) - passed

    # Summary
    print(f"\n{'='*60}")
    print(f"  RESULTS: {passed} PASS | {failed} FAIL | {len(results)} total")
    total_time = sum(r["elapsed_s"] for r in results)
    print(f"  Total time: {total_time:.0f}s ({total_time/60:.1f}min)")
    print(f"{'='*60}")

    # Save results
    results_path = CEX_ROOT / ".cex" / "batch_results.json"
    import datetime
    data = {
        "timestamp": datetime.datetime.now().isoformat(),
        "mode": mode,
        "passed": passed,
        "failed": failed,
        "total": len(results),
        "elapsed_s": round(total_time, 1),
        "results": results,
    }
    results_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n  Results saved to .cex/batch_results.json")

    return 1 if failed > 0 else 0


if __name__ == "__main__":
    try:
        from cex_agent_io import wrap_main

        def _main_wrapper(argv):
            sys.argv = [sys.argv[0]] + argv
            return main()

        sys.exit(wrap_main(_main_wrapper, sys.argv[1:], label="cex_batch"))
    except ImportError:
        sys.exit(main())
