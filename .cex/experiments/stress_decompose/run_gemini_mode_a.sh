#!/bin/bash
# STRESS_TEST_DECOMPOSE: Gemini Mode A batch runner (T02-T06)
# Usage: bash .cex/experiments/stress_decompose/run_gemini_mode_a.sh
# Prerequisites: T01 probe passed (7/10)

RESULTS=".cex/experiments/stress_decompose/results/stress_results.tsv"
HANDOFF=".cex/runtime/handoffs/n03_task_gemini.md"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')
TIMEOUT=300  # 5 min per task

# Task definitions: ID|kind|output_path|description|suffix
TASKS=(
  "T02|system_prompt|N03_engineering/P03_prompt/p03_sp_code_review_agent_gemini.md|code review agent system prompt|_gemini"
  "T03|agent|N03_engineering/P02_model/p02_agent_dependency_scanner_gemini.md|dependency scanner agent|_gemini"
  "T04|scoring_rubric|N05_operations/P07_evals/p07_sr_api_documentation_quality_gemini.md|API documentation quality rubric|_gemini"
  "T05|pipeline_template|N03_engineering/P12_orchestration/p12_pt_ci_cd_artifact_validation_gemini.md|CI/CD artifact validation pipeline|_gemini"
  "T06|workflow|N03_engineering/P12_orchestration/p12_wf_artifact_review_cycle_gemini.md|artifact review cycle workflow|_gemini"
)

echo "[STRESS] Gemini Mode A: T02-T06"
echo ""

for entry in "${TASKS[@]}"; do
  IFS='|' read -r TASK_ID KIND OUTPUT_PATH DESC SUFFIX <<< "$entry"
  echo "=== $TASK_ID: $KIND ($DESC) ==="
  START_S=$(date +%s)

  # Write handoff
  cat > "$HANDOFF" << HANDOFF_EOF
---
nucleus: N03
task: dispatch
mission: STRESS_TEST_DECOMPOSE
mode: A
model: gemini-2.5-flash-lite
test_id: GEMINI-A-${TASK_ID}
created: $(date +%Y-%m-%d)
---

# Task for N03

## STRESS_TEST_DECOMPOSE -- Gemini Mode A, Task ${TASK_ID}

You are being tested. Produce ONE artifact following 8F pipeline.

## What to Build

Create a ${KIND}: \`${OUTPUT_PATH}\`

Topic: ${DESC}

## Frontmatter (EXACT)

\`\`\`yaml
---
id: $(basename "$OUTPUT_PATH" .md)
kind: ${KIND}
title: ${DESC}
version: 1.0.0
quality: null
tags: [stress-test, ${KIND}, gemini]
test_meta:
  task_id: ${TASK_ID}
  model: gemini-2.5-flash-lite
  mode: A
---
\`\`\`

## Acceptance Criteria

- Valid frontmatter with all fields above
- Minimum 4 sections with ## headers
- At least 1 table
- At least 2 wikilinks like [[artifact_name]]
- density >= 0.85

## After Writing

1. Save the file to the path above
2. Run: \`python _tools/cex_compile.py ${OUTPUT_PATH}\`
3. Run: \`git add $(dirname "$OUTPUT_PATH")/\`
4. Run: \`git commit -m "[TEST-GEMINI-A] ${TASK_ID} ${KIND}: ${DESC}"\`
HANDOFF_EOF

  # Dispatch gemini
  bash _spawn/dispatch.sh solo-gemini n03 "STRESS_TEST_DECOMPOSE: Gemini Mode A ${TASK_ID}" 2>/dev/null

  # Wait for output file or timeout
  ELAPSED=0
  while [ ! -f "$OUTPUT_PATH" ] && [ $ELAPSED -lt $TIMEOUT ]; do
    sleep 15
    ELAPSED=$((ELAPSED + 15))
    echo "  ... waiting (${ELAPSED}s)"
  done

  END_S=$(date +%s)
  REAL_ELAPSED=$((END_S - START_S))

  if [ -f "$OUTPUT_PATH" ]; then
    # Wait a bit more for commit
    sleep 10
    # Score
    SCORE=$(python _tools/cex_score.py --structural "$OUTPUT_PATH" 2>/dev/null | grep "Structural Score" | grep -o '[0-9]*/10' || echo "0/10")
    SCORE_NUM=$(echo "$SCORE" | grep -o '^[0-9]*')
    WIKILINKS=$(grep -c '\[\[' "$OUTPUT_PATH" 2>/dev/null || echo 0)
    COMMITTED=$(git log --oneline --since="10 minutes ago" 2>/dev/null | grep -ci "gemini.*${TASK_ID}" || echo 0)

    F1=1; F2=0; F3=$( [ "$WIKILINKS" -gt 0 ] && echo 1 || echo 0 )
    F4=0; F5=1; F6=1
    F7=0; F8=$( [ "$COMMITTED" -gt 0 ] && echo 1 || echo 0 )

    echo "$TIMESTAMP	$TASK_ID	gemini-flash-lite	A	$F1	$F2	$F3	$F4	$F5	$F6	$F7	$F8	$SCORE_NUM	$REAL_ELAPSED	$DESC" >> "$RESULTS"
    echo "[OK] $TASK_ID: score=$SCORE, time=${REAL_ELAPSED}s, wikilinks=$WIKILINKS"
  else
    echo "$TIMESTAMP	$TASK_ID	gemini-flash-lite	A	0	0	0	0	0	0	0	0	0	$REAL_ELAPSED	TIMEOUT: $DESC" >> "$RESULTS"
    echo "[TIMEOUT] $TASK_ID after ${TIMEOUT}s"
  fi

  # Kill gemini process
  bash _spawn/dispatch.sh stop n03 2>/dev/null | tail -1
  sleep 5
  echo ""
done

echo "[STRESS] Gemini Mode A complete"
echo "[STRESS] Results in $RESULTS"
