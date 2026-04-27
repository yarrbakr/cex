---
id: kc_coverage_gap_20260426
kind: knowledge_card
pillar: P01
title: "KC Library Coverage Gap Report"
version: 1.0.0
created: 2026-04-26
author: n04_knowledge
quality: null
tags: [report, coverage, library]
related:
  - p06_kind_cex_artifact_type
  - bld_collaboration_kind
  - bld_architecture_kind
  - p10_out_gap_report
  - spec_mission_100pct_coverage
---

# KC Library Coverage Gap Report

## Summary

`cex_doctor.py` reports **94/98 kinds covered** in the KC Library.
Investigation reveals the 4 "missing" kinds are **not true gaps** -- they are
truncated typos in the hardcoded `ALL_KINDS` list inside `_tools/cex_doctor.py`
(lines 297-396).

## Missing Kinds (per doctor)

| # | ALL_KINDS entry (typo) | Correct kind (kinds_meta) | Pillar | Domain KCs that feed it |
|---|------------------------|--------------------------|--------|------------------------|
| 1 | `enum_de` | `enum_def` | P06 | kc_schema_validation.md |
| 2 | `function_de` | `function_def` | P04 | kc_anthropic_api_patterns.md, kc_openai_api_patterns.md, +13 more |
| 3 | `handof` | `handoff` | P12 | kc_crewai_patterns.md |
| 4 | `type_de` | `type_def` | P06 | kc_schema_validation.md |

## Root Cause

The `ALL_KINDS` list in `cex_doctor.py` was manually authored and contains 4
truncated entries. The domain KCs correctly reference the canonical kind names
(`enum_def`, `function_def`, `handoff`, `type_def`), but the doctor's
intersection check fails because the hardcoded list has shortened variants
(`enum_de`, `function_de`, `handof`, `type_de`).

Additionally, `ALL_KINDS` contains 2 stale entries not present in
`kinds_meta.json`:
- `director` -- no such kind in the 300-kind taxonomy
- `law` -- no such kind in the 300-kind taxonomy

## Fix

Correct the 4 typos and remove the 2 stale entries in
`_tools/cex_doctor.py` `ALL_KINDS` (lines 297-396):

```
enum_de    -> enum_def
function_de -> function_def
handof     -> handoff
type_de    -> type_def
director   -> (remove)
law        -> (remove)
```

After fix, doctor should report **98/98 kinds covered** (assuming the list
count is updated to 96 after removing `director` and `law`, or those are
replaced with valid kinds).

## Actual KC Coverage

All 300 kinds in `kinds_meta.json` have a dedicated `kc_{kind}.md` file in
`N00_genesis/P01_knowledge/library/kind/`. There are 309 KC files total
(9 extra files for kinds not in kinds_meta, such as test utilities and
legacy entries).

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_kind_cex_artifact_type]] | downstream | 0.36 |
| [[bld_collaboration_kind]] | downstream | 0.25 |
| [[bld_architecture_kind]] | downstream | 0.24 |
| [[p10_out_gap_report]] | downstream | 0.23 |
| [[spec_mission_100pct_coverage]] | downstream | 0.22 |
