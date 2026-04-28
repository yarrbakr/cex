#!/bin/bash
# STRESS_TEST_DECOMPOSE: Ollama Mode C batch runner (minimal, T1-T6 only)
# Usage: bash .cex/experiments/stress_decompose/run_ollama_mode_c.sh llama3.1:8b
#        bash .cex/experiments/stress_decompose/run_ollama_mode_c.sh qwen3:14b
#
# Mode C = raw prompt package -> generate -> score. No 8F overhead.
# Tests: can the model produce valid output from pre-compiled instructions alone?

MODEL="${1:-llama3.1:8b}"
MODEL_SHORT=$(echo "$MODEL" | tr ':.' '_')
PP_DIR=".cex/experiments/stress_decompose/prompt_packages"
OUT_DIR=".cex/experiments/stress_decompose/outputs/${MODEL_SHORT}_C"
RESULTS=".cex/experiments/stress_decompose/results/stress_results.tsv"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')

mkdir -p "$OUT_DIR"

echo "[STRESS] Ollama Mode C (minimal): $MODEL"
echo "[STRESS] Output: $OUT_DIR"
echo ""

# Mode C = T1-T6 only (no tool tasks T7-T9)
TASKS=(
  "T01:pp_T01_simple_kc.md:knowledge_card:prompt caching strategies"
  "T02:pp_T02_system_prompt.md:system_prompt:code review agent"
  "T03:pp_T03_agent_scaffold.md:agent:dependency scanner"
  "T04:pp_T04_scoring_rubric.md:scoring_rubric:API documentation quality"
  "T05:pp_T05_pipeline_template.md:pipeline_template:CI/CD artifact validation"
  "T06:pp_T06_full_workflow.md:workflow:artifact review cycle"
)

for entry in "${TASKS[@]}"; do
  IFS=':' read -r TASK_ID PP_FILE KIND DESC <<< "$entry"
  echo "=== $TASK_ID: $KIND ($DESC) [Mode C] ==="
  START_S=$(date +%s)

  # Mode C: direct Ollama API call with prompt package as system prompt
  PACKAGE_CONTENT=$(cat "$PP_DIR/$PP_FILE")
  PROMPT="Generate a complete CEX artifact based on these instructions. Output ONLY the artifact markdown (frontmatter + body). No explanations.

$PACKAGE_CONTENT"

  # Use ollama API directly for minimal overhead
  python -c "
import json, sys, time
try:
    import requests
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'requests', '-q'])
    import requests

prompt = open('$PP_DIR/$PP_FILE', encoding='utf-8', errors='ignore').read()
system = 'You are a CEX artifact builder. Generate ONLY the artifact markdown with YAML frontmatter and structured body. No explanations or commentary.'
user = f'Generate a complete {\"$KIND\"} artifact about {\"$DESC\"} based on this prompt package:\n\n{prompt}'

try:
    r = requests.post('http://localhost:11434/api/generate', json={
        'model': '$MODEL',
        'prompt': user,
        'system': system,
        'stream': False,
        'options': {'num_predict': 4096, 'temperature': 0.3}
    }, timeout=600)
    data = r.json()
    output = data.get('response', '')
    with open('$OUT_DIR/${TASK_ID}_${KIND}.md', 'w', encoding='utf-8') as f:
        f.write(output)
    print(f'[OK] Generated {len(output)} chars')
except Exception as e:
    print(f'[FAIL] {e}')
    sys.exit(1)
" 2>&1

  END_S=$(date +%s)
  ELAPSED=$((END_S - START_S))

  OUTPUT_FILE="$OUT_DIR/${TASK_ID}_${KIND}.md"
  SCORE_NUM=0
  if [ -f "$OUTPUT_FILE" ] && [ -s "$OUTPUT_FILE" ]; then
    SCORE=$(python _tools/cex_score.py --structural "$OUTPUT_FILE" 2>/dev/null | grep -o '[0-9]*/10' | head -1 || echo "0/10")
    SCORE_NUM=$(echo "$SCORE" | grep -o '^[0-9]*')
    F6=1; F7=0; F8=0
    [ "$SCORE_NUM" -lt 5 ] 2>/dev/null && F6=0
    echo "$TIMESTAMP	$TASK_ID	$MODEL_SHORT	C	1	1	1	1	0	$F6	$F7	$F8	$SCORE_NUM	$ELAPSED	$DESC" >> "$RESULTS"
    echo "[OK] $TASK_ID: score=$SCORE, time=${ELAPSED}s"
  else
    echo "$TIMESTAMP	$TASK_ID	$MODEL_SHORT	C	1	1	1	1	0	0	0	0	0	$ELAPSED	FAIL: $DESC" >> "$RESULTS"
    echo "[FAIL] $TASK_ID: no output, time=${ELAPSED}s"
  fi

  echo ""
done

echo "[STRESS] Ollama Mode C complete: $MODEL"
git add "$OUT_DIR/" "$RESULTS" 2>/dev/null
git commit -m "[TEST-OLLAMA-C] ${MODEL_SHORT}: Mode C complete (T1-T6)" 2>/dev/null || true
