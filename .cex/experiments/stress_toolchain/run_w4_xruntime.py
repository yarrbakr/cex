#!/usr/bin/env python3
"""W4: Cross-Runtime Quality Parity -- 10 kinds x 3 runtimes."""
import subprocess, time, re, sys
from pathlib import Path

RESULTS = Path(".cex/experiments/stress_toolchain/results/cross_runtime_results.tsv")
RUNNER = "_tools/cex_8f_runner.py"
PKG_DIR = Path(".cex/runtime/packages")

KINDS = [
    "knowledge_card", "agent", "system_prompt", "workflow", "scoring_rubric",
    "pipeline_template", "landing_page", "prompt_template", "api_client", "decision_record",
]

RUNTIMES = [
    ("claude", "A", "opus-4-6"),
    ("gemini", "B", "gemini-2.5-flash-lite"),
    ("codex", "B", "codex-gpt-4.1"),
]


def run_mode_a(kind, model):
    start = time.time()
    try:
        result = subprocess.run(
            [sys.executable, RUNNER,
             f"create a sample {kind} for CEXAI",
             "--kind", kind, "--mode", "A", "--execute", "--verbose"],
            capture_output=True, text=True, timeout=180, encoding="utf-8", errors="replace"
        )
        output = result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        output = "TIMEOUT"
    except Exception as e:
        output = f"ERROR: {e}"
    return output, int(time.time() - start)


def run_mode_b(kind, model):
    start = time.time()
    # Stage 1: pre-compile prompt_package
    try:
        subprocess.run(
            [sys.executable, RUNNER,
             f"create a sample {kind} for CEXAI",
             "--kind", kind, "--mode", "B", "--dry-run"],
            capture_output=True, text=True, timeout=120, encoding="utf-8", errors="replace"
        )
    except Exception:
        pass

    # Find latest prompt_package
    pp_files = sorted(PKG_DIR.glob("pp_*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not pp_files:
        return "ERROR: no prompt_package generated", int(time.time() - start)

    pp_file = pp_files[0]

    # Stage 2: generate on target runtime
    try:
        result = subprocess.run(
            [sys.executable, RUNNER,
             f"create a sample {kind}",
             "--kind", kind, "--mode", "B", "--model", model,
             "--prompt-package", str(pp_file), "--execute"],
            capture_output=True, text=True, timeout=180, encoding="utf-8", errors="replace"
        )
        output = result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        output = "TIMEOUT"
    except Exception as e:
        output = f"ERROR: {e}"
    return output, int(time.time() - start)


def evaluate(output, out_path_hint=None):
    m = re.search(r'saved\s+(\S+\.md)', output)
    out_path = Path(m.group(1)) if m else None

    if out_path and out_path.exists():
        bsize = out_path.stat().st_size
        try:
            doc = subprocess.run(
                [sys.executable, "_tools/cex_doctor.py", str(out_path)],
                capture_output=True, text=True, timeout=30, encoding="utf-8", errors="replace"
            )
            doctor = "PASS" if "FAIL" not in doc.stdout else "FAIL"
        except Exception:
            doctor = "ERROR"
        try:
            comp = subprocess.run(
                [sys.executable, "_tools/cex_compile.py", str(out_path)],
                capture_output=True, text=True, timeout=30, encoding="utf-8", errors="replace"
            )
            compile_status = "PASS" if "error" not in comp.stdout.lower() else "FAIL"
        except Exception:
            compile_status = "ERROR"
        sm = re.search(r'score[=:]\s*([\d.]+)', output)
        score = sm.group(1) if sm else "0"
    else:
        bsize = 0
        doctor = "NO_OUTPUT"
        compile_status = "NO_OUTPUT"
        score = "0"

    return bsize, doctor, compile_status, score


def main():
    total = len(KINDS) * len(RUNTIMES)
    print(f"[XRUNTIME] Starting cross-runtime parity: {len(KINDS)} kinds x {len(RUNTIMES)} runtimes = {total} runs")
    RESULTS.parent.mkdir(parents=True, exist_ok=True)

    with open(RESULTS, "w", encoding="utf-8") as f:
        f.write("kind\truntime\tmode\ttime_s\tbytes\tdoctor\tcompile\tscore\ttimestamp\n")

    run_num = 0
    for kind in KINDS:
        for cli, mode, model in RUNTIMES:
            run_num += 1
            print(f"[XRUNTIME] [{run_num}/{total}] {kind} on {cli} ({model}, Mode {mode})")

            if mode == "A":
                output, elapsed = run_mode_a(kind, model)
            else:
                output, elapsed = run_mode_b(kind, model)

            bsize, doctor, compile_status, score = evaluate(output)
            ts = time.strftime("%Y-%m-%dT%H:%M:%S")

            with open(RESULTS, "a", encoding="utf-8") as f:
                f.write(f"{kind}\t{cli}\t{mode}\t{elapsed}\t{bsize}\t{doctor}\t{compile_status}\t{score}\t{ts}\n")
            print(f"[XRUNTIME] {kind}/{cli}: {doctor} score={score} ({elapsed}s)")

    print(f"\n[XRUNTIME] Complete. Results: {RESULTS}")


if __name__ == "__main__":
    main()
