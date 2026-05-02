---
id: p07_sr_code_quality
kind: scoring_rubric
8f: F7_govern
pillar: P07
nucleus: N05
title: Code Quality Scoring Rubric
version: 1.1.0
created: 2026-04-07
updated: 2026-05-02
author: n05_operations
quality: null
tags: [scoring, code-review, quality-gate, n05, gating-wrath]
tldr: "Evaluates code across 5 dimensions with measurable evidence. PASS >= 8.0; ANY 0-2 score in any dimension = REJECT regardless of weighted total."
related:
  - p07_gt_stripe_pipeline
  - p11_qg_compliance_checklist
  - p11_qg_tdd_compliance
  - p11_qg_reasoning_trace
  - p01_fse_meta_builder_recipe
  - p07_rt_8f_govern
  - p01_kc_tdd_as_llm_skill
  - p01_kc_code_review
  - p01_kc_iterative_refinement_skill
  - p02_agent_test_ops
---

## Overview

Evaluates code across correctness (30%), maintainability (25%), security (15%), performance (20%), and test coverage (10%). All dimension anchors are EVIDENCE-BACKED (not subjective adjectives).

## Dimensions (with measurable evidence)

| Dimension | Weight | 9-10 evidence | 7-8 evidence | 5-6 evidence | 3-4 evidence | 0-2 evidence |
|-----------|--------|---------------|--------------|--------------|--------------|--------------|
| Correctness | 30% | 100% tests pass; 0 known bugs in scope | 100% tests pass; <= 2 minor open issues | 95-99% tests pass; 3-5 minor issues | < 95% tests pass; major issue | tests fail; functional regression |
| Maintainability | 25% | Cyclomatic complexity < 10/fn; doc on every public API | CC < 15; doc on >= 80% public API | CC < 20; doc on >= 50% public API | CC >= 20; doc on < 50% | CC > 30; no docs; unreadable |
| Security | 15% | 0 CVE (pip audit); 0 hardcoded secrets; SAST clean | 1 low CVE; 0 hardcoded secrets | 1 medium CVE OR pattern smell | 1 high CVE OR exploitable pattern | critical CVE OR confirmed exploit |
| Performance | 20% | Meets SLO p95 with 50% margin | Meets SLO p95 | At SLO; no margin | < 25% over SLO | > 25% over SLO; cascading slow |
| Test Coverage | 10% | >= 90% line + branch | >= 80% line | >= 70% line | >= 50% line | < 50% line |

## Hard Override (Gating Wrath)

ANY dimension scoring 0-2 forces REJECT regardless of weighted total. Rationale: a single critical failure (broken tests, exploitable vuln, unreadable code) cannot be averaged away.

## Gate (HARD)

| Result | Threshold | Action |
|--------|-----------|--------|
| PASS | score >= 8.0 AND no dim < 5 | Merge to main |
| CONDITIONAL | 7.0-7.9 AND no dim < 5 | One revision cycle (max 24h); re-score |
| FAIL | < 7.0 OR any dim < 5 | Substantial rework; re-submit only after addressing per-dim feedback |

## Anti-Sycophancy

Reviewer MUST NOT be the code author. If author == reviewer detected (git blame match), gate FAILS automatically. When score >= 9.0 from a single reviewer: REQUIRE F7c COUNCIL with N=2 additional reviewers; block merge if `divergence_score > 0.5`.


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p07_gt_stripe_pipeline]] | related | 0.20 |
| [[p11_qg_compliance_checklist]] | downstream | 0.20 |
| [[p11_qg_tdd_compliance]] | downstream | 0.19 |
| [[p11_qg_reasoning_trace]] | downstream | 0.19 |
| [[p01_fse_meta_builder_recipe]] | upstream | 0.19 |
| [[p07_rt_8f_govern]] | related | 0.19 |
| [[p01_kc_tdd_as_llm_skill]] | upstream | 0.19 |
| [[p01_kc_code_review]] | upstream | 0.18 |
| [[p01_kc_iterative_refinement_skill]] | upstream | 0.18 |
| [[p02_agent_test_ops]] | upstream | 0.18 |
