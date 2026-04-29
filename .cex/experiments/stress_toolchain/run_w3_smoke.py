#!/usr/bin/env python3
"""W3: Builder Smoke Matrix -- 30 kinds x Mode A via 8F runner."""
import subprocess, time, re, sys
from pathlib import Path

RESULTS = Path(".cex/experiments/stress_toolchain/results/builder_smoke_results.tsv")
RUNNER = "_tools/cex_8f_runner.py"

KINDS = [
    # P01
    "knowledge_card", "glossary_entry", "citation",
    # P02
    "agent", "personality", "model_provider",
    # P03
    "system_prompt", "prompt_template", "chain",
    # P04
    "mcp_server", "api_client", "webhook",
    # P05
    "landing_page", "formatter", "parser",
    # P06
    "input_schema", "type_def", "data_contract",
    # P07
    "scoring_rubric", "benchmark", "llm_judge",
    # P08
    "decision_record", "diagram", "component_map",
    # P09
    "env_config", "feature_flag", "rate_limit_config",
    # P10-P12
    "entity_memory", "quality_gate", "workflow",
]


def run_kind(kind):
    start = time.time()
    try:
        result = subprocess.run(
            [sys.executable, RUNNER,
             f"create a sample {kind} for CEXAI stress test",
             "--kind", kind, "--execute", "--verbose"],
            capture_output=True, text=True, timeout=180, encoding="utf-8", errors="replace"
        )
        output = result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        output = "TIMEOUT"
    except Exception as e:
        output = f"ERROR: {e}"
    elapsed = int(time.time() - start)

    # Extract output path
    m = re.search(r'saved\s+(\S+\.md)', output)
    out_path = Path(m.group(1)) if m else None

    if out_path and out_path.exists():
        bsize = out_path.stat().st_size
        # Run doctor
        try:
            doc = subprocess.run(
                [sys.executable, "_tools/cex_doctor.py", str(out_path)],
                capture_output=True, text=True, timeout=30, encoding="utf-8", errors="replace"
            )
            doctor = "PASS" if "FAIL" not in doc.stdout else "FAIL"
        except Exception:
            doctor = "ERROR"
        # Run compile
        try:
            comp = subprocess.run(
                [sys.executable, "_tools/cex_compile.py", str(out_path)],
                capture_output=True, text=True, timeout=30, encoding="utf-8", errors="replace"
            )
            compile_status = "PASS" if "error" not in comp.stdout.lower() else "FAIL"
        except Exception:
            compile_status = "ERROR"
        # Extract score
        sm = re.search(r'score[=:]\s*([\d.]+)', output)
        score = sm.group(1) if sm else "0"
    else:
        bsize = 0
        doctor = "NO_OUTPUT"
        compile_status = "NO_OUTPUT"
        score = "0"

    return kind, elapsed, bsize, doctor, compile_status, score


def main():
    print(f"[SMOKE] Starting builder smoke matrix: {len(KINDS)} kinds")
    RESULTS.parent.mkdir(parents=True, exist_ok=True)

    with open(RESULTS, "w", encoding="utf-8") as f:
        f.write("kind\ttime_s\tbytes\tdoctor\tcompile\tscore\ttimestamp\n")

    for i, kind in enumerate(KINDS, 1):
        print(f"[SMOKE] [{i}/{len(KINDS)}] Testing: {kind}")
        kind, elapsed, bsize, doctor, compile_status, score = run_kind(kind)
        ts = time.strftime("%Y-%m-%dT%H:%M:%S")
        with open(RESULTS, "a", encoding="utf-8") as f:
            f.write(f"{kind}\t{elapsed}\t{bsize}\t{doctor}\t{compile_status}\t{score}\t{ts}\n")
        print(f"[SMOKE] {kind}: {doctor} {compile_status} score={score} ({elapsed}s)")

    print(f"\n[SMOKE] Complete. Results: {RESULTS}")
    # Print summary
    lines = RESULTS.read_text(encoding="utf-8").strip().split("\n")[1:]
    passed = sum(1 for l in lines if "\tPASS\t" in l)
    print(f"[SMOKE] {passed}/{len(lines)} passed doctor")


if __name__ == "__main__":
    main()
