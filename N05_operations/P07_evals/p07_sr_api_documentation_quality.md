---
id: p07_sr_api_documentation_quality
kind: scoring_rubric
pillar: P07
nucleus: N05
title: Scoring Rubric - API Documentation Quality
version: 1.0
quality: null
tags: [api, documentation, quality-gate, developer-experience]
related:
  - p11_qg_scoring-rubric
  - p07_sr_engineering_quality
  - bld_knowledge_card_scoring_rubric
  - p06_qg_api_reference
  - p07_sr_creation_evaluation
  - bld_memory_scoring_rubric
  - p03_ins_scoring_rubric_builder
  - p07_eval_dataset
  - p01_qg_changelog
  - p10_lr_api_reference_builder
---

## Overview

This rubric evaluates the quality of API documentation across 5 weighted dimensions. A score of 8.0 or above indicates production-ready documentation suitable for public or internal consumption.

## Dimensions and Weights

| Dimension | Weight | Purpose |
|-----------|--------|---------|
| **D1: Completeness** | 25% | All endpoints, parameters, responses, and error cases documented |
| **D2: Accuracy** | 25% | Code examples work; types and schemas match implementation |
| **D3: Clarity** | 20% | Jargon-free, progressive disclosure, easy to understand |
| **D4: Structure** | 20% | Consistent format, navigable TOC, search-friendly |
| **D5: Maintenance** | 10% | Versioned, changelog linked, deprecation warnings |

## Dimension Anchors

### D1: Completeness (0-10, weight 25%)

| Score | Criteria | Evidence |
|-------|----------|----------|
| 2 | **Minimal** | <50% of endpoints documented; missing param descriptions |
| 5 | **Adequate** | 80% of endpoints covered; request/response examples; missing edge cases |
| 8 | **Complete** | All endpoints documented; all params, responses, error codes; edge cases covered |
| 10 | **Comprehensive** | Complete + rate limits, webhooks, async patterns documented |

### D2: Accuracy (0-10, weight 25%)

| Score | Criteria | Evidence |
|-------|----------|----------|
| 2 | **Low** | Examples don't compile; type mismatches; outdated field names |
| 5 | **Partial** | Examples mostly work; 1-2 type inconsistencies; some outdated refs |
| 8 | **Accurate** | Examples tested and working; types match schema; <1% inconsistencies |
| 10 | **Verified** | Examples auto-tested (CI); schema generated from code; 0 inconsistencies |

### D3: Clarity (0-10, weight 20%)

| Score | Criteria | Evidence |
|-------|----------|----------|
| 2 | **Jargon-heavy** | Unexplained acronyms; assumes deep domain knowledge; confusing explanations |
| 5 | **Adequate** | Mostly clear; some jargon unexplained; progressive disclosure incomplete |
| 8 | **Clear** | Jargon explained on first use; beginner-friendly; good examples |
| 10 | **Excellent** | Clear explanations; mental models for complex concepts; teaching examples |

### D4: Structure (0-10, weight 20%)

| Score | Criteria | Evidence |
|-------|----------|----------|
| 2 | **Disorganized** | No TOC; inconsistent formatting; hard to navigate |
| 5 | **Organized** | TOC present; mostly consistent format; searchable |
| 8 | **Well-Structured** | Clear navigation; consistent formatting; good search indexing |
| 10 | **Excellent** | Interactive docs (Swagger/OpenAPI); versioned branches; full-text search |

### D5: Maintenance (0-10, weight 10%)

| Score | Criteria | Evidence |
|-------|----------|----------|
| 2 | **Unmaintained** | No version info; no changelog; unclear what's deprecated |
| 5 | **Basic** | Versioned; changelog exists; some deprecation warnings |
| 8 | **Maintained** | Versioned with CI checks; changelog automated; deprecation dates clear |
| 10 | **Exemplary** | Version sync enforced; changelog auto-generated; deprecation policy published |

## Scoring Formula

```
Overall Score = (D1 * 0.25) + (D2 * 0.25) + (D3 * 0.20) + (D4 * 0.20) + (D5 * 0.10)
```

**Example:** D1=8, D2=7, D3=8, D4=9, D5=8
```
Score = (8 * 0.25) + (7 * 0.25) + (8 * 0.20) + (9 * 0.20) + (8 * 0.10)
      = 2.0 + 1.75 + 1.6 + 1.8 + 0.8
      = 7.95
```

## Pass/Fail Thresholds (HARD)

| Score | Status | Action | FAIL trigger |
|-------|--------|--------|--------------|
| 8.0+ | PASS | Approve for publication | D2 (Accuracy) < 7 forces REJECT regardless of total |
| 7.0-7.9 | MARGINAL | Review + one revision cycle (max 48h) | revision SLA missed -> auto-FAIL |
| <7.0 | FAIL | Substantial rework required; see per-dimension feedback | block publication; queue for /evolve |

## Hard Override (Gating Wrath)

D2 (Accuracy) < 7 forces REJECT regardless of weighted total. Rationale: documentation that misleads readers (broken examples, wrong types) is worse than no documentation at all.

## Anti-Sycophancy

Author MUST NOT be the reviewer. If author == reviewer (git blame match), gate FAILS automatically. When score >= 9.0 from a single reviewer: REQUIRE F7c COUNCIL with N=2 additional reviewers; block merge if `divergence_score > 0.5`. Stripe-level scores (>= 8.5) MUST be cross-validated against working code examples auto-tested in CI.

## Example: Stripe API Docs

**D1 (Completeness): 9** — All endpoints documented with examples; comprehensive error codes
**D2 (Accuracy): 9** — Examples auto-tested; types match schema
**D3 (Clarity): 8** — Clear explanations; some complex concepts could be clearer
**D4 (Structure): 10** — Excellent navigation; full-text search; Swagger UI
**D5 (Maintenance): 8** — Versioned; changelog linked; deprecation policy clear

**Overall: (9×0.25) + (9×0.25) + (8×0.20) + (10×0.20) + (8×0.10) = 8.85** ✓ PASS


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_scoring-rubric]] | downstream | 0.20 |
| [[p07_sr_engineering_quality]] | sibling | 0.19 |
| [[bld_knowledge_card_scoring_rubric]] | upstream | 0.19 |
| [[p06_qg_api_reference]] | downstream | 0.19 |
| [[p07_sr_creation_evaluation]] | sibling | 0.18 |
| [[bld_memory_scoring_rubric]] | downstream | 0.17 |
| [[p03_ins_scoring_rubric_builder]] | upstream | 0.17 |
| [[p07_eval_dataset]] | related | 0.17 |
| [[p01_qg_changelog]] | downstream | 0.16 |
| [[p10_lr_api_reference_builder]] | downstream | 0.16 |
