---
id: p11_rc_wikilink_validity_deep_hydration
kind: regression_check
8f: F7_govern
pillar: P11
nucleus: N05
version: "1.0.0"
created: "2026-05-02"
updated: "2026-05-02"
author: regression-check-builder
name: "Wikilink Validity Gate Tightening Lock (DEEP_HYDRATION)"
baseline_ref: "p11_qg_wikilink_validity@v1.0.0 (pre-tightening) -- 90% soft threshold, narrative-only criteria"
threshold: 0
metrics:
  - wl01_not_blocking
  - wl02_kind_match_missing
  - wl03_compile_check_missing
  - wl04_cycle_check_missing
  - wl05_orphan_lifecycle_missing
quality: null
tags: [regression_check, n05, wikilink, deep_hydration, gating_wrath]
tldr: "Locks p11_qg_wikilink_validity tightening: WL01 MUST be HARD blocking, WL02-WL05 MUST exist as HARD gates, runnable commands MUST be present. Zero-tolerance regression test for wikilink gate softening."
description: "Regression check that locks the DEEP_HYDRATION tightening on p11_qg_wikilink_validity. Detects any softening of WL01 hard gate, removal of WL02-WL05, or removal of runnable validation commands."
tool: cex_doctor
comparison_mode: absolute
fail_action: block
notify: [n07_orchestrator, n05_ops_owner]
cadence: on_pr
scope: "N05_operations/P11_feedback/p11_qg_wikilink_validity.md"
keywords: [regression check, wikilink gate lock, wl01 hard, wl02 kind match, wl03 compile, wl04 cycle, wl05 orphan, gating wrath]
density_score: 0.93
related:
  - p11_qg_wikilink_validity
  - p11_qg_crossref_audit_report
  - p11_rc_artifact_quality_deep_hydration
  - p11_rc_performance_gate_deep_hydration
  - p11_rc_security_gate_deep_hydration
---

## Overview

Locks the 5 hard gates added/upgraded on `p11_qg_wikilink_validity` in mission MISSION_DEEP_HYDRATION_GRID_OF_CREWS. The original gate was narrative-only with a 90% soft threshold; the deep hydration converted it to 100% blocking with 5 explicit hard gates and runnable validation commands.

## Trigger Condition

This check fires on:

1. Any commit modifying `N05_operations/P11_feedback/p11_qg_wikilink_validity.md`
2. Pre-commit hook on every PR
3. Daily scheduled audit via `cex_doctor.py --regression-check`

## Expected Behavior (LOCKED)

| Property | Locked Value | Source line |
|----------|--------------|-------------|
| `WL01` | HARD, `block: true`, threshold 100% | "Every `[[target]]` resolves" row |
| `WL02` | HARD, `block: true`, kind match required | "Target artifact has matching `kind`" row |
| `WL03` | HARD, `block: true`, compile check required | "Target artifact compiled successfully" row |
| `WL04` | HARD, `block: true`, 0 cycles at depth 3 | "No circular references" row |
| `WL05` | HARD, archive review on >= 90 days | "No orphan references" row |
| Runnable commands | `cex_doctor.py --check wikilinks` and `cex_index.py --verify-targets` MUST be present | Validation Commands section |

## Failure Assertion (HARD)

```bash
# Assertion 1: WL01 MUST exist with block=true
grep -E "^\| WL01 \|.*\| true \|" N05_operations/P11_feedback/p11_qg_wikilink_validity.md
# exit 1 == FAIL

# Assertion 2: WL02 MUST exist
grep -E "^\| WL02 \|" N05_operations/P11_feedback/p11_qg_wikilink_validity.md
# exit 1 == FAIL

# Assertion 3: WL03 MUST exist
grep -E "^\| WL03 \|" N05_operations/P11_feedback/p11_qg_wikilink_validity.md
# exit 1 == FAIL

# Assertion 4: WL04 MUST exist
grep -E "^\| WL04 \|" N05_operations/P11_feedback/p11_qg_wikilink_validity.md
# exit 1 == FAIL

# Assertion 5: WL05 MUST exist
grep -E "^\| WL05 \|" N05_operations/P11_feedback/p11_qg_wikilink_validity.md
# exit 1 == FAIL

# Assertion 6: cex_doctor.py --check wikilinks command MUST be present
grep -E "cex_doctor\.py --check wikilinks" N05_operations/P11_feedback/p11_qg_wikilink_validity.md
# exit 1 == FAIL
```

## Runnable Command

```bash
# Single-shot full regression check
python _tools/cex_doctor.py --regression-check p11_rc_wikilink_validity_deep_hydration

# Direct gate execution (the gate this locks)
python _tools/cex_doctor.py --check wikilinks
python _tools/cex_index.py --verify-targets
```

Inline shell pipeline:

```bash
GATE=N05_operations/P11_feedback/p11_qg_wikilink_validity.md
A1=$(grep -cE "^\| WL01 \|.*\| true \|" "$GATE")
A2=$(grep -cE "^\| WL02 \|" "$GATE")
A3=$(grep -cE "^\| WL03 \|" "$GATE")
A4=$(grep -cE "^\| WL04 \|" "$GATE")
A5=$(grep -cE "^\| WL05 \|" "$GATE")
A6=$(grep -cE "cex_doctor\.py --check wikilinks" "$GATE")
[ "$A1" -ge 1 ] && [ "$A2" -ge 1 ] && [ "$A3" -ge 1 ] && [ "$A4" -ge 1 ] && [ "$A5" -ge 1 ] && [ "$A6" -ge 1 ] && echo "PASS" || { echo "FAIL: A1=$A1 A2=$A2 A3=$A3 A4=$A4 A5=$A5 A6=$A6"; exit 1; }
```

## Failure Protocol

1. **fail_action**: `block`
2. **Notify**: `n07_orchestrator` (immediate), `n05_ops_owner` (5 min)
3. **Remediation**: Restore the 5 hard gates and runnable commands. The gate's original 90% soft threshold MUST NOT return.
4. **Escalation**: 30 min unresolved -> N07 halts grid

## 1:1 Mapping (Role 1 -> Role 2)

| Role 1 tightening | Role 2 lock |
|-------------------|-------------|
| WL01 WARN -> FAIL (was 90% soft) | Assertion A1 |
| WL02 added (kind match HARD) | Assertion A2 |
| WL03 added (compile check HARD) | Assertion A3 |
| WL04 added (cycle check HARD) | Assertion A4 |
| WL05 added (orphan lifecycle HARD) | Assertion A5 |
| Runnable commands added | Assertion A6 |

## Boundary

`regression_check` -- locks behavior. NOT `quality_gate` NOR `validator`.

## Sin Lens

Gating Wrath -- a wikilink gate without runnable commands is decorative. The audit `p11_qg_crossref_audit_report.md` proved this: it explicitly recommended `Add pre-commit hook: verify wikilink targets exist before commit`. This lock ensures that recommendation cannot be removed without the wrath being noticed.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_wikilink_validity]] | upstream (gate this locks) | 0.62 |
| [[p11_qg_crossref_audit_report]] | upstream (incident source) | 0.50 |
| [[p11_rc_artifact_quality_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_performance_gate_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_security_gate_deep_hydration]] | sibling | 0.45 |
