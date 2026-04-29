#!/usr/bin/env bash
# W4: Cross-Runtime Quality Parity — 10 kinds x 3 runtimes
# Usage: bash .cex/experiments/stress_toolchain/run_cross_runtime.sh
set -euo pipefail

RESULTS=".cex/experiments/stress_toolchain/results/cross_runtime_results.tsv"
RUNNER="_tools/cex_8f_runner.py"
PKG_DIR=".cex/runtime/packages"

# Header
echo -e "kind\truntime\tmode\ttime_s\tbytes\tdoctor\tcompile\tscore\ttimestamp" > "$RESULTS"

# 10 highest-value kinds
KINDS=(
  "knowledge_card" "agent" "system_prompt" "workflow" "scoring_rubric"
  "pipeline_template" "landing_page" "prompt_template" "api_client" "decision_record"
)

# Runtimes: Claude Mode A, Gemini Mode B, Codex Mode B
RUNTIMES=("claude:A:opus-4-6" "gemini:B:gemini-2.5-flash-lite" "codex:B:codex-gpt-4.1")

echo "[XRUNTIME] Starting cross-runtime parity: ${#KINDS[@]} kinds x ${#RUNTIMES[@]} runtimes"

for kind in "${KINDS[@]}"; do
  for runtime_spec in "${RUNTIMES[@]}"; do
    IFS=':' read -r cli mode model <<< "$runtime_spec"
    echo "[XRUNTIME] Testing: $kind on $cli ($model, Mode $mode)"
    start_ts=$(date +%s)

    if [ "$mode" = "B" ]; then
      # Pre-compile prompt_package (Stage 1: Opus)
      python "$RUNNER" "create a sample ${kind} for CEXAI" --mode B --dry-run 2>&1 || true
      pp_file=$(ls -t "$PKG_DIR"/pp_*.md 2>/dev/null | head -1 || echo "")

      if [ -n "$pp_file" ]; then
        # Stage 2: generate on target runtime
        output=$(python "$RUNNER" "create a sample ${kind}" \
          --mode B --model "$model" --prompt-package "$pp_file" --execute 2>&1) || true
      else
        output="ERROR: no prompt_package generated"
      fi
    else
      # Mode A: full autonomous
      output=$(python "$RUNNER" "create a sample ${kind} for CEXAI" \
        --mode A --model "$model" --execute 2>&1) || true
    fi

    end_ts=$(date +%s)
    elapsed=$((end_ts - start_ts))

    # Extract results (same as smoke runner)
    out_path=$(echo "$output" | grep -oP 'saved.*?\.md' | head -1 || echo "NONE")

    if [ "$out_path" != "NONE" ] && [ -f "$out_path" ]; then
      bytes=$(wc -c < "$out_path")
      doc_result=$(python _tools/cex_doctor.py "$out_path" 2>&1 | grep -c "FAIL" || echo "0")
      doctor=$( [ "$doc_result" = "0" ] && echo "PASS" || echo "FAIL" )
      comp_result=$(python _tools/cex_compile.py "$out_path" 2>&1 | grep -c "error" || echo "0")
      compile_status=$( [ "$comp_result" = "0" ] && echo "PASS" || echo "FAIL" )
      score=$(echo "$output" | grep -oP 'score[=:]\s*\K[\d.]+' | tail -1 || echo "0")
    else
      bytes=0; doctor="NO_OUTPUT"; compile_status="NO_OUTPUT"; score="0"
    fi

    echo -e "${kind}\t${cli}\t${mode}\t${elapsed}\t${bytes}\t${doctor}\t${compile_status}\t${score}\t$(date -Iseconds)" >> "$RESULTS"
    echo "[XRUNTIME] ${kind}/${cli}: ${doctor} score=${score} (${elapsed}s)"
  done
done

echo "[XRUNTIME] Complete. Results: $RESULTS"
cat "$RESULTS" | column -t
