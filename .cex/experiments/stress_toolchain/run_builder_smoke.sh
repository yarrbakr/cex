#!/usr/bin/env bash
# W3: Builder Smoke Matrix — run 30 kinds through 8F Mode A
# Usage: bash .cex/experiments/stress_toolchain/run_builder_smoke.sh
set -euo pipefail

RESULTS=".cex/experiments/stress_toolchain/results/builder_smoke_results.tsv"
RUNNER="_tools/cex_8f_runner.py"

# Header
echo -e "kind\tpillar\ttime_s\tbytes\tdoctor\tcompile\tscore\ttimestamp" > "$RESULTS"

# 30 kinds stratified by pillar (3 per pillar)
KINDS=(
  # P01
  "knowledge_card" "glossary_entry" "citation"
  # P02
  "agent" "personality" "model_provider"
  # P03
  "system_prompt" "prompt_template" "chain"
  # P04
  "mcp_server" "api_client" "webhook"
  # P05
  "landing_page" "formatter" "parser"
  # P06
  "input_schema" "type_def" "data_contract"
  # P07
  "scoring_rubric" "benchmark" "llm_judge"
  # P08
  "decision_record" "diagram" "component_map"
  # P09
  "env_config" "feature_flag" "rate_limit_config"
  # P10-P12
  "entity_memory" "quality_gate" "workflow"
)

echo "[SMOKE] Starting builder smoke matrix: ${#KINDS[@]} kinds"

for kind in "${KINDS[@]}"; do
  echo "[SMOKE] Testing: $kind"
  start_ts=$(date +%s)

  # Run 8F Mode A
  output=$(python "$RUNNER" "create a sample ${kind} for CEXAI stress test" \
    --mode A --execute 2>&1) || true

  end_ts=$(date +%s)
  elapsed=$((end_ts - start_ts))

  # Extract output path from runner output
  out_path=$(echo "$output" | grep -oP 'saved.*?\.md' | head -1 || echo "NONE")

  # Check doctor
  if [ "$out_path" != "NONE" ] && [ -f "$out_path" ]; then
    bytes=$(wc -c < "$out_path")
    doc_result=$(python _tools/cex_doctor.py "$out_path" 2>&1 | grep -c "FAIL" || echo "0")
    if [ "$doc_result" = "0" ]; then
      doctor="PASS"
    else
      doctor="FAIL"
    fi
    # Check compile
    comp_result=$(python _tools/cex_compile.py "$out_path" 2>&1 | grep -c "error" || echo "0")
    if [ "$comp_result" = "0" ]; then
      compile_status="PASS"
    else
      compile_status="FAIL"
    fi
    # Extract score from runner output
    score=$(echo "$output" | grep -oP 'score[=:]\s*\K[\d.]+' | tail -1 || echo "0")
  else
    bytes=0
    doctor="NO_OUTPUT"
    compile_status="NO_OUTPUT"
    score="0"
  fi

  echo -e "${kind}\t\t${elapsed}\t${bytes}\t${doctor}\t${compile_status}\t${score}\t$(date -Iseconds)" >> "$RESULTS"
  echo "[SMOKE] ${kind}: ${doctor} ${compile_status} score=${score} (${elapsed}s)"
done

echo "[SMOKE] Complete. Results: $RESULTS"
echo "[SMOKE] Total kinds: ${#KINDS[@]}"
cat "$RESULTS" | column -t
