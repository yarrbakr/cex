---
id: p11_rc_artifact_quality_deep_hydration
kind: regression_check
8f: F7_govern
pillar: P11
nucleus: N05
version: "1.0.0"
created: "2026-05-02"
updated: "2026-05-02"
author: regression-check-builder
name: "Artifact Quality Gate Tightening Lock (DEEP_HYDRATION)"
baseline_ref: "p11_qg_artifact@v1.0.0 (pre-tightening) -- threshold 0.85, 8 hard gates"
threshold: 0
metrics:
  - artifact_threshold_below_0_90
  - art09_wikilink_not_blocking
  - art10_density_not_blocking
  - art02_field_count_below_8
quality: null
tags: [regression_check, n05, artifact_quality, deep_hydration, gating_wrath]
tldr: "Locks p11_qg_artifact tightening: threshold MUST be 0.90, ART09/ART10 MUST be HARD blocking, ART02 MUST require 8 fields. Zero-tolerance regression test for artifact gate softening."
description: "Regression check that locks the DEEP_HYDRATION tightening on p11_qg_artifact. Detects any softening of threshold (0.90), promotion-to-soft of ART09 wikilink HARD gate or ART10 density HARD gate, or contraction of ART02 required field set."
tool: cex_doctor
comparison_mode: absolute
fail_action: block
notify: [n07_orchestrator, n05_ops_owner]
cadence: on_pr
scope: "N05_operations/P11_feedback/quality_gate_artifact.md"
keywords: [regression check, artifact gate lock, threshold 0.90, art09 wikilink hard, art10 density hard, gating wrath, deep hydration]
density_score: 0.94
related:
  - p11_qg_artifact
  - p11_rc_performance_gate_deep_hydration
  - p11_rc_security_gate_deep_hydration
  - p11_rc_wikilink_validity_deep_hydration
  - p11_rc_operations_gate_deep_hydration
---

## Overview

Locks the 4 tightenings applied to `p11_qg_artifact` in mission MISSION_DEEP_HYDRATION_GRID_OF_CREWS. If any of these tightenings is softened (threshold lowered, hard gate demoted to soft, required field count reduced), this regression check WILL fire and block the commit.

## Trigger Condition

This check fires on:

1. Any commit modifying `N05_operations/P11_feedback/quality_gate_artifact.md`
2. Pre-commit hook on every PR
3. Daily scheduled audit via `cex_doctor.py --regression-check`

## Expected Behavior (LOCKED)

| Property | Locked Value | Source line |
|----------|--------------|-------------|
| `Threshold` | `0.90` (was 0.85) | "Threshold raised 0.85 -> 0.90" in scoring formula header |
| `ART09` | HARD, `block: true`, threshold 100% | "All wikilinks `[[target]]` resolve to existing artifacts" row |
| `ART10` | HARD, `block: true`, threshold `>= 0.85` | "Density score >= 0.85" row |
| `ART02` | requires 8 fields (id, kind, pillar, title, version, quality, tags, tldr) | "Required frontmatter fields present" row |

## Failure Assertion (HARD)

The check WILL FAIL if any of these regex/parse conditions hold against the gate file:

```bash
# Assertion 1: Threshold MUST be 0.90 (not 0.85, not lower)
grep -E "^Pass condition.*artifact_score >= 0\.90" N05_operations/P11_feedback/quality_gate_artifact.md
# exit 1 == FAIL (threshold softened)

# Assertion 2: ART09 row MUST exist with block=true
grep -E "^\| ART09 \|.*\| true \|" N05_operations/P11_feedback/quality_gate_artifact.md
# exit 1 == FAIL (wikilink demoted)

# Assertion 3: ART10 row MUST exist with block=true
grep -E "^\| ART10 \|.*\| true \|" N05_operations/P11_feedback/quality_gate_artifact.md
# exit 1 == FAIL (density demoted)

# Assertion 4: ART02 description MUST list 8 fields
grep -E "ART02.*id, kind, pillar, title, version, quality, tags, tldr" N05_operations/P11_feedback/quality_gate_artifact.md
# exit 1 == FAIL (field set contracted)
```

## Runnable Command

```bash
# Single-shot full regression check
python _tools/cex_doctor.py --regression-check p11_rc_artifact_quality_deep_hydration

# Equivalent shell pipeline (deterministic, no Python required)
bash N05_operations/P11_feedback/regression_check_artifact_quality_deep_hydration.sh.inline
```

Inline shell pipeline (paste into shell):

```bash
GATE=N05_operations/P11_feedback/quality_gate_artifact.md
A1=$(grep -E "^Pass condition.*artifact_score >= 0\.90" "$GATE" | wc -l)
A2=$(grep -E "^\| ART09 \|.*\| true \|" "$GATE" | wc -l)
A3=$(grep -E "^\| ART10 \|.*\| true \|" "$GATE" | wc -l)
A4=$(grep -E "ART02.*id, kind, pillar, title, version, quality, tags, tldr" "$GATE" | wc -l)
[ "$A1" -ge 1 ] && [ "$A2" -ge 1 ] && [ "$A3" -ge 1 ] && [ "$A4" -ge 1 ] && echo "PASS" || { echo "FAIL: A1=$A1 A2=$A2 A3=$A3 A4=$A4"; exit 1; }
```

## Failure Protocol

1. **fail_action**: `block` -- commit halted by pre-commit hook
2. **Notify**: `n07_orchestrator` (immediate via signal), `n05_ops_owner` (5 min)
3. **Remediation**: Restore the tightened values; do NOT lower thresholds without N07 approval + new audit evidence
4. **Escalation**: 30 min unresolved -> N07 halts grid dispatch

## 1:1 Mapping (Role 1 -> Role 2)

| Role 1 tightening | Role 2 lock (this artifact) |
|-------------------|------------------------------|
| Threshold 0.85 -> 0.90 | Assertion A1 (regex match) |
| ART09 wikilink WARN -> FAIL | Assertion A2 (block=true row) |
| ART10 density WARN -> FAIL | Assertion A3 (block=true row) |
| ART02 fields 5 -> 8 | Assertion A4 (field list match) |

## Boundary

This is a `regression_check` (P07/P11 lifecycle): it locks behavior against drift. NOT a `quality_gate` (which evaluates fresh artifacts) and NOT a `validator` (which checks technical pass/fail).

## Sin Lens

Gating Wrath -- a tightened gate without a regression test rots within 90 days. This test exists because softening a gate is the most common drift class observed in CEX history (HYBRID_REVIEW3-7 audits).

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_artifact]] | upstream (gate this locks) | 0.62 |
| [[p11_rc_performance_gate_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_security_gate_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_wikilink_validity_deep_hydration]] | sibling | 0.45 |
| [[p11_rc_operations_gate_deep_hydration]] | sibling | 0.45 |
