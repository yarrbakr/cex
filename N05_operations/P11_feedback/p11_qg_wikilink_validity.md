---
id: p11_qg_wikilink_validity
kind: quality_gate
8f: F7_govern
pillar: P11
nucleus: N05
title: "Wikilink Validity Gate (DEEP_HYDRATION tightened)"
version: 2.0.0
created: "2026-04-07"
updated: "2026-05-02"
author: n05_operations
domain: cross-reference-integrity
quality: null
tags: [quality_gate, wikilink, audit, gating_wrath, deep_hydration]
tldr: "Wikilink validity gate: 100% wikilinks MUST resolve to existing artifacts. WARN -> FAIL (DEEP_HYDRATION). Pre-commit blocking; runnable via cex_doctor.py and cex_index.py."
keywords: [wikilink validity, cross reference integrity, broken wikilink block, p11 quality gate, gating wrath]
density_score: 0.92
related:
  - p11_qg_artifact
  - p11_qg_crossref_audit_report
  - regression_check_wikilink_validity_deep_hydration
  - cex_doctor
---

## Overview

Validates that all wikilinks `[[target]]` in artifacts point to indexed, compiled files. **DEEP_HYDRATION change: WARN -> FAIL.** A broken wikilink is a broken edge in the knowledge graph; soft enforcement allowed graph rot.

## Definition

| Property | Value |
|----------|-------|
| Metric | wikilink_resolution_rate |
| Threshold | 1.00 (was 0.90 soft; now 100% hard) |
| Operator | == |
| Scope | All `.md` artifacts under N00-N07, archetypes/, examples/, _docs/ |

## Hard Gates (DEEP_HYDRATION: WARN -> FAIL conversion)

| gate_id | description | threshold | block | tightening_delta |
|---------|-------------|-----------|-------|------------------|
| WL01 | Every `[[target]]` resolves to an existing `.md` file in the repo | 100% (was 90% soft) | true | WARN -> FAIL |
| WL02 | Target artifact has matching `kind` in frontmatter | 100% | true | NEW: explicit kind match |
| WL03 | Target artifact compiled successfully (`.cex/index.json` lookup PASSES) | 100% | true | NEW: explicit compile check |
| WL04 | No circular references (A -> B -> A within depth 3) | 0 cycles | true | NEW: explicit acyclic check |
| WL05 | No orphan references (file exists but is unreferenced for >= 90 days) | flagged for archive review | true (archive policy) | NEW: lifecycle gate |

## Validation Commands (RUNNABLE)

```bash
# WL01: extract + verify all wikilinks
python _tools/cex_doctor.py --check wikilinks
# expected: exit 0 == all resolve; exit 1 == broken link list printed

# WL02-WL03: index lookup
python _tools/cex_index.py --verify-targets
# expected: 0 missing kind, 0 uncompiled

# WL04: cycle detection
python -c "from _tools.cex_index import detect_cycles; cycles = detect_cycles(max_depth=3); exit(1 if cycles else 0)"

# WL05: orphan detection
python _tools/cex_doctor.py --check orphans --age-days 90
# expected: list of files unreferenced for 90 days; archive review action
```

## Pass Criteria

- 100% of wikilinks resolve to existing files (was 90%, now 100%)
- ALL targets have correct `kind` in frontmatter
- ALL targets compiled successfully
- 0 circular references at depth <= 3
- Orphan files >= 90 days old MUST enter archive review

## Fail Criteria (HARD)

- ANY wikilink to non-existent file -> BLOCK commit
- ANY missing `kind` in target frontmatter -> BLOCK commit
- ANY target file uncompiled -> BLOCK commit
- ANY cycle detected at depth <= 3 -> BLOCK commit
- ANY orphan >= 90 days -> archive review required (does not block but signals N07)

## Tightening Rationale (Gating Wrath enforcement)

| Tightening | Reason | Historical incident class |
|------------|--------|---------------------------|
| WL01 WARN -> FAIL | Audit `p11_qg_crossref_audit_report.md` (2026-04-28) found 4.5% broken wikilink rate; "CONDITIONAL PASS" allowed broken links to ship. The audit said `Add pre-commit hook: verify wikilink targets exist before commit` -- this gate fulfills that recommendation. | wikilink_drift -- Q1 2026: 3 broken links in N03_engineering shipped because soft 90% threshold was met. |
| WL02 added (kind match) | Memory record `feedback_wikilinks_are_infrastructure.md`: "wikilinks are infrastructure ... NEVER strip [[]] from artifacts; cex_index.py + cex_semantic_lint.py depend on them". Without `kind` match, the index cannot route the link. | mistyped_link_drift -- April 2026: `[[bld_architecture_role_assignment]]` referenced a kind that did not exist; index built with wrong type. |
| WL03 added (compile check) | A wikilink can resolve to an `.md` file that failed to compile; the link looks valid but the target is dead in the runtime knowledge graph. | uncompiled_target_drift -- February 2026: 7 wikilinks pointed at uncompiled artifacts that doctor flagged but the gate did not block. |
| WL04 added (cycle check) | Circular references at depth 3 are a graph-rot signature; `cex_retriever.py` ranking degrades when cycles are not detected. | retrieval_loop_corruption -- March 2026: A->B->C->A cycle in P12 caused ranker to score A=0.99 incorrectly. |
| WL05 added (orphan lifecycle) | Audit found 2 orphan files (deprecated workflow + legacy audit) that should have entered archive but never did. | archive_drift -- Q1 2026: 14 orphan files persisted >90 days because no gate enforced archive policy. |

## Bypass Policy

- **Allowed by**: N07 Orchestrator (single approver) for documented refactor windows where wikilink targets are being moved.
- **Valid only for**: maximum 60-minute window per refactor.
- **Required record**: refactor_id, scope of broken links, expected restoration time, approver, expiration. Logged to `.cex/runtime/audit/safety_events.jsonl`.
- **FAIL**: bypass without complete record OR after 60min expiry -> block enforced + N07 escalation.

## Actions

| Score | Tier | Action |
|-------|------|--------|
| 100% resolved | PASS | Commit proceeds |
| 99-100% | BLOCK | Single broken link is enough; fix and re-stage |
| < 99% | BLOCK | Major drift; halt all dispatch until repaired |

## 8F Pipeline Function

Primary function: **GOVERN**

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_artifact]] | sibling | 0.42 |
| [[p11_qg_crossref_audit_report]] | upstream | 0.38 |
| [[regression_check_wikilink_validity_deep_hydration]] | downstream | 0.55 |
| [[quality-gate-builder]] | related | 0.40 |
