---
id: p11_rc_performance_gate_deep_hydration
kind: regression_check
8f: F7_govern
pillar: P11
nucleus: N05
version: "1.0.0"
created: "2026-05-02"
updated: "2026-05-02"
author: regression-check-builder
name: "Performance Gate Tightening Lock (DEEP_HYDRATION)"
baseline_ref: "p11_qg_performance@v1.0.0 (pre-tightening) -- threshold 0.85, PERF01 latency 500ms, baseline_age 7d"
threshold: 0
metrics:
  - perf_threshold_below_0_90
  - perf01_latency_above_350ms
  - perf08_regression_not_blocking
  - baseline_age_above_3d
quality: null
tags: [regression_check, n05, performance, deep_hydration, gating_wrath]
tldr: "Locks p11_qg_performance tightening: threshold MUST be 0.90, PERF01 MUST be <350ms, PERF08 MUST be HARD, baseline_age MUST be <=3d. Zero-tolerance regression test for performance gate softening."
description: "Regression check that locks the DEEP_HYDRATION tightening on p11_qg_performance. Detects any softening of threshold, latency window, regression hard gate, or baseline freshness."
tool: cex_doctor
comparison_mode: absolute
fail_action: block
notify: [n07_orchestrator, n05_ops_owner]
cadence: on_pr
scope: "N05_operations/P11_feedback/quality_gate_performance.md"
keywords: [regression check, performance gate lock, threshold 0.90, latency 350ms, regression hard, baseline 3 days, gating wrath]
density_score: 0.93
related:
  - p11_qg_performance
  - p11_rc_artifact_quality_deep_hydration
  - p11_rc_security_gate_deep_hydration
  - p11_rc_wikilink_validity_deep_hydration
  - p11_rc_operations_gate_deep_hydration
---

## Overview

Locks the 4 tightenings applied to `p11_qg_performance` in mission MISSION_DEEP_HYDRATION_GRID_OF_CREWS. If any of these tightenings is softened, this regression check WILL fire and block the commit.

## Trigger Condition

This check fires on:

1. Any commit modifying `N05_operations/P11_feedback/quality_gate_performance.md`
2. Pre-commit hook on every PR
3. Daily scheduled audit via `cex_doctor.py --regression-check`

## Expected Behavior (LOCKED)

| Property | Locked Value | Source line |
|----------|--------------|-------------|
| `Threshold` | `0.92` (was 0.88) | Definition table "Threshold | 0.92" |
| `Pass threshold` | `>= 0.90` (was 0.85) | "Pass condition" line |
| `PERF01` | < 350ms (was < 500ms) | "API response latency p95" row |
| `PERF08` | HARD, `block: true`, regression < 10% | "No latency regression vs baseline" row |
| `baseline_age` | `> 3` days triggers FAIL (was > 7) | "FAIL if `baseline_age > 3`" line |

## Failure Assertion (HARD)

```bash
# Assertion 1: Definition table threshold MUST be 0.92
grep -E "^\| Threshold \| 0\.92" N05_operations/P11_feedback/quality_gate_performance.md
# exit 1 == FAIL

# Assertion 2: Pass condition MUST be >= 0.90
grep -E "^Pass condition.*performance_score >= 0\.90" N05_operations/P11_feedback/quality_gate_performance.md
# exit 1 == FAIL

# Assertion 3: PERF01 MUST be < 350ms
grep -E "^\| PERF01 \|.*< 350ms" N05_operations/P11_feedback/quality_gate_performance.md
# exit 1 == FAIL

# Assertion 4: PERF08 MUST exist with block=true
grep -E "^\| PERF08 \|.*\| true \|" N05_operations/P11_feedback/quality_gate_performance.md
# exit 1 == FAIL

# Assertion 5: baseline_age MUST FAIL on > 3 (not > 7)
grep -E "FAIL if .baseline_age > 3" N05_operations/P11_feedback/quality_gate_performance.md
# exit 1 == FAIL
```

## Runnable Command

```bash
# Single-shot full regression check
python _tools/cex_doctor.py --regression-check p11_rc_performance_gate_deep_hydration
```

Inline shell pipeline:

```bash
GATE=N05_operations/P11_feedback/quality_gate_performance.md
A1=$(grep -cE "^\| Threshold \| 0\.92" "$GATE")
A2=$(grep -cE "^Pass condition.*performance_score >= 0\.90" "$GATE")
A3=$(grep -cE "^\| PERF01 \|.*< 350ms" "$GATE")
A4=$(grep -cE "^\| PERF08 \|.*\| true \|" "$GATE")
A5=$(grep -cE "FAIL if .baseline_age > 3" "$GATE")
[ "$A1" -ge 1 ] && [ "$A2" -ge 1 ] && [ "$A3" -ge 1 ] && [ "$A4" -ge 1 ] && [ "$A5" -ge 1 ] && echo "PASS" || { echo "FAIL: A1=$A1 A2=$A2 A3=$A3 A4=$A4 A5=$A5"; exit 1; }
```

## Failure Protocol

1. **fail_action**: `block`
2. **Notify**: `n07_orchestrator` (immediate), `n05_ops_owner` (5 min)
3. **Remediation**: Restore tightened values; do NOT lower without N07 approval + fresh load test evidence proving no regression in last 30 days
4. **Escalation**: 30 min unresolved -> N07 halts grid

## 1:1 Mapping (Role 1 -> Role 2)

| Role 1 tightening | Role 2 lock |
|-------------------|-------------|
| Threshold raised 0.88 (gate-level) and 0.85 -> 0.90 (pass-level) | Assertions A1 + A2 |
| PERF01 latency 500ms -> 350ms | Assertion A3 |
| PERF08 regression WARN -> FAIL | Assertion A4 |
| baseline_age 7d -> 3d | Assertion A5 |

## Boundary

`regression_check` -- locks behavior. NOT `quality_gate` (evaluates fresh) NOR `validator` (technical pass/fail).

## Sin Lens

Gating Wrath -- a regression that ships at p95=400ms is invisible if the gate tolerates 500ms. Locking 350ms WILL force producers to confront drift early.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_performance]] | upstream (gate this locks) | 0.62 |
| [[p11_rc_artifact_quality_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_security_gate_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_wikilink_validity_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_operations_gate_deep_hydration]] | sibling | 0.45 |
