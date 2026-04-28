#!/bin/bash
# STRESS_TEST_DECOMPOSE: Gemini Mode B batch runner (T01-T09)
# Mode B = Opus THINK (F1-F4) -> Gemini GENERATE (F6) -> Tools VALIDATE (F7-F8)
# Prompt packages pre-compiled by Opus in .cex/experiments/stress_decompose/prompt_packages/
# Usage: bash .cex/experiments/stress_decompose/run_gemini_mode_b.sh

RESULTS=".cex/experiments/stress_decompose/results/stress_results.tsv"
HANDOFF=".cex/runtime/handoffs/n03_task_gemini.md"
PP_DIR=".cex/experiments/stress_decompose/prompt_packages"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')
TIMEOUT=300  # 5 min per task

# Task definitions: ID|pp_file|kind|output_path|description
TASKS=(
  "T01|pp_T01_simple_kc.md|knowledge_card|N04_knowledge/P01_knowledge/kc_prompt_caching_strategies_gemini_b.md|prompt caching strategies"
  "T02|pp_T02_system_prompt.md|system_prompt|N03_engineering/P03_prompt/p03_sp_code_review_agent_gemini_b.md|code review agent system prompt"
  "T03|pp_T03_agent_scaffold.md|agent|N03_engineering/P02_model/p02_agent_dependency_scanner_gemini_b.md|dependency scanner agent"
  "T04|pp_T04_scoring_rubric.md|scoring_rubric|N05_operations/P07_evals/p07_sr_api_documentation_quality_gemini_b.md|API documentation quality rubric"
  "T05|pp_T05_pipeline_template.md|pipeline_template|N03_engineering/P12_orchestration/p12_pt_ci_cd_artifact_validation_gemini_b.md|CI/CD artifact validation pipeline"
  "T06|pp_T06_full_workflow.md|workflow|N03_engineering/P12_orchestration/p12_wf_artifact_review_cycle_gemini_b.md|artifact review cycle workflow"
  "T07|pp_T07_fix_broken.md|bugloop|N03_engineering/P11_feedback/p11_bl_fix_broken_gemini_b.md|fix broken artifact"
  "T08|pp_T08_score_evolve.md|optimizer|N03_engineering/P11_feedback/p11_opt_score_evolve_gemini_b.md|score and evolve"
  "T09|pp_T09_crossref_audit.md|quality_gate|N05_operations/P07_evals/p07_qg_crossref_audit_gemini_b.md|cross-reference audit"
)

echo "[STRESS] Gemini Mode B (8F Decomposed): T01-T09"
echo ""

for entry in "${TASKS[@]}"; do
  IFS='|' read -r TASK_ID PP_FILE KIND OUTPUT_PATH DESC <<< "$entry"
  echo "=== $TASK_ID: $KIND ($DESC) [Mode B] ==="
  START_S=$(date +%s)

  # Read prompt package content
  PP_CONTENT=$(cat "$PP_DIR/$PP_FILE" 2>/dev/null)

  # Write handoff with prompt package embedded
  cat > "$HANDOFF" << HANDOFF_EOF
---
nucleus: N03
task: dispatch
mission: STRESS_TEST_DECOMPOSE
mode: B
model: gemini-2.5-flash-lite
test_id: GEMINI-B-${TASK_ID}
created: $(date +%Y-%m-%d)
---

# Task for N03

## STRESS_TEST_DECOMPOSE -- Gemini Mode B (Decomposed), Task ${TASK_ID}

You are being tested in DECOMPOSED mode.
The thinking (F1-F4) has already been done for you.
Your job: GENERATE the artifact following the prompt package below.

## Output Path

Save to: \`${OUTPUT_PATH}\`

## PROMPT PACKAGE (pre-compiled by Opus -- follow exactly)

${PP_CONTENT}

## After Writing

1. Save the file to the exact path above
2. Run: \`python _tools/cex_compile.py ${OUTPUT_PATH}\`
3. Run: \`git add $(dirname "$OUTPUT_PATH")/\`
4. Run: \`git commit -m "[TEST-GEMINI-B] ${TASK_ID} ${KIND}: ${DESC}"\`
HANDOFF_EOF

  # Dispatch gemini
  bash _spawn/dispatch.sh solo-gemini n03 "STRESS_TEST_DECOMPOSE: Gemini Mode B ${TASK_ID}" 2>/dev/null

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
    # Wait up to 120s for Gemini to compile + commit (don't kill early)
    COMMIT_WAIT=0
    while [ $COMMIT_WAIT -lt 120 ]; do
      git log --oneline --since="5 minutes ago" 2>/dev/null | grep -qi "gemini.*${TASK_ID}" && break
      sleep 15
      COMMIT_WAIT=$((COMMIT_WAIT + 15))
      echo "  ... waiting for commit (${COMMIT_WAIT}s)"
    done
    SCORE=$(python _tools/cex_score.py --structural "$OUTPUT_PATH" 2>/dev/null | grep "Structural Score" | grep -o '[0-9]*/10' || echo "0/10")
    SCORE_NUM=$(echo "$SCORE" | grep -o '^[0-9]*')
    WIKILINKS=$(grep -c '\[\[' "$OUTPUT_PATH" 2>/dev/null || echo 0)
    COMMITTED=$(git log --oneline --since="10 minutes ago" 2>/dev/null | grep -ci "gemini.*${TASK_ID}" || echo 0)

    # Mode B: F1-F4 = 1 (pre-done by Opus)
    F5=1; F6=1
    F7=$( [ "$SCORE_NUM" -ge 7 ] && echo 1 || echo 0 )
    F8=$( [ "$COMMITTED" -gt 0 ] && echo 1 || echo 0 )

    echo "$TIMESTAMP	$TASK_ID	gemini-flash-lite	B	1	1	1	1	$F5	$F6	$F7	$F8	$SCORE_NUM	$REAL_ELAPSED	$DESC" >> "$RESULTS"
    echo "[OK] $TASK_ID: score=$SCORE, time=${REAL_ELAPSED}s, wikilinks=$WIKILINKS"
  else
    echo "$TIMESTAMP	$TASK_ID	gemini-flash-lite	B	1	1	1	1	0	0	0	0	0	$REAL_ELAPSED	TIMEOUT: $DESC" >> "$RESULTS"
    echo "[TIMEOUT] $TASK_ID after ${TIMEOUT}s"
  fi

  # Kill gemini process
  bash _spawn/dispatch.sh stop n03 2>/dev/null | tail -1
  sleep 5
  echo ""
done

echo "[STRESS] Gemini Mode B complete"
echo "[STRESS] Results in $RESULTS"

# Commit results
git add .cex/experiments/stress_decompose/ N03_engineering/ N04_knowledge/ N05_operations/ 2>/dev/null
git commit -m "[TEST-GEMINI-B] Mode B complete: T01-T09" 2>/dev/null || true
