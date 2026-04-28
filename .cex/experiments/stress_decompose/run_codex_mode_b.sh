#!/bin/bash
# STRESS_TEST_DECOMPOSE: Codex Mode B batch runner (T01, T05, T07, T08)
# Mode B = Opus THINK (F1-F4) -> Codex GENERATE (F6) -> Tools VALIDATE (F7-F8)
# Usage: bash .cex/experiments/stress_decompose/run_codex_mode_b.sh

RESULTS=".cex/experiments/stress_decompose/results/stress_results.tsv"
HANDOFF=".cex/runtime/handoffs/n03_task_codex.md"
PP_DIR=".cex/experiments/stress_decompose/prompt_packages"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')
TIMEOUT=300  # 5 min per task

# Codex tasks: code-focused subset (T01, T05, T07, T08 per spec)
TASKS=(
  "T01|pp_T01_simple_kc.md|knowledge_card|N04_knowledge/P01_knowledge/kc_prompt_caching_strategies_codex_b.md|prompt caching strategies"
  "T05|pp_T05_pipeline_template.md|pipeline_template|N03_engineering/P12_orchestration/p12_pt_ci_cd_artifact_validation_codex_b.md|CI/CD artifact validation pipeline"
  "T07|pp_T07_fix_broken.md|bugloop|N03_engineering/P11_feedback/p11_bl_fix_broken_codex_b.md|fix broken artifact"
  "T08|pp_T08_score_evolve.md|optimizer|N03_engineering/P11_feedback/p11_opt_score_evolve_codex_b.md|score and evolve"
)

echo "[STRESS] Codex Mode B (8F Decomposed): T01, T05, T07, T08"
echo ""

for entry in "${TASKS[@]}"; do
  IFS='|' read -r TASK_ID PP_FILE KIND OUTPUT_PATH DESC <<< "$entry"
  echo "=== $TASK_ID: $KIND ($DESC) [Mode B - Codex] ==="
  START_S=$(date +%s)

  PP_CONTENT=$(cat "$PP_DIR/$PP_FILE" 2>/dev/null)

  cat > "$HANDOFF" << HANDOFF_EOF
---
nucleus: N03
task: dispatch
mission: STRESS_TEST_DECOMPOSE
mode: B
model: codex-gpt-4.1
test_id: CODEX-B-${TASK_ID}
created: $(date +%Y-%m-%d)
---

# Task for N03

## STRESS_TEST_DECOMPOSE -- Codex Mode B (Decomposed), Task ${TASK_ID}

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
4. Run: \`git commit -m "[TEST-CODEX-B] ${TASK_ID} ${KIND}: ${DESC}"\`
HANDOFF_EOF

  # Dispatch codex
  bash _spawn/dispatch.sh solo-codex n03 "STRESS_TEST_DECOMPOSE: Codex Mode B ${TASK_ID}" 2>/dev/null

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
    # Wait up to 120s for Codex to finish post-write steps
    COMMIT_WAIT=0
    while [ $COMMIT_WAIT -lt 120 ]; do
      git log --oneline --since="5 minutes ago" 2>/dev/null | grep -qi "codex.*${TASK_ID}" && break
      sleep 15
      COMMIT_WAIT=$((COMMIT_WAIT + 15))
      echo "  ... waiting for commit (${COMMIT_WAIT}s)"
    done
    # Codex may not commit -- auto-commit if needed
    git add "$OUTPUT_PATH" 2>/dev/null
    git diff --cached --quiet 2>/dev/null || git commit -m "[TEST-CODEX-B] ${TASK_ID} ${KIND}: ${DESC}" 2>/dev/null

    SCORE=$(python _tools/cex_score.py --structural "$OUTPUT_PATH" 2>/dev/null | grep "Structural Score" | grep -o '[0-9]*/10' || echo "0/10")
    SCORE_NUM=$(echo "$SCORE" | grep -o '^[0-9]*')
    WIKILINKS=$(grep -c '\[\[' "$OUTPUT_PATH" 2>/dev/null || echo 0)

    F5=1; F6=1
    F7=$( [ "$SCORE_NUM" -ge 7 ] && echo 1 || echo 0 )
    F8=1  # auto-committed by boot script or this runner

    echo "$TIMESTAMP	$TASK_ID	codex-gpt41	B	1	1	1	1	$F5	$F6	$F7	$F8	$SCORE_NUM	$REAL_ELAPSED	$DESC" >> "$RESULTS"
    echo "[OK] $TASK_ID: score=$SCORE, time=${REAL_ELAPSED}s"
  else
    echo "$TIMESTAMP	$TASK_ID	codex-gpt41	B	1	1	1	1	0	0	0	0	0	$REAL_ELAPSED	TIMEOUT: $DESC" >> "$RESULTS"
    echo "[TIMEOUT] $TASK_ID after ${TIMEOUT}s"
  fi

  # Kill codex process
  bash _spawn/dispatch.sh stop n03 2>/dev/null | tail -1
  sleep 5
  echo ""
done

echo "[STRESS] Codex Mode B complete"
echo "[STRESS] Results in $RESULTS"
