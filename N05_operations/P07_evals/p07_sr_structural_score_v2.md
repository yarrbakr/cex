---
id: p07_sr_structural_score_v2
kind: scoring_rubric
pillar: P07
title: "Rubric: Structural Score v2"
version: "1.0.0"
created: "2026-04-28"
updated: "2026-04-28"
author: scoring-rubric-builder
framework: "structural_score_v2"
target_kinds:
  - knowledge_card
  - scoring_rubric
  - pipeline_template
  - agent
  - quality_gate
  - workflow
  - prompt_template
  - decision_record
  - interface
dimensions_count: 4
total_weight: 100
threshold_golden: 9.5
threshold_publish: 8.0
threshold_review: 6.0
automation_status: "automated"
domain: "structural-health"
quality: null
tags: [scoring-rubric, structural, deterministic, tool-based, n05, zero-llm-cost]
tldr: "10-check deterministic rubric, 1pt each. cex_doctor+cex_score+cex_compile. Zero API cost. >= 8/10 = production-ready."
density_score: 0.91
calibration_set: [p07_e2e_n05, p07_efw_n05_operations]
inter_rater_agreement: 1.0
appeals_process: "Re-run cex_doctor.py + cex_score.py; provide full output. N05 arbitrates. No subjectivity -- all checks are binary."
linked_artifacts:
  primary: "_tools/cex_score.py"
  related:
    - "_tools/cex_doctor.py"
    - "_tools/cex_compile.py"
    - "_docs/specs/spec_8f_decompose.md"
related:
  - n00_scoring_rubric_manifest
  - p11_fb_llm_judge
  - p07_sr_ops_3layer
  - p11_fb_judge_config
  - p01_kc_quality_gates
  - p11_fb_scoring_rubric
  - p08_ac_verification
  - p11_qg_kind_builder
  - p05_output_validator
  - p01_faq_cex_common_questions
---

## Framework Overview

Structural Score v2 replaces LLM self-judgment with deterministic tool-based verification.
Ten binary checks, one point each. Same artifact always scores the same regardless of model,
session, or runtime. Zero API cost. Runs under 2 seconds. Derived from STRESS_TEST
2026-04-28 (6 runtimes, 36 tasks): Haiku/Sonnet emitted signals without deliverables.
Checks 9 and 10 close that gap at the toolchain level.

Does NOT replace `quality: null` peer-review. Structural_score and quality are orthogonal.

## Checks (10 points total)

| # | Check | Tool | Pass Condition |
|---|-------|------|----------------|
| 1 | frontmatter_valid | cex_doctor.py | YAML parses; id, kind, pillar, quality present |
| 2 | density_above_085 | cex_doctor.py | content/total byte ratio >= 0.75 floor |
| 3 | wikilinks_resolve | cex_doctor.py | All [[target]] found in cex_index |
| 4 | compile_clean | cex_compile.py | .md -> .yaml exit 0; no schema violation |
| 5 | ascii_clean | cex_sanitize.py | 0 non-ASCII bytes in .py/.sh/.ps1/.cmd |
| 6 | size_under_cap | cex_doctor.py | < 8 KiB regular; < 10 KiB bld_prompt ISOs |
| 7 | has_related | cex_score.py L1 | Related Artifacts section with >= 1 wikilink row |
| 8 | has_tags | cex_score.py L1 | tags: field present with >= 1 entry |
| 9 | artifact_on_disk | path check (NEW) | File exists at path declared in signal |
| 10 | git_committed | git show (NEW) | `git show HEAD:{path}` exits 0 |

**10 checks x 1.0 = 10.0 total.**

## Dimensions

| Dimension | Checks | Weight | Score=10 | Score=5 |
|-----------|--------|--------|----------|---------|
| Parse Integrity | 1, 4 | 20% | YAML clean; .yaml produced with no errors | YAML parses but compile fails schema check |
| Content Health | 2, 3, 7, 8 | 40% | All four green; density >= 0.87; 3+ related rows | Two checks pass; density at floor; 1 related row |
| File Hygiene | 5, 6 | 20% | 0 non-ASCII; file at 60% of cap | Non-ASCII in comment only; size at 95% cap |
| Delivery | 9, 10 | 20% | On disk at declared path and committed | On disk but not yet committed |

**Weight verification:** 20 + 40 + 20 + 20 = 100%.

## Thresholds

