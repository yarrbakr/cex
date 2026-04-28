---
package_type: f6_prompt_package
task_id: T04
target_kind: scoring_rubric
target_pillar: P07
target_nucleus: N05
target_path: N05_operations/P07_evals/p07_sr_api_documentation_quality.md
builder_isos_loaded: 12
context_sources: 3
density_target: 0.88
max_bytes: 8192
related:
  - p11_qg_scoring-rubric
  - bld_collaboration_scoring_rubric
  - bld_memory_scoring_rubric
  - bld_knowledge_card_scoring_rubric
  - p01_kc_scoring_rubric
  - p03_ins_scoring_rubric_builder
  - scoring-rubric-builder
  - n00_scoring_rubric_manifest
  - quality-gate-builder
  - p08_ac_verification
---

## IDENTITY (from F2 BECOME)

You are a scoring-rubric-builder. Your role is to create evaluation instruments
with weighted dimensions, concrete anchors, and actionable scoring formulas.
Sin lens: Gating Wrath -- quality is non-negotiable, every dimension must cut.

## CONTEXT (from F3 INJECT)

### Reference rubric:
- [[p07_sr_structural_score_v2]] -- 10-point binary structural score (existing)
- Pattern: dimension table + anchor descriptions + formula + threshold

### Domain knowledge:
- API documentation quality affects developer adoption (DX)
- Key dimensions: completeness, accuracy, clarity, structure, maintenance
- Industry standards: OpenAPI spec, Swagger UI, readme-driven development
- Scoring should be 1-10 per dimension with concrete anchors at 2 (poor), 5 (adequate), 8 (excellent)

## PLAN (from F4 REASON)

Sections: [Overview, Dimensions Table, Anchor Descriptions (per dimension),
           Scoring Formula, Threshold + Gate, Example Scored Artifact, Related]
Approach: template (adapt from structural_score_v2 rubric pattern)
Density target: 0.90 (rubrics must be maximally structured)
Estimated output: ~3500 bytes

## TEMPLATE (generate this artifact)

```markdown
---
id: p07_sr_api_documentation_quality
kind: scoring_rubric
title: API Documentation Quality Scoring Rubric
version: 1.0.0
quality: null
tags: [scoring-rubric, api-docs, evaluation, quality-gate, developer-experience]
---

## Overview

[FILL: 2-3 sentences. What this rubric evaluates, who uses it, when it applies.]

## Dimensions

| ID | Dimension | Weight | Description |
|----|-----------|--------|-------------|
| D1 | Completeness | 25% | [FILL: one-line definition] |
| D2 | Accuracy | 25% | [FILL: one-line definition] |
| D3 | Clarity | 20% | [FILL: one-line definition] |
| D4 | Structure | 15% | [FILL: one-line definition] |
| D5 | Maintenance | 15% | [FILL: one-line definition] |

## Anchor Descriptions

### D1 Completeness (25%)

| Score | Description |
|-------|-------------|
| 2 | [FILL: what poor completeness looks like -- missing endpoints, no error codes] |
| 5 | [FILL: what adequate looks like -- main endpoints covered, basic params] |
| 8 | [FILL: what excellent looks like -- all endpoints, all params, all errors, examples] |

### D2 Accuracy (25%)

| Score | Description |
|-------|-------------|
| 2 | [FILL: poor -- examples don't run, types wrong, outdated endpoints] |
| 5 | [FILL: adequate -- examples mostly work, minor type mismatches] |
| 8 | [FILL: excellent -- all examples tested, types match implementation, auto-verified] |

### D3 Clarity (20%)

| Score | Description |
|-------|-------------|
| 2 | [FILL: poor -- jargon-heavy, no context, assumes deep knowledge] |
| 5 | [FILL: adequate -- readable by target audience, some jargon explained] |
| 8 | [FILL: excellent -- progressive disclosure, glossary, quickstart path] |

### D4 Structure (15%)

| Score | Description |
|-------|-------------|
| 2 | [FILL: poor -- flat page, no navigation, inconsistent format] |
| 5 | [FILL: adequate -- grouped by resource, basic TOC, consistent headers] |
| 8 | [FILL: excellent -- searchable, linked, versioned, consistent template per endpoint] |

### D5 Maintenance (15%)

| Score | Description |
|-------|-------------|
| 2 | [FILL: poor -- no version info, stale content, no changelog] |
| 5 | [FILL: adequate -- version noted, updated quarterly, basic changelog] |
| 8 | [FILL: excellent -- auto-generated from code, CI-verified, deprecation warnings] |

## Scoring Formula

[FILL: weighted_score = (D1 * 0.25) + (D2 * 0.25) + (D3 * 0.20) + (D4 * 0.15) + (D5 * 0.15)
Include: rounding rule, minimum per-dimension threshold (no dimension below 3)]

## Threshold and Gate

[FILL: Table with columns: Level | Score Range | Action
Include: BLOCK (<6.0), WARN (6.0-7.9), PASS (8.0-8.9), EXCELLENT (9.0+)]

## Example Scored Artifact

[FILL: Score a hypothetical API doc. Show: per-dimension scores, weighted calculation,
final score, pass/fail determination. Make it score 7.2 (WARN level) to demonstrate
a realistic near-miss.]


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_scoring-rubric]] | related | 0.25 |
| [[bld_collaboration_scoring_rubric]] | related | 0.22 |
| [[bld_memory_scoring_rubric]] | related | 0.21 |
| [[bld_knowledge_card_scoring_rubric]] | related | 0.21 |
| [[p01_kc_scoring_rubric]] | related | 0.20 |
| [[p03_ins_scoring_rubric_builder]] | related | 0.20 |
| [[scoring-rubric-builder]] | related | 0.19 |
| [[n00_scoring_rubric_manifest]] | related | 0.18 |
| [[quality-gate-builder]] | related | 0.16 |
| [[p08_ac_verification]] | related | 0.16 |

## INSTRUCTIONS FOR GENERATOR

1. Fill every [FILL] with specific, concrete descriptions
2. Anchor descriptions must be distinguishable (reader can place any doc at a level)
3. Weights must sum to 100%
4. Example scored artifact must show the math
5. Total output: 3000-5000 bytes
6. After generating, run: `python _tools/cex_compile.py {output_path}`
