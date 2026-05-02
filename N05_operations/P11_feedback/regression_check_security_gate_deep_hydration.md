---
id: p11_rc_security_gate_deep_hydration
kind: regression_check
8f: F7_govern
pillar: P11
nucleus: N05
version: "1.0.0"
created: "2026-05-02"
updated: "2026-05-02"
author: regression-check-builder
name: "Security Gate Tightening Lock (DEEP_HYDRATION)"
baseline_ref: "p11_qg_security@v1.0.0 (pre-tightening) -- threshold 0.90, SEC08 critical-only, COUNCIL divergence 0.2"
threshold: 0
metrics:
  - sec_threshold_below_0_94
  - sec08_severity_above_medium
  - sec11_audit_trail_not_blocking
  - council_divergence_above_0_15
quality: null
tags: [regression_check, n05, security, deep_hydration, gating_wrath]
tldr: "Locks p11_qg_security tightening: threshold MUST be 0.94, SEC08 MUST include MEDIUM CVEs, SEC11 audit_trail MUST be HARD, COUNCIL divergence MUST be <=0.15. Zero-tolerance regression test for security gate softening."
description: "Regression check that locks the DEEP_HYDRATION tightening on p11_qg_security. Detects any softening of threshold, CVE severity floor, audit trail hard gate, or COUNCIL divergence tolerance."
tool: cex_doctor
comparison_mode: absolute
fail_action: block
notify: [n07_orchestrator, n05_ops_owner, security_oncall]
cadence: on_pr
scope: "N05_operations/P11_feedback/quality_gate_security.md"
keywords: [regression check, security gate lock, threshold 0.94, sec08 medium cve, sec11 audit hard, council 0.15, gating wrath]
density_score: 0.94
related:
  - p11_qg_security
  - p11_rc_artifact_quality_deep_hydration
  - p11_rc_performance_gate_deep_hydration
  - p11_rc_wikilink_validity_deep_hydration
  - p11_rc_operations_gate_deep_hydration
---

## Overview

Locks the 4 tightenings applied to `p11_qg_security` in mission MISSION_DEEP_HYDRATION_GRID_OF_CREWS. Security drift is the highest-cost class of gate rot; this lock has no tolerance.

## Trigger Condition

This check fires on:

1. Any commit modifying `N05_operations/P11_feedback/quality_gate_security.md`
2. Pre-commit hook on every PR
3. Daily scheduled audit via `cex_doctor.py --regression-check`

## Expected Behavior (LOCKED)

| Property | Locked Value | Source line |
|----------|--------------|-------------|
| `Threshold` | `0.97` (was 0.95) | Definition table "Threshold | 0.97" |
| `Pass threshold` | `>= 0.94` (was 0.90) | "Pass condition" line |
| `SEC08` | severity floor includes MEDIUM (was critical only) | "0 critical, 0 high, 0 medium" row |
| `SEC11` | HARD, `block: true`, audit trail 100% | "Audit trail for security-sensitive operations" row |
| `COUNCIL divergence` | `> 0.15` triggers BLOCK (was 0.2) | "Block publication if `divergence_score > 0.15`" line |

## Failure Assertion (HARD)

```bash
# Assertion 1: Definition table threshold MUST be 0.97
grep -E "^\| Threshold \| 0\.97" N05_operations/P11_feedback/quality_gate_security.md
# exit 1 == FAIL

# Assertion 2: Pass condition MUST be >= 0.94
grep -E "^Pass condition.*security_score >= 0\.94" N05_operations/P11_feedback/quality_gate_security.md
# exit 1 == FAIL

# Assertion 3: SEC08 MUST include "0 medium"
grep -E "^\| SEC08 \|.*0 medium" N05_operations/P11_feedback/quality_gate_security.md
# exit 1 == FAIL

# Assertion 4: SEC11 MUST exist with block=true
grep -E "^\| SEC11 \|.*\| true \|" N05_operations/P11_feedback/quality_gate_security.md
# exit 1 == FAIL

# Assertion 5: COUNCIL divergence > 0.15 MUST block
grep -E "divergence_score > 0\.15" N05_operations/P11_feedback/quality_gate_security.md
# exit 1 == FAIL
```

## Runnable Command

```bash
# Single-shot full regression check
python _tools/cex_doctor.py --regression-check p11_rc_security_gate_deep_hydration
```

Inline shell pipeline:

```bash
GATE=N05_operations/P11_feedback/quality_gate_security.md
A1=$(grep -cE "^\| Threshold \| 0\.97" "$GATE")
A2=$(grep -cE "^Pass condition.*security_score >= 0\.94" "$GATE")
A3=$(grep -cE "^\| SEC08 \|.*0 medium" "$GATE")
A4=$(grep -cE "^\| SEC11 \|.*\| true \|" "$GATE")
A5=$(grep -cE "divergence_score > 0\.15" "$GATE")
[ "$A1" -ge 1 ] && [ "$A2" -ge 1 ] && [ "$A3" -ge 1 ] && [ "$A4" -ge 1 ] && [ "$A5" -ge 1 ] && echo "PASS" || { echo "FAIL: A1=$A1 A2=$A2 A3=$A3 A4=$A4 A5=$A5"; exit 1; }
```

## Failure Protocol

1. **fail_action**: `block` -- security drift halts all dispatch
2. **Notify**: `n07_orchestrator` (immediate), `n05_ops_owner` (5 min), `security_oncall` (10 min)
3. **Remediation**: Restore tightened values. Softening security thresholds requires user-level approval (per `p11_qg_security` bypass policy) AND fresh CVE scan AND fresh COUNCIL run
4. **Escalation**: 15 min unresolved -> N07 halts ALL grid dispatch + opens S0 incident

## 1:1 Mapping (Role 1 -> Role 2)

| Role 1 tightening | Role 2 lock |
|-------------------|-------------|
| Threshold raised 0.95 -> 0.97 (gate) and 0.90 -> 0.94 (pass) | Assertions A1 + A2 |
| SEC08 severity floor critical -> medium | Assertion A3 |
| SEC11 audit_trail WARN -> FAIL | Assertion A4 |
| COUNCIL divergence 0.2 -> 0.15 | Assertion A5 |

## Boundary

`regression_check` -- locks behavior. NOT `quality_gate` NOR `validator` NOR `safety_policy`.

## Sin Lens

Gating Wrath -- security is the domain where wrath is most justified. A softened security gate does not just rot artifacts; it ships exploitable code. This lock WILL fire on every PR that touches the security gate.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_security]] | upstream (gate this locks) | 0.65 |
| [[p11_rc_artifact_quality_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_performance_gate_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_wikilink_validity_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_operations_gate_deep_hydration]] | sibling | 0.45 |
