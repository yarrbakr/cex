---
id: p11_rc_operations_gate_deep_hydration
kind: regression_check
8f: F7_govern
pillar: P11
nucleus: N05
version: "1.0.0"
created: "2026-05-02"
updated: "2026-05-02"
author: regression-check-builder
name: "Operations (Railway) Gate Tightening Lock (DEEP_HYDRATION)"
baseline_ref: "p11_qg_railway_superintendent@v4.0.0 (pre-tightening) -- threshold 0.88, G01 30s, G08 500ms with 5min persistence"
threshold: 0
metrics:
  - ops_threshold_below_0_92
  - g01_smoke_above_20s
  - g05_g01_rollback_above_30s
  - g08_latency_above_350ms_or_persistence_window_present
quality: null
tags: [regression_check, n05, operations, railway, deep_hydration, gating_wrath]
tldr: "Locks p11_qg_railway_superintendent tightening: threshold MUST be 0.92, G01 smoke MUST be <=20s, rollback SLA MUST be <=30s, G08 latency MUST be <350ms with immediate block. Zero-tolerance regression test for ops gate softening."
description: "Regression check that locks the DEEP_HYDRATION tightening on p11_qg_railway_superintendent. Detects any softening of threshold, smoke window, rollback SLA, or latency persistence window."
tool: cex_doctor
comparison_mode: absolute
fail_action: block
notify: [n07_orchestrator, n05_ops_owner, deploy_oncall]
cadence: on_pr
scope: "N05_operations/P11_feedback/quality_gate_operations.md"
keywords: [regression check, ops gate lock, railway, threshold 0.92, smoke 20s, rollback 30s, latency 350ms, gating wrath]
density_score: 0.94
related:
  - p11_qg_railway_superintendent
  - p11_rc_artifact_quality_deep_hydration
  - p11_rc_performance_gate_deep_hydration
  - p11_rc_security_gate_deep_hydration
  - p11_rc_wikilink_validity_deep_hydration
---

## Overview

Locks the 4 tightenings applied to `p11_qg_railway_superintendent` (operations gate) in mission MISSION_DEEP_HYDRATION_GRID_OF_CREWS. Production deploy gate is the most critical class of operations gate; this lock has zero-tolerance.

## Trigger Condition

This check fires on:

1. Any commit modifying `N05_operations/P11_feedback/quality_gate_operations.md`
2. Pre-commit hook on every PR
3. Daily scheduled audit via `cex_doctor.py --regression-check`

## Expected Behavior (LOCKED)

| Property | Locked Value | Source line |
|----------|--------------|-------------|
| `Threshold` | `0.94` (was 0.90) gate-level | Definition table "Threshold | 0.94" |
| `Pass threshold` | `>= 0.92` (was 0.88) | "Pass condition" section |
| `G01 smoke` | `<= 20s` (was 30s) | "Deploy smoke test passes within 20 seconds" row |
| `G05/G01 rollback SLA` | `30s` (was 60s) | rollback FAIL action columns |
| `G08 latency` | `< 350ms` (was 500ms) with immediate block (no persistence window) | "API response latency p95" row |

## Failure Assertion (HARD)

```bash
# Assertion 1: Definition table threshold MUST be 0.94
grep -E "^\| Threshold \| 0\.94" N05_operations/P11_feedback/quality_gate_operations.md
# exit 1 == FAIL

# Assertion 2: Pass condition MUST be >= 0.92
grep -E "operational_readiness_score >= 0\.92" N05_operations/P11_feedback/quality_gate_operations.md
# exit 1 == FAIL

# Assertion 3: G01 smoke MUST be <= 20s
grep -E "^\| G01 \|.*<= 20s" N05_operations/P11_feedback/quality_gate_operations.md
# exit 1 == FAIL

# Assertion 4: rollback SLA MUST be 30s on G01/G05
grep -E "^\| G05 \|.*rollback within 30s" N05_operations/P11_feedback/quality_gate_operations.md
# exit 1 == FAIL

# Assertion 5: G08 MUST be < 350ms with immediate block (no persistence window)
grep -E "^\| G08 \|.*< 350ms.*block next deploy IMMEDIATELY" N05_operations/P11_feedback/quality_gate_operations.md
# exit 1 == FAIL
```

## Runnable Command

```bash
# Single-shot full regression check
python _tools/cex_doctor.py --regression-check p11_rc_operations_gate_deep_hydration
```

Inline shell pipeline:

```bash
GATE=N05_operations/P11_feedback/quality_gate_operations.md
A1=$(grep -cE "^\| Threshold \| 0\.94" "$GATE")
A2=$(grep -cE "operational_readiness_score >= 0\.92" "$GATE")
A3=$(grep -cE "^\| G01 \|.*<= 20s" "$GATE")
A4=$(grep -cE "^\| G05 \|.*rollback within 30s" "$GATE")
A5=$(grep -cE "^\| G08 \|.*< 350ms.*block next deploy IMMEDIATELY" "$GATE")
[ "$A1" -ge 1 ] && [ "$A2" -ge 1 ] && [ "$A3" -ge 1 ] && [ "$A4" -ge 1 ] && [ "$A5" -ge 1 ] && echo "PASS" || { echo "FAIL: A1=$A1 A2=$A2 A3=$A3 A4=$A4 A5=$A5"; exit 1; }
```

## Failure Protocol

1. **fail_action**: `block` -- production deploy halted
2. **Notify**: `n07_orchestrator` (immediate), `n05_ops_owner` (5 min), `deploy_oncall` (10 min)
3. **Remediation**: Restore tightened values. Softening operations thresholds requires fresh load test evidence + Railway metrics dashboard proof + N07 approval.
4. **Escalation**: 15 min unresolved -> N07 halts grid + opens deploy freeze

## 1:1 Mapping (Role 1 -> Role 2)

| Role 1 tightening | Role 2 lock |
|-------------------|-------------|
| Threshold 0.90 -> 0.94 (gate) and 0.88 -> 0.92 (pass) | Assertions A1 + A2 |
| G01 smoke 30s -> 20s | Assertion A3 |
| G05/G01 rollback SLA 60s -> 30s | Assertion A4 |
| G08 latency 500ms -> 350ms with immediate block | Assertion A5 |

## Boundary

`regression_check` -- locks behavior. NOT `quality_gate` NOR `validator` NOR `deploy_checklist`.

## Sin Lens

Gating Wrath -- a deploy gate that tolerates 60s rollback windows is the gate that ships outages. Production cannot tolerate ambiguity at the deploy boundary. This lock WILL fire on every PR that softens these thresholds.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_railway_superintendent]] | upstream (gate this locks) | 0.65 |
| [[p11_rc_artifact_quality_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_performance_gate_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_security_gate_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_wikilink_validity_deep_hydration]] | sibling | 0.45 |
