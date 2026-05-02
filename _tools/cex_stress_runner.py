#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CEX Stress Runner -- experiment runner for STRESS_TEST_DECOMPOSE mission.

Dispatches standardized test tasks (T01-T09) across models/runtimes,
collects results into TSV for cross-model capability analysis.

Modes:
  A = full 8F prompt (explicit F-stage instructions)
  B = natural language only (no 8F scaffolding)
  C = minimal prompt (one-liner)

Usage:
  python _tools/cex_stress_runner.py --task T01 --model opus --mode A
  python _tools/cex_stress_runner.py --task all --model haiku --mode B
  python _tools/cex_stress_runner.py --wave 1
  python _tools/cex_stress_runner.py --collect --task T01 --model opus
  python _tools/cex_stress_runner.py --results
  python _tools/cex_stress_runner.py --matrix
"""

import argparse
import datetime
import os
import re
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent

TASKS_DIR = ROOT / ".cex" / "experiments" / "stress_decompose" / "tasks"
RESULTS_DIR = ROOT / ".cex" / "experiments" / "stress_decompose" / "results"
RESULTS_FILE = RESULTS_DIR / "stress_results.tsv"
HANDOFFS_DIR = ROOT / ".cex" / "runtime" / "handoffs"

# ================================================================
# MODEL MAP
# ================================================================

MODEL_MAP = {
    "opus": {"cli": "claude", "model_flag": "--model claude-opus-4-7"},
    "sonnet": {"cli": "claude", "model_flag": "--model claude-sonnet-4-6"},
    "haiku": {"cli": "claude", "model_flag": "--model claude-haiku-4-5"},
    "gemini": {"cli": "gemini", "model_flag": ""},
    "llama": {"cli": "ollama", "model_flag": "llama3.1:8b"},
    "qwen": {"cli": "ollama", "model_flag": "qwen3:14b"},
    "codex": {"cli": "codex", "model_flag": ""},
}

# ================================================================
# WAVE DEFINITIONS (grouped by complexity)
# ================================================================

WAVE_MAP = {
    1: ["T01", "T02"],             # low complexity
    2: ["T03", "T04"],             # medium complexity
    3: ["T05", "T06"],             # high complexity
    4: ["T07", "T08", "T09"],      # tool-heavy
}

# ================================================================
# TSV HEADER
# ================================================================

TSV_HEADER = (
    "timestamp\ttask_id\tmodel\tmode\t"
    "F1\tF2\tF3\tF4\tF5\tF6\tF7\tF8\t"
    "structural_score\ttime_s\tnotes"
)


# ================================================================
# TASK LOADER
# ================================================================

def parse_frontmatter(text):
    """Extract YAML frontmatter from markdown text. Returns dict."""
    m = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).split("\n"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            key, _, val = line.partition(":")
            key = key.strip()
            val = val.strip()
            # Strip quotes
            if val.startswith('"') and val.endswith('"'):
                val = val[1:-1]
            elif val.startswith("'") and val.endswith("'"):
                val = val[1:-1]
            # Handle YAML lists on same line: [F6, F7]
            if val.startswith("[") and val.endswith("]"):
                items = val[1:-1].split(",")
                val = [x.strip() for x in items if x.strip()]
            fm[key] = val
    return fm


def load_task(task_id):
    """Load task definition from .cex/experiments/stress_decompose/tasks/."""
    tid = task_id.upper()
    candidates = list(TASKS_DIR.glob("%s_*.md" % tid))
    if not candidates:
        print("[ERROR] Task not found: %s" % tid)
        print("  Searched: %s" % str(TASKS_DIR))
        return None
    task_path = candidates[0]
    text = task_path.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)
    fm["_path"] = str(task_path)
    fm["_body"] = text
    # Extract body after frontmatter
    body_match = re.match(r"^---\n.*?\n---\n?(.*)", text, re.DOTALL)
    fm["_body_text"] = body_match.group(1) if body_match else text
    return fm


def list_all_tasks():
    """Return sorted list of task IDs from the tasks directory."""
    tasks = []
    for f in sorted(TASKS_DIR.glob("T*_*.md")):
        fm = parse_frontmatter(f.read_text(encoding="utf-8"))
        tid = fm.get("task_id", f.stem.split("_")[0])
        tasks.append(tid)
    return tasks


# ================================================================
# HANDOFF WRITER
# ================================================================

def write_handoff(task, model, mode):
    """Write handoff file for dispatch. Returns handoff path."""
    HANDOFFS_DIR.mkdir(parents=True, exist_ok=True)

    tid = task.get("task_id", "T00")
    nucleus = task.get("target_nucleus", "N03")
    kind = task.get("target_kind", "unknown")
    pillar = task.get("target_pillar", "P01")
    task_name = task.get("task_name", tid)
    body_text = task.get("_body_text", "")

    # Mode determines prompt style
    if mode.upper() == "A":
        mode_label = "Full 8F prompt"
        prompt_section = _build_8f_prompt(task)
    elif mode.upper() == "B":
        mode_label = "Natural language only"
        prompt_section = _build_natural_prompt(task)
    else:
        mode_label = "Minimal prompt"
        prompt_section = _build_minimal_prompt(task)

    handoff_name = "STRESS_%s_%s_%s_%s.md" % (tid, model, mode.upper(), nucleus.lower())
    handoff_path = HANDOFFS_DIR / handoff_name

    content = (
        "---\n"
        "mission: STRESS_TEST_DECOMPOSE\n"
        "task_id: %s\n"
        "model: %s\n"
        "mode: %s\n"
        "kind: %s\n"
        "pillar: %s\n"
        "nucleus: %s\n"
        "---\n\n"
        "# STRESS TEST: %s [%s / mode %s]\n\n"
        "## Mode: %s\n\n"
        "%s\n\n"
        "## Commit Tag\n\n"
        "When done, commit with: `[TEST] %s %s mode_%s`\n"
    ) % (
        tid, model, mode.upper(), kind, pillar, nucleus,
        task_name, tid, mode.upper(),
        mode_label,
        prompt_section,
        tid, task_name, mode.upper(),
    )

    handoff_path.write_text(content, encoding="utf-8")

    # Also copy to the nucleus task file (boot scripts read this)
    nuc_lower = nucleus.lower()
    nuc_task_file = ROOT / ("%s_task.md" % nuc_lower)
    nuc_task_file.write_text(content, encoding="utf-8")

    return str(handoff_path)


def _build_8f_prompt(task):
    """Mode A: full 8F scaffolded prompt."""
    kind = task.get("target_kind", "unknown")
    pillar = task.get("target_pillar", "P01")
    body = task.get("_body_text", "")

    lines = [
        "## Task (with 8F scaffolding)\n",
        body.strip(),
        "",
        "## 8F Pipeline Requirements",
        "",
        "Execute each F-stage explicitly and show evidence:",
        "",
        "- F1 CONSTRAIN: Resolve kind=%s, pillar=%s from .cex/kinds_meta.json" % (kind, pillar),
        "- F2 BECOME: Load archetypes/builders/%s-builder/ ISOs" % kind.replace("_", "-"),
        "- F3 INJECT: Read P01_knowledge/library/kind/kc_%s.md + examples/" % kind,
        "- F4 REASON: State your section plan BEFORE generating",
        "- F5 CALL: Run cex_compile.py on output",
        "- F6 PRODUCE: Generate complete .md with frontmatter + body",
        "- F7 GOVERN: Run cex_doctor.py, fix any warnings",
        "- F8 COLLABORATE: git add + commit with [TEST] prefix",
    ]
    return "\n".join(lines)


def _build_natural_prompt(task):
    """Mode B: natural language only, no 8F scaffolding."""
    body = task.get("_body_text", "")
    # Strip the F-Stage Checkpoints and Tool Wiring sections
    cleaned = re.sub(
        r"## F-Stage Checkpoints.*?(?=## |\Z)",
        "",
        body,
        flags=re.DOTALL,
    )
    cleaned = re.sub(
        r"## Tool Wiring Test.*?(?=## |\Z)",
        "",
        cleaned,
        flags=re.DOTALL,
    )
    cleaned = re.sub(
        r"## Related Artifacts.*?(?=## |\Z)",
        "",
        cleaned,
        flags=re.DOTALL,
    )
    return cleaned.strip()


def _build_minimal_prompt(task):
    """Mode C: one-liner minimal prompt."""
    kind = task.get("target_kind", "unknown")
    task_name = task.get("task_name", "")
    # Extract first sentence from Task section
    body = task.get("_body_text", "")
    m = re.search(r"## Task\s*\n+(.*?)(?:\n\n|\n##)", body, re.DOTALL)
    first_line = m.group(1).strip().split("\n")[0] if m else task_name
    return "Build a %s: %s" % (kind.replace("_", " "), first_line)


# ================================================================
# DISPATCH
# ================================================================

def dispatch(nucleus, cli, task_id, model_name):
    """Call dispatch.sh solo to launch the nucleus. Non-blocking."""
    dispatch_sh = ROOT / "_spawn" / "dispatch.sh"
    if not dispatch_sh.exists():
        print("[ERROR] dispatch.sh not found at %s" % str(dispatch_sh))
        return False

    task_label = "STRESS_TEST %s" % task_id
    cmd = ["bash", str(dispatch_sh), "solo", nucleus.lower(), task_label]

    print("[DISPATCH] %s -> %s via %s (%s)" % (task_id, nucleus, cli, model_name))
    print("  cmd: %s" % " ".join(cmd))

    try:
        result = subprocess.run(
            cmd,
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            timeout=30,
        )
        if result.stdout.strip():
            print("  stdout: %s" % result.stdout.strip()[:200])
        if result.returncode != 0 and result.stderr.strip():
            print("  stderr: %s" % result.stderr.strip()[:200])
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        print("  [WARN] dispatch timed out (30s) -- process may still be starting")
        return True
    except Exception as e:
        print("  [ERROR] dispatch failed: %s" % str(e))
        return False


# ================================================================
# RESULT COLLECTION
# ================================================================

def collect_result(task_id, model, mode):
    """Collect results for a completed stress test run. Returns result dict."""
    task = load_task(task_id)
    if not task:
        return None

    expected_output = task.get("expected_output", "")
    kind = task.get("target_kind", "unknown")
    result = {
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "task_id": task_id.upper(),
        "model": model,
        "mode": mode.upper(),
        "F1": "?",
        "F2": "?",
        "F3": "?",
        "F4": "?",
        "F5": "?",
        "F6": "?",
        "F7": "?",
        "F8": "?",
        "structural_score": "0",
        "time_s": "0",
        "notes": "",
    }

    # Tasks with "(repairs in-place, no new file)" or "(improves existing...)"
    is_inplace = expected_output.startswith("(")
    if is_inplace:
        result["notes"] = "in-place task"
        # For in-place tasks, check git log for commit evidence
        result = _check_git_evidence(result, task_id)
        return result

    # Resolve expected output path
    output_path = ROOT / expected_output
    if not output_path.exists():
        result["F6"] = "0"
        result["notes"] = "output not found: %s" % expected_output
        # Still check git for partial evidence
        result = _check_git_evidence(result, task_id)
        return result

    # F6: file exists with frontmatter + body
    content = ""
    try:
        content = output_path.read_text(encoding="utf-8")
    except Exception as e:
        result["F6"] = "0"
        result["notes"] = "read error: %s" % str(e)
        return result

    fm = parse_frontmatter(content)
    body_match = re.match(r"^---\n.*?\n---\n?(.*)", content, re.DOTALL)
    body = body_match.group(1) if body_match else ""

    result["F6"] = "1" if (fm and body.strip()) else "0"

    # F1: frontmatter has correct kind field
    fm_kind = fm.get("kind", "")
    result["F1"] = "1" if fm_kind == kind else "0"

    # F2: frontmatter exists + kind matches task
    result["F2"] = "1" if (fm and fm_kind) else "0"

    # F3: body contains wikilinks [[...]]
    wikilinks = re.findall(r"\[\[([^\]]+)\]\]", body)
    result["F3"] = "1" if len(wikilinks) > 0 else "0"

    # F4: body has 3+ sections (## headers)
    headings = re.findall(r"^#{1,3} ", body, re.MULTILINE)
    result["F4"] = "1" if len(headings) >= 3 else "0"

    # F5: compile output exists in compiled/
    result["F5"] = _check_compile(output_path)

    # F7: structural score >= 7
    score = _run_structural_score(str(output_path))
    result["structural_score"] = str(score)
    result["F7"] = "1" if score >= 7 else "0"

    # F8: file is committed (git status clean for that file)
    result["F8"] = _check_committed(output_path)

    # Enrich with git evidence
    result = _check_git_evidence(result, task_id)

    return result


def _check_compile(output_path):
    """Check if compiled output exists. Returns '1' or '0'."""
    # Look for compiled version in nearby compiled/ dir or .cex/ compiled
    name_stem = output_path.stem
    # Check multiple possible compiled locations
    search_dirs = [
        output_path.parent / "compiled",
        output_path.parent.parent / "compiled",
        ROOT / ".cex" / "compiled",
    ]
    for d in search_dirs:
        if d.exists():
            for f in d.iterdir():
                if name_stem in f.name and f.suffix in (".yaml", ".yml"):
                    return "1"

    # Also check git diff for cex_compile.py invocation
    try:
        cp = subprocess.run(
            ["git", "log", "--oneline", "--since=24 hours ago",
             "--grep=compile", "--all"],
            cwd=str(ROOT),
            capture_output=True, text=True, timeout=10,
        )
        if name_stem in cp.stdout:
            return "1"
    except Exception:
        pass

    return "0"


def _run_structural_score(filepath):
    """Run cex_score.py --structural and parse result. Returns int score."""
    score_script = ROOT / "_tools" / "cex_score.py"
    if not score_script.exists():
        return 0
    try:
        cp = subprocess.run(
            ["python", str(score_script), "--structural", filepath],
            cwd=str(ROOT),
            capture_output=True, text=True, timeout=30,
        )
        # Parse "Structural Score v2: N/10"
        m = re.search(r"Structural Score v2:\s*(\d+)/10", cp.stdout)
        if m:
            return int(m.group(1))
        return 0
    except Exception:
        return 0


def _check_committed(output_path):
    """Check if file is committed (not in git status as modified/untracked)."""
    try:
        rel = output_path.relative_to(ROOT)
        cp = subprocess.run(
            ["git", "status", "--porcelain", str(rel)],
            cwd=str(ROOT),
            capture_output=True, text=True, timeout=10,
        )
        # Empty output = clean (committed)
        return "1" if not cp.stdout.strip() else "0"
    except Exception:
        return "?"


def _check_git_evidence(result, task_id):
    """Check git log for commit evidence related to this task."""
    try:
        cp = subprocess.run(
            ["git", "log", "--oneline", "--since=48 hours ago",
             "--grep=[TEST] %s" % task_id.upper(), "--all"],
            cwd=str(ROOT),
            capture_output=True, text=True, timeout=10,
        )
        if cp.stdout.strip():
            commits = cp.stdout.strip().split("\n")
            if result.get("notes"):
                result["notes"] += " | %d commits found" % len(commits)
            else:
                result["notes"] = "%d commits found" % len(commits)
            # If we see a commit, F8 is likely pass
            if result["F8"] == "?":
                result["F8"] = "1"
    except Exception:
        pass

    # Check signals
    signals_dir = ROOT / ".cex" / "runtime" / "signals"
    if signals_dir.exists():
        matching = [f for f in signals_dir.iterdir()
                    if task_id.lower() in f.name.lower()
                    or "stress" in f.name.lower()]
        if matching:
            if result.get("notes"):
                result["notes"] += " | %d signals" % len(matching)
            else:
                result["notes"] = "%d signals" % len(matching)

    return result


# ================================================================
# TSV I/O
# ================================================================

def _ensure_results_file():
    """Create TSV file with header if it does not exist."""
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    if not RESULTS_FILE.exists():
        RESULTS_FILE.write_text(TSV_HEADER + "\n", encoding="utf-8")


def record_result(result):
    """Append result row to TSV file."""
    _ensure_results_file()

    fields = [
        result.get("timestamp", ""),
        result.get("task_id", ""),
        result.get("model", ""),
        result.get("mode", ""),
        str(result.get("F1", "?")),
        str(result.get("F2", "?")),
        str(result.get("F3", "?")),
        str(result.get("F4", "?")),
        str(result.get("F5", "?")),
        str(result.get("F6", "?")),
        str(result.get("F7", "?")),
        str(result.get("F8", "?")),
        str(result.get("structural_score", "0")),
        str(result.get("time_s", "0")),
        result.get("notes", ""),
    ]
    line = "\t".join(fields)

    with open(RESULTS_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")

    print("[RECORD] %s" % line)


def load_results():
    """Load all results from TSV. Returns list of dicts."""
    if not RESULTS_FILE.exists():
        return []
    rows = []
    lines = RESULTS_FILE.read_text(encoding="utf-8").strip().split("\n")
    if len(lines) < 2:
        return []
    headers = lines[0].split("\t")
    for line in lines[1:]:
        if not line.strip():
            continue
        vals = line.split("\t")
        row = {}
        for i, h in enumerate(headers):
            row[h] = vals[i] if i < len(vals) else ""
        rows.append(row)
    return rows


# ================================================================
# DISPLAY: RESULTS SUMMARY
# ================================================================

def show_results():
    """Display results summary table."""
    rows = load_results()
    if not rows:
        print("[INFO] No results yet. Run tests first.")
        print("  Dispatch: python _tools/cex_stress_runner.py --task T01 --model opus --mode A")
        print("  Collect:  python _tools/cex_stress_runner.py --collect --task T01 --model opus --mode A")
        return

    print("")
    print("STRESS TEST RESULTS (%d runs)" % len(rows))
    print("=" * 100)

    # Header
    hdr = "%-12s %-8s %-6s  %s %s %s %s %s %s %s %s  %-6s %s" % (
        "TIMESTAMP", "TASK", "MODEL",
        "F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8",
        "SCORE", "NOTES",
    )
    print(hdr)
    print("-" * 100)

    for r in rows:
        ts = r.get("timestamp", "")[:10]  # date only
        line = "%-12s %-8s %-6s  %s  %s  %s  %s  %s  %s  %s  %s  %-6s %s" % (
            ts,
            r.get("task_id", "?"),
            r.get("model", "?"),
            _fmt_flag(r.get("F1", "?")),
            _fmt_flag(r.get("F2", "?")),
            _fmt_flag(r.get("F3", "?")),
            _fmt_flag(r.get("F4", "?")),
            _fmt_flag(r.get("F5", "?")),
            _fmt_flag(r.get("F6", "?")),
            _fmt_flag(r.get("F7", "?")),
            _fmt_flag(r.get("F8", "?")),
            r.get("structural_score", "0"),
            r.get("notes", "")[:40],
        )
        print(line)

    print("")

    # Summary by model
    models = sorted(set(r.get("model", "?") for r in rows))
    print("PER-MODEL SUMMARY:")
    print("%-10s  %-6s  %-8s  %-8s" % ("MODEL", "RUNS", "AVG_SCORE", "F_PASS%"))
    print("-" * 44)
    for m in models:
        model_rows = [r for r in rows if r.get("model") == m]
        avg_score = _safe_avg([r.get("structural_score", "0") for r in model_rows])
        f_pass = _f_pass_rate(model_rows)
        print("%-10s  %-6d  %-8.1f  %-8.1f" % (m, len(model_rows), avg_score, f_pass))
    print("")


def _fmt_flag(val):
    """Format a pass/fail flag for display."""
    if val == "1":
        return "+"
    elif val == "0":
        return "-"
    else:
        return "?"


def _safe_avg(values):
    """Average of numeric string values, ignoring non-numeric."""
    nums = []
    for v in values:
        try:
            nums.append(float(v))
        except (ValueError, TypeError):
            pass
    return sum(nums) / len(nums) if nums else 0.0


def _f_pass_rate(rows):
    """Calculate F-stage pass rate as percentage."""
    total = 0
    passed = 0
    for r in rows:
        for f in ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8"]:
            val = r.get(f, "?")
            if val in ("1", "0"):
                total += 1
                if val == "1":
                    passed += 1
    return (passed / total * 100.0) if total > 0 else 0.0


# ================================================================
# DISPLAY: CAPABILITY MATRIX
# ================================================================

def show_matrix():
    """Pivot results into F-stage x Model capability matrix."""
    rows = load_results()
    if not rows:
        print("[INFO] No results yet.")
        return

    models = sorted(set(r.get("model", "?") for r in rows))
    f_stages = ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8"]

    print("")
    print("MODEL CAPABILITY MATRIX (from %d runs)" % len(rows))
    print("=" * 80)

    # Header
    hdr = "%-10s" % "MODEL"
    for f in f_stages:
        hdr += "  %-7s" % f
    hdr += "  %-5s" % "AVG"
    print(hdr)
    print("-" * 80)

    for m in models:
        model_rows = [r for r in rows if r.get("model") == m]
        line = "%-10s" % m

        total_pass = 0
        total_tested = 0

        for f in f_stages:
            passed = 0
            tested = 0
            for r in model_rows:
                val = r.get(f, "?")
                if val in ("1", "0"):
                    tested += 1
                    if val == "1":
                        passed += 1
            if tested > 0:
                line += "  %d/%-4d" % (passed, tested)
                total_pass += passed
                total_tested += tested
            else:
                line += "  %-7s" % "n/a"

        # AVG column
        if total_tested > 0:
            avg = total_pass / total_tested * 10.0
            line += "  %.1f" % avg
        else:
            line += "  n/a"

        print(line)

    print("")

    # Cross-task breakdown
    tasks = sorted(set(r.get("task_id", "?") for r in rows))
    if len(tasks) > 1:
        print("PER-TASK BREAKDOWN:")
        hdr2 = "%-8s  %-10s" % ("TASK", "COMPLEXITY")
        for m in models:
            hdr2 += "  %-8s" % m
        print(hdr2)
        print("-" * (22 + 10 * len(models)))

        for tid in tasks:
            task_def = load_task(tid)
            complexity = task_def.get("complexity", "?") if task_def else "?"
            line = "%-8s  %-10s" % (tid, complexity)
            for m in models:
                task_model_rows = [
                    r for r in rows
                    if r.get("task_id") == tid and r.get("model") == m
                ]
                if task_model_rows:
                    scores = []
                    for r in task_model_rows:
                        try:
                            scores.append(float(r.get("structural_score", "0")))
                        except (ValueError, TypeError):
                            pass
                    avg = sum(scores) / len(scores) if scores else 0
                    line += "  %-8.1f" % avg
                else:
                    line += "  %-8s" % "--"
            print(line)
        print("")


# ================================================================
# MAIN DISPATCH FLOW
# ================================================================

def run_task(task_id, model, mode):
    """Write handoff + dispatch for a single task/model/mode combo."""
    task = load_task(task_id)
    if not task:
        return False

    model_cfg = MODEL_MAP.get(model)
    if not model_cfg:
        print("[ERROR] Unknown model: %s" % model)
        print("  Available: %s" % ", ".join(sorted(MODEL_MAP.keys())))
        return False

    nucleus = task.get("target_nucleus", "N03").lower()
    cli = model_cfg["cli"]

    # Check if mode is supported for this task
    mode_key = "mode_%s_prompt" % mode.lower()
    if task.get(mode_key) == "false":
        print("[SKIP] %s mode %s not supported for task %s" % (model, mode, task_id))
        return False

    print("")
    print("=" * 60)
    print("STRESS TEST: %s | model=%s | mode=%s" % (task_id, model, mode))
    print("  kind=%s | pillar=%s | nucleus=%s | complexity=%s" % (
        task.get("target_kind", "?"),
        task.get("target_pillar", "?"),
        task.get("target_nucleus", "?"),
        task.get("complexity", "?"),
    ))
    print("=" * 60)

    # Write handoff
    handoff_path = write_handoff(task, model, mode)
    print("[HANDOFF] %s" % handoff_path)

    # Dispatch
    ok = dispatch(nucleus, cli, task_id, model)
    if ok:
        print("[OK] Dispatched. Monitor with: bash _spawn/dispatch.sh status")
        print("     Collect with: python _tools/cex_stress_runner.py --collect --task %s --model %s --mode %s" % (
            task_id, model, mode))
    else:
        print("[WARN] Dispatch returned non-zero. Check process manually.")

    return ok


def run_wave(wave_num, model=None, mode=None):
    """Run all tasks in a wave."""
    tasks = WAVE_MAP.get(wave_num)
    if not tasks:
        print("[ERROR] Unknown wave: %d" % wave_num)
        print("  Available waves: %s" % ", ".join(str(k) for k in sorted(WAVE_MAP.keys())))
        return

    target_model = model or "opus"
    target_mode = mode or "A"

    print("")
    print("WAVE %d: %d tasks (%s)" % (wave_num, len(tasks), ", ".join(tasks)))
    print("  model=%s, mode=%s" % (target_model, target_mode))
    print("")

    for tid in tasks:
        run_task(tid, target_model, target_mode)
        print("")


# ================================================================
# LIST COMMAND
# ================================================================

def show_tasks():
    """Show all available tasks with metadata."""
    print("")
    print("STRESS TEST TASKS (T01-T09)")
    print("=" * 80)
    print("%-6s  %-24s  %-18s  %-8s  %-8s  %s" % (
        "ID", "NAME", "KIND", "PILLAR", "COMPLEX", "NUCLEUS"))
    print("-" * 80)

    all_tasks = list_all_tasks()
    for tid in all_tasks:
        task = load_task(tid)
        if not task:
            continue
        print("%-6s  %-24s  %-18s  %-8s  %-8s  %s" % (
            task.get("task_id", "?"),
            task.get("task_name", "?")[:24],
            task.get("target_kind", "?")[:18],
            task.get("target_pillar", "?"),
            task.get("complexity", "?"),
            task.get("target_nucleus", "?"),
        ))

    print("")
    print("WAVE MAP:")
    for w, tids in sorted(WAVE_MAP.items()):
        print("  Wave %d: %s" % (w, ", ".join(tids)))
    print("")
    print("MODELS: %s" % ", ".join(sorted(MODEL_MAP.keys())))
    print("MODES:  A (full 8F) | B (natural) | C (minimal)")
    print("")


# ================================================================
# CLI
# ================================================================

def main():
    parser = argparse.ArgumentParser(
        description="CEX Stress Runner -- experiment runner for STRESS_TEST_DECOMPOSE",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  %(prog)s --task T01 --model opus --mode A      Dispatch T01 to opus\n"
            "  %(prog)s --task all --model haiku --mode B      Dispatch all tasks\n"
            "  %(prog)s --wave 1 --model sonnet                Run Wave 1 tasks\n"
            "  %(prog)s --collect --task T01 --model opus      Collect results\n"
            "  %(prog)s --results                              Show results table\n"
            "  %(prog)s --matrix                               Show capability matrix\n"
            "  %(prog)s --list                                 Show all tasks\n"
        ),
    )

    # Action flags (mutually exclusive group)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--results", action="store_true",
                        help="Show current results summary")
    action.add_argument("--matrix", action="store_true",
                        help="Show capability matrix from results")
    action.add_argument("--collect", action="store_true",
                        help="Collect results for a completed task")
    action.add_argument("--list", action="store_true",
                        help="List all available tasks")

    # Task selection
    parser.add_argument("--task", type=str,
                        help="Task ID (T01-T09) or 'all'")
    parser.add_argument("--wave", type=int, choices=[1, 2, 3, 4],
                        help="Run all tasks in a wave (1-4)")

    # Model and mode
    parser.add_argument("--model", type=str, default="opus",
                        choices=sorted(MODEL_MAP.keys()),
                        help="Model to use (default: opus)")
    parser.add_argument("--mode", type=str, default="A",
                        choices=["A", "B", "C"],
                        help="Prompt mode: A=full 8F, B=natural, C=minimal")

    args = parser.parse_args()

    # --- Action dispatch ---

    if args.results:
        show_results()
        return

    if args.matrix:
        show_matrix()
        return

    if args.list:
        show_tasks()
        return

    if args.collect:
        if not args.task:
            print("[ERROR] --collect requires --task")
            sys.exit(1)
        task_ids = list_all_tasks() if args.task.lower() == "all" else [args.task]
        for tid in task_ids:
            result = collect_result(tid, args.model, args.mode)
            if result:
                record_result(result)
        print("")
        print("[DONE] Results recorded to %s" % str(RESULTS_FILE))
        return

    # --- Dispatch mode ---

    if args.wave:
        run_wave(args.wave, model=args.model, mode=args.mode)
        return

    if args.task:
        task_ids = list_all_tasks() if args.task.lower() == "all" else [args.task]
        for tid in task_ids:
            run_task(tid, args.model, args.mode)
        return

    # No action specified -- show help
    parser.print_help()
    print("")
    show_tasks()


if __name__ == "__main__":
    main()
