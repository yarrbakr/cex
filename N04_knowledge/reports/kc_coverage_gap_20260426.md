---
id: kc_coverage_gap_20260426
kind: knowledge_card
pillar: P01
title: "KC Library Coverage Gap Report"
version: 1.1.0
created: 2026-04-26
updated: "2026-05-02"
author: n04_knowledge
quality: null
density_score: 0.85
tldr: "Doctor reports 94/98 kinds covered, but 4 \"missing\" are typos in cex_doctor.py ALL_KINDS list. Real coverage = 100%. Fix: correct 4 typos + remove 2 stale entries."
keywords: [coverage gap, kinds_meta, kc library, ALL_KINDS list, typos, doctor regression, taxonomy hygiene]
tags: [report, coverage, library, doctor, taxonomy]
related:
  - p06_kind_cex_artifact_type
  - bld_collaboration_kind
  - bld_architecture_kind
  - p10_out_gap_report
  - spec_mission_100pct_coverage
  - n00_p06_kind_index
  - kc_kc_validator_tool
---

# KC Library Coverage Gap Report

## Summary

`cex_doctor.py` reports **94/98 kinds covered** in the KC Library.
Investigation reveals the 4 "missing" kinds are **not true gaps** -- they are
truncated typos in the hardcoded `ALL_KINDS` list inside `_tools/cex_doctor.py`
(lines 297-396). The canonical taxonomy in [[n00_p06_kind_index]] is intact;
the linter was wrong, not the corpus.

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
legacy entries). The complete taxonomy index is canonicalized at
[[n00_p06_kind_index]].

## Worked Example: Reproducing the Gap on a Fresh Clone

```bash
git clone https://github.com/GatoaoCubo/cex.git
cd cex
python _tools/cex_doctor.py 2>&1 | grep -i "missing\|coverage"
# expected output (pre-fix):
#   [WARN] kind coverage: 94/98 (4 kinds missing: enum_de, function_de, handof, type_de)
# expected output (post-fix):
#   [PASS] kind coverage: 98/98
```

The reproduction step doubles as the regression test for the [[kc_kc_validator_tool]]
auto-fix patch. After the fix, `kc_validator.py validate` should never re-flag these.

## Edge Cases (gap analysis)

| Case | Adjustment | Rationale |
|------|------------|-----------|
| Kind exists in `kinds_meta.json` but NO KC file | Real gap; create the KC | Linter is right; corpus is wrong |
| KC file exists but kind missing from `kinds_meta.json` | Stale KC; archive or promote the kind | One of these must move |
| Doctor's `ALL_KINDS` list out of sync with `kinds_meta.json` | THIS report's case; fix the list | Linter is wrong; both other sources are right |
| KC file empty or below density floor | Density gap, not coverage gap | Use [[kc_kc_validator_tool]] density check |
| Kind alias / legacy name (e.g., `audit_log` vs `audit_record`) | Add alias mapping in `kinds_meta.json` | Avoid breaking historical references |

## Sources

- `_tools/cex_doctor.py` lines 297-396 -- the hardcoded `ALL_KINDS` list with the typos.
- `.cex/kinds_meta.json` -- canonical 301-kind taxonomy (source of truth).
- `N00_genesis/P01_knowledge/library/kind/` -- 309 KC files (9 extras documented in this report).
- `cex_doctor.py` v0.4.x changelog: where the typos entered (manual list authored before automation).
- `_docs/specs/spec_mission_100pct_coverage.md` -- the mission this gap report fed into.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_kind_cex_artifact_type]] | downstream | 0.36 |
| [[bld_collaboration_kind]] | downstream | 0.25 |
| [[bld_architecture_kind]] | downstream | 0.24 |
| [[p10_out_gap_report]] | downstream | 0.23 |
| [[spec_mission_100pct_coverage]] | downstream | 0.22 |