| Tier | Score | Range | Action |
|------|-------|-------|--------|
| GOLDEN | >= 9.5 | 9.5-10.0 | All 10 pass; promote as calibration reference |
| PUBLISH | >= 8.0 | 8.0-9.4 | Production-ready; merge to nucleus pool |
| REVIEW | >= 6.0 | 6.0-7.9 | Targeted fix; re-run failing checks |
| REJECT | < 6.0 | 0-5.9 | Return to F6; rebuild from builder ISOs |

**Hard override:** check 9 (artifact_on_disk) FAIL forces REJECT regardless of total score.

## Frontmatter Integration

Fields written by toolchain (not self-reported):

```yaml
quality: null                  # stays null until peer review
structural_score: 8            # integer 0-10
structural_details:
  frontmatter_valid: true
  density_above_085: true
  wikilinks_resolve: false
  compile_clean: true
  ascii_clean: true
  size_under_cap: true
  has_related: true
  has_tags: true
  artifact_on_disk: true
  git_committed: false
```

## Tool-Based COUNCIL (F7c)

| Judge | Tool | Scope |
|-------|------|-------|
| Judge 1 | cex_doctor.py | Frontmatter, density, wikilinks, size |
| Judge 2 | cex_score.py L1 | has_related, has_tags |
| Judge 3 | cex_compile.py | YAML parse, schema, roundtrip |

Rules: all 3 PASS -> accepted. Any FAIL + others PASS -> divergence flag to N07.
All FAIL -> return to F6 (max 2 retries).

```bash
python _tools/cex_doctor.py --scope {path}
python _tools/cex_score.py --apply {path} --layer structural
python _tools/cex_compile.py {path}
```

## Cross-Nucleus Review

Grid dispatch: N05 validates all other nuclei; producing nucleus does not self-validate.
Solo dispatch: structural_score written now; semantic scoring deferred to next /evolve sweep.

Signal-without-deliverable gate (check 9, BLOCKING):
```
IF signal.status == "complete" AND artifact_on_disk == false:
  VERDICT: FAIL (BLOCKING) -- structural_score = 0; tier = REJECT
```

## Calibration

| Tier | Score | Reference | Rationale |
|------|-------|-----------|-----------|
| GOLDEN | 10/10 | p07_efw_n05_operations.md | All 10 pass; on disk, committed, 0 broken wikilinks |
| PUBLISH | 8/10 | Typical nucleus output | git_committed + 1 wikilink fail; format checks pass |
| REVIEW | 6/10 | Signal-before-commit | artifact_on_disk PASS; git_committed FAIL; 2 wikilinks bad |
| REJECT | 4/10 | Signal-without-deliverable | artifact_on_disk FAIL; frontmatter missing |

## Automation

All 10 checks automated. No human judgment for structural_score assignment.

| Dimension | Tool | Command |
|-----------|------|---------|
| Parse Integrity | cex_doctor + cex_compile | `python _tools/cex_doctor.py` + `python _tools/cex_compile.py {path}` |
| Content Health | cex_doctor + cex_score | `python _tools/cex_score.py --apply {path} --layer structural` |
| File Hygiene | cex_sanitize + cex_doctor | `python _tools/cex_sanitize.py --check --scope {path}` |
| Delivery | path + git | `test -f {path} && git show HEAD:{path} > /dev/null 2>&1` |

## References

- `_docs/specs/spec_8f_decompose.md` Section 5 (formula and checks table)
- `_tools/cex_score.py` Layer 1 (checks 7-8)
- `_tools/cex_doctor.py` v3.0 (checks 1, 2, 3, 6)
- `_tools/cex_compile.py` (check 4)
- `_tools/cex_sanitize.py` (check 5)

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[n00_scoring_rubric_manifest]] | related | 0.28 |
| [[p11_fb_llm_judge]] | related | 0.28 |
| [[p07_sr_ops_3layer]] | sibling | 0.27 |
| [[p11_fb_judge_config]] | related | 0.27 |
| [[p01_kc_quality_gates]] | upstream | 0.26 |
| [[p11_fb_scoring_rubric]] | related | 0.26 |
| [[p08_ac_verification]] | related | 0.26 |
| [[p11_qg_kind_builder]] | downstream | 0.26 |
| [[p05_output_validator]] | related | 0.25 |
| [[p01_faq_cex_common_questions]] | related | 0.25 |
