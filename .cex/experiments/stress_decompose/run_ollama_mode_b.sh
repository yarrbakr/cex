#!/bin/bash
# STRESS_TEST_DECOMPOSE: Ollama Mode B batch runner
# Usage: bash .cex/experiments/stress_decompose/run_ollama_mode_b.sh llama3.1:8b
#        bash .cex/experiments/stress_decompose/run_ollama_mode_b.sh qwen3:14b

MODEL="${1:-llama3.1:8b}"
MODEL_SHORT=$(echo "$MODEL" | tr ':.' '_')
PP_DIR=".cex/experiments/stress_decompose/prompt_packages"
OUT_DIR=".cex/experiments/stress_decompose/outputs/${MODEL_SHORT}_B"
RESULTS=".cex/experiments/stress_decompose/results/stress_results.tsv"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')

mkdir -p "$OUT_DIR"

echo "[STRESS] Ollama Mode B: $MODEL"
echo "[STRESS] Output: $OUT_DIR"
echo ""

TASKS=(
  "T01:pp_T01_simple_kc.md:knowledge_card:prompt caching strategies"
  "T02:pp_T02_system_prompt.md:system_prompt:code review agent"
  "T03:pp_T03_agent_scaffold.md:agent:dependency scanner"
  "T04:pp_T04_scoring_rubric.md:scoring_rubric:API documentation quality"
  "T05:pp_T05_pipeline_template.md:pipeline_template:CI/CD artifact validation"
  "T06:pp_T06_full_workflow.md:workflow:artifact review cycle"
  "T07:pp_T07_fix_broken.md:bugloop:fix broken artifact"
  "T08:pp_T08_score_evolve.md:optimizer:score and evolve"
  "T09:pp_T09_crossref_audit.md:quality_gate:cross-reference audit"
)

for entry in "${TASKS[@]}"; do
  IFS=':' read -r TASK_ID PP_FILE KIND DESC <<< "$entry"
  echo "=== $TASK_ID: $KIND ($DESC) ==="
  START_S=$(date +%s)

  python _tools/cex_8f_runner.py \
    --execute \
    --model "ollama/$MODEL" \
    --kind "$KIND" \
    --nucleus N03 \
    --context-file "$PP_DIR/$PP_FILE" \
    --output-dir "$OUT_DIR" \
    "$DESC" 2>&1 | tee "$OUT_DIR/${TASK_ID}_log.txt"

  END_S=$(date +%s)
  ELAPSED=$((END_S - START_S))
  EXIT_CODE=$?

  # Check structural score on output
  OUTPUT_FILE=$(ls -t "$OUT_DIR"/*.md 2>/dev/null | head -1)
  SCORE=0
  if [ -f "$OUTPUT_FILE" ] && [ $EXIT_CODE -eq 0 ]; then
    SCORE=$(python _tools/cex_score.py --structural "$OUTPUT_FILE" 2>/dev/null | grep -o '[0-9]*/10' | head -1 || echo "0/10")
    SCORE_NUM=$(echo "$SCORE" | grep -o '^[0-9]*')
    # F-stage scoring for Mode B: F1-F4 = 1 (pre-done), F5-F8 based on output
    F5=1; F6=1; F7=1; F8=1
    [ "$SCORE_NUM" -lt 5 ] 2>/dev/null && F6=0
    [ "$SCORE_NUM" -lt 7 ] 2>/dev/null && F7=0
    echo "$TIMESTAMP	$TASK_ID	$MODEL_SHORT	B	1	1	1	1	$F5	$F6	$F7	$F8	$SCORE_NUM	$ELAPSED	$DESC" >> "$RESULTS"
    echo "[OK] $TASK_ID: score=$SCORE, time=${ELAPSED}s"
  else
    echo "$TIMESTAMP	$TASK_ID	$MODEL_SHORT	B	1	1	1	1	0	0	0	0	0	$ELAPSED	FAIL: $DESC" >> "$RESULTS"
    echo "[FAIL] $TASK_ID: no output or error, time=${ELAPSED}s"
  fi

  echo ""
done

echo "[STRESS] Ollama Mode B complete: $MODEL"
echo "[STRESS] Results appended to $RESULTS"

# Commit results
git add "$OUT_DIR/" "$RESULTS" 2>/dev/null
git commit -m "[TEST-OLLAMA-B] ${MODEL_SHORT}: Mode B complete" 2>/dev/null || true
