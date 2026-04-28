#!/usr/bin/env python3
"""cex_preflight_classifier.py -- Query local model for task difficulty predictions.

Tests whether a cheap local model (cex-student/gemma) can accurately predict
which model tier should handle a given task. Part of STRESS_TEST_DECOMPOSE.

Usage:
    python _tools/cex_preflight_classifier.py --task T01
    python _tools/cex_preflight_classifier.py --all
    python _tools/cex_preflight_classifier.py --results
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
TASKS_DIR = ROOT / ".cex" / "experiments" / "stress_decompose" / "tasks"
RESULTS_FILE = ROOT / ".cex" / "experiments" / "stress_decompose" / "results" / "preflight_predictions.tsv"
OLLAMA_MODEL = "cex-student"
OLLAMA_URL = "http://localhost:11434/api/generate"


def load_task(task_id: str) -> dict:
    """Load task definition and extract metadata."""
    pattern = f"{task_id}_*.md"
    matches = list(TASKS_DIR.glob(pattern))
    if not matches:
        print(f"[FAIL] Task {task_id} not found in {TASKS_DIR}")
        sys.exit(1)
    path = matches[0]
    text = path.read_text(encoding="utf-8")
    fm_match = re.search(r"^---\n(.*?)\n---", text, re.DOTALL)
    meta = {}
    if fm_match:
        for line in fm_match.group(1).splitlines():
            if ":" in line and not line.strip().startswith("-"):
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
    task_section = re.search(r"## Task\s*\n(.*?)(?=\n## |\Z)", text, re.DOTALL)
    meta["task_description"] = task_section.group(1).strip() if task_section else ""
    meta["task_id"] = task_id
    return meta


def query_ollama(prompt: str, timeout: int = 120) -> str:
    """Query Ollama API (no external deps, use urllib)."""
    import urllib.request
    import urllib.error

    payload = json.dumps({
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.1, "num_predict": 512}
    }).encode("utf-8")

    req = urllib.request.Request(
        OLLAMA_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data.get("response", "")
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return f"[ERROR] Ollama unreachable: {e}"


def classify_task(task: dict) -> dict:
    """Ask cex-student to predict difficulty and recommend model tier."""
    prompt = f"""You are a task classifier for an AI system. Given a task description, rate the difficulty of each stage on a scale of 1-5, and recommend the minimum model tier.

Task ID: {task.get('task_id', 'unknown')}
Kind: {task.get('target_kind', 'unknown')}
Pillar: {task.get('target_pillar', 'unknown')}
Complexity: {task.get('complexity', 'unknown')}
Description: {task.get('task_description', '')[:500]}

Rate each stage 1-5 (1=trivial, 5=requires advanced reasoning):
F1_constrain (resolve kind/pillar):
F2_become (load builder context):
F3_inject (find knowledge sources):
F4_reason (plan approach):
F5_call (use tools):
F6_produce (generate output):
F7_govern (validate quality):
F8_collaborate (save/commit/signal):

Recommend minimum model tier: premium (Opus/Sonnet) | mid (Haiku/Gemini) | free (Ollama)

Respond ONLY with the ratings and tier, one per line. Example:
F1: 2
F2: 3
F3: 4
F4: 3
F5: 2
F6: 4
F7: 3
F8: 2
tier: mid"""

    start = time.time()
    response = query_ollama(prompt)
    elapsed = time.time() - start

    result = {
        "task_id": task.get("task_id", "?"),
        "kind": task.get("target_kind", "?"),
        "complexity": task.get("complexity", "?"),
        "time_s": round(elapsed, 1),
    }

    for stage in ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8"]:
        match = re.search(rf"{stage}[:\s]+(\d)", response)
        result[stage] = int(match.group(1)) if match else 0

    tier_match = re.search(r"tier[:\s]+(premium|mid|free)", response, re.IGNORECASE)
    result["predicted_tier"] = tier_match.group(1).lower() if tier_match else "unknown"
    result["raw_response"] = response[:200].replace("\n", " | ")

    return result


def record_result(result: dict) -> None:
    """Append result to TSV."""
    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)
    header = "timestamp\ttask_id\tkind\tcomplexity\tF1\tF2\tF3\tF4\tF5\tF6\tF7\tF8\tpredicted_tier\ttime_s\traw_excerpt\n"
    write_header = not RESULTS_FILE.exists() or RESULTS_FILE.stat().st_size == 0
    with open(RESULTS_FILE, "a", encoding="utf-8") as f:
        if write_header:
            f.write(header)
        row = "\t".join([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            result["task_id"],
            result["kind"],
            result["complexity"],
            str(result.get("F1", 0)),
            str(result.get("F2", 0)),
            str(result.get("F3", 0)),
            str(result.get("F4", 0)),
            str(result.get("F5", 0)),
            str(result.get("F6", 0)),
            str(result.get("F7", 0)),
            str(result.get("F8", 0)),
            result.get("predicted_tier", "unknown"),
            str(result.get("time_s", 0)),
            result.get("raw_response", "")[:100],
        ])
        f.write(row + "\n")


def show_results() -> None:
    """Display predictions table."""
    if not RESULTS_FILE.exists():
        print("No predictions yet. Run --all first.")
        return
    lines = RESULTS_FILE.read_text(encoding="utf-8").strip().splitlines()
    if len(lines) < 2:
        print("No data rows in predictions file.")
        return
    print("PREFLIGHT CLASSIFIER PREDICTIONS (cex-student)")
    print("=" * 90)
    print(f"{'TASK':<8} {'KIND':<20} {'CMPLX':<8} {'F1':>3} {'F2':>3} {'F3':>3} {'F4':>3} {'F5':>3} {'F6':>3} {'F7':>3} {'F8':>3} {'TIER':<8} {'TIME':>6}")
    print("-" * 90)
    for line in lines[1:]:
        parts = line.split("\t")
        if len(parts) < 14:
            continue
        print(f"{parts[1]:<8} {parts[2]:<20} {parts[3]:<8} {parts[4]:>3} {parts[5]:>3} {parts[6]:>3} {parts[7]:>3} {parts[8]:>3} {parts[9]:>3} {parts[10]:>3} {parts[11]:>3} {parts[12]:<8} {parts[13]:>5}s")
    print("=" * 90)


def main():
    parser = argparse.ArgumentParser(description="Pre-flight task classifier using cex-student")
    parser.add_argument("--task", help="Task ID (e.g., T01) or 'all'")
    parser.add_argument("--all", action="store_true", help="Classify all 9 tasks")
    parser.add_argument("--results", action="store_true", help="Show predictions table")
    args = parser.parse_args()

    if args.results:
        show_results()
        return

    if args.all or (args.task and args.task.lower() == "all"):
        task_ids = [f"T{i:02d}" for i in range(1, 10)]
    elif args.task:
        task_ids = [args.task.upper()]
    else:
        parser.print_help()
        return

    print(f"[>>] Querying {OLLAMA_MODEL} for {len(task_ids)} task(s)...")
    for tid in task_ids:
        task = load_task(tid)
        print(f"  {tid} ({task.get('target_kind', '?')})...", end=" ", flush=True)
        result = classify_task(task)
        record_result(result)
        tier = result.get("predicted_tier", "?")
        t = result.get("time_s", 0)
        print(f"tier={tier} ({t}s)")

    print(f"\n[OK] Predictions saved to {RESULTS_FILE}")
    show_results()


if __name__ == "__main__":
    main()
