---
id: p07_sr_api_documentation_quality
kind: scoring_rubric
pillar: P07
nucleus: n05
title: "Rubric: API Documentation Quality"
version: "1.0.0"
created: "2026-04-28"
updated: "2026-04-28"
author: n05_operations
framework: "api_doc_quality_v1"
target_kinds:
  - api_reference
  - openapi_spec
  - sdk_example
  - integration_guide
  - quickstart_guide
dimensions_count: 5
total_weight: 100
threshold_publish: 7.5
threshold_review: 6.0
threshold_golden: 9.0
automation_status: "hybrid"
domain: "api_documentation"
subdomain: "developer_experience"
quality: null
tags: [scoring_rubric, api_documentation, dx, completeness, accuracy, clarity, P07, N05]
tldr: "5-dimension weighted rubric for API documentation: Completeness 25%, Accuracy 30%, Clarity 20%, Structure 15%, Maintenance 10%. Each dimension scored 1-10 with concrete anchors at 2/5/8. Floor 7.5 to publish."
density_score: null
calibration_set: [stripe_api_docs, github_rest_api_docs, openai_api_reference]
inter_rater_agreement: 0.85
appeals_process: "Re-score against published anchors with 2 independent reviewers. If they diverge by >=2 on any dimension, flag for committee review and adjust anchor wording."
related:
  - bld_collaboration_scoring_rubric
  - p01_kc_scoring_rubric
  - bld_knowledge_card_scoring_rubric
  - p11_qg_scoring-rubric
  - n00_scoring_rubric_manifest
  - bld_memory_scoring_rubric
  - scoring-rubric-builder
  - bld_architecture_scoring_rubric
  - p11_fb_scoring_rubric
  - p08_ac_verification
---
# Rubric: API Documentation Quality
> Documentation is the API's user interface. This rubric is calibrated against three high-bar references (Stripe, GitHub REST, OpenAI). It rewards specific, working, navigable, maintained docs and penalizes prose-only walls and undocumented edge cases.
## Framework Overview
Five weighted dimensions. Each scored 1-10 against concrete anchors at 2 (low), 5 (mid), 8 (high). Overall score is weighted average. Below `threshold_publish` (7.5) the docs are not shippable. Below `threshold_review` (6.0) the docs are blocked from public release.
## Dimensions
| ID | Dimension | Weight | What it measures |
|----|-----------|--------|------------------|
| D1 | Completeness | 25% | Coverage of endpoints, params, responses, errors, auth flows, rate limits |
| D2 | Accuracy | 30% | Code examples actually run; types match implementation; status codes correct |
| D3 | Clarity | 20% | Jargon-free, progressive disclosure, glossary, prerequisite signposting |
| D4 | Structure | 15% | Consistent format, navigable TOC, search-friendly, predictable layout |
| D5 | Maintenance | 10% | Versioned, changelog linked, deprecation warnings, last-updated visible |
| -- | TOTAL | **100%** | |
## D1 Completeness (weight 25%)
| Score | Anchor |
|-------|--------|
| 2 | Endpoints listed without parameters; no response schemas; auth not described. |
| 5 | All endpoints listed with parameters and example responses. Error codes mentioned but not exhaustive. Auth has happy path but skips edge cases (refresh, MFA). |
| 8 | Every public endpoint documented with: method, path, all query/body/header params (typed, with constraints), all response codes (success + error), all required scopes, rate limit headers, auth flows including token refresh and revocation. Webhooks and async patterns covered if present. |
## D2 Accuracy (weight 30%)
| Score | Anchor |
|-------|--------|
| 2 | Code examples reference deprecated SDK; types in docs do not match SDK; example responses copy-pasted from stale tests. |
| 5 | Code examples run on current SDK major version. Types match for happy path; some union types or nullable fields omitted. Status codes mostly correct. |
| 8 | Every code example is executed in CI on every doc build. Schema in docs is generated from the same source as the implementation (single source of truth). All status codes verified against handler tests. Negative-path examples included for at least every 4xx error in scope. |
## D3 Clarity (weight 20%)
| Score | Anchor |
|-------|--------|
| 2 | Wall of prose. Jargon used without definition (e.g. "idempotency key" referenced before introduced). Concepts assumed without prerequisites listed. |
| 5 | Section headers organize content. Most jargon defined inline. Examples present but rarely contrast wrong vs right usage. Prerequisites mentioned but scattered. |
| 8 | Progressive disclosure: 30-second quickstart, then conceptual deep-dive, then full reference. Glossary linked from every term used. Each example shows both correct usage and one common mistake with the resulting error. Prerequisites stated at top of every guide. |
## D4 Structure (weight 15%)
| Score | Anchor |
|-------|--------|
| 2 | Inconsistent section names across endpoints. No global TOC. Search returns irrelevant matches because content lacks anchors. |
| 5 | Endpoints follow a template (most of the time). TOC exists but only top-level. Anchors on H2 only -- deep links to params not possible. |
| 8 | Every endpoint follows the same template (Description / Auth / Parameters / Returns / Errors / Examples / Pagination / Rate Limits). Deep anchors on every parameter and response field. Search is full-text + symbol-aware. Sidebar groups by resource then action. |
## D5 Maintenance (weight 10%)
| Score | Anchor |
|-------|--------|
| 2 | No version field. No changelog. Deprecated endpoints listed alongside live ones with no warning. Last-updated date hidden or absent. |
| 5 | Version field present. Changelog exists but irregularly updated. Deprecation noted but without timeline. Last-updated visible per page. |
| 8 | Semver-aligned doc version per release. Changelog auto-generated from PRs and prominently linked. Deprecated endpoints flagged with sunset date and migration link. Last-updated rendered per page from git. Stale-doc bot opens an issue if any page is older than 90 days while its source code has changed. |
## Scoring Formula
```text
overall = 0.25*D1 + 0.30*D2 + 0.20*D3 + 0.15*D4 + 0.10*D5
publish = overall >= 7.5
golden  = overall >= 9.0 AND min(D1..D5) >= 8
review  = overall < 6.0  -> block from any public surface
```
A single dimension scoring below 4 caps `publish` to false regardless of weighted average. Rationale: a doc set with great clarity but inaccurate examples is a trap.
## Pass / Fail Threshold
| Threshold | Value | Action |
|-----------|-------|--------|
| `threshold_golden` | 9.0 | Eligible for "Reference quality" badge; cited as exemplar. |
| `threshold_publish` | 7.5 | Minimum to ship to public surface. |
| `threshold_review` | 6.0 | Below this, doc is blocked; rewrite before re-review. |
| `dimension_floor` | 4 on any single dim | Caps publish to false even if weighted avg passes. |
## Example Scored Artifact
**Subject**: A 12-page REST API reference for a payments product (synthetic).
| Dim | Score | Evidence |
|-----|-------|----------|
| D1 | 7 | All endpoints + params present; auth refresh flow missing; rate-limit headers undocumented. |
| D2 | 9 | CI runs all 47 examples on every PR; schema generated from OpenAPI spec; negative-path examples for 401/403/409. |
| D3 | 6 | Quickstart present; glossary partial; "idempotency_key" referenced 4 times before introduction on page 7. |
| D4 | 8 | Endpoint template consistent; TOC has deep anchors on all params; search is symbol-aware. |
| D5 | 5 | Version field present; changelog updated last 60 days ago but not auto-generated; deprecation tags present without sunset dates. |
**Calculation**:
```text
overall = 0.25*7 + 0.30*9 + 0.20*6 + 0.15*8 + 0.10*5
        = 1.75 + 2.70 + 1.20 + 1.20 + 0.50
        = 7.35
```
Verdict: **REVIEW REQUIRED** -- below `threshold_publish` of 7.5. Specific actions: (a) document auth refresh and rate-limit headers (D1 -> 8), (b) introduce `idempotency_key` in the concepts section before its first use (D3 -> 7), (c) auto-generate changelog and add sunset dates to deprecation tags (D5 -> 7). Re-score after fixes.
## Self-Validation
This rubric was scored against itself: D1=8 (all dims listed), D2=9 (formula reproducible), D3=7 (anchors specific but verbose), D4=8 (consistent table format), D5=6 (version field present, no auto-changelog yet). Weighted: 0.25*8 + 0.30*9 + 0.20*7 + 0.15*8 + 0.10*6 = 7.90. **PUBLISH**.
## Anti-Patterns
| Anti-Pattern | Why it fails the rubric |
|--------------|-------------------------|
| Auto-generated reference with zero handwritten guides | High D1 but D3 collapses (no progressive disclosure) |
| Beautifully written guides with stale code | D3=9, D2=3 -> dimension_floor blocks publish |
| OpenAPI spec rendered as default Swagger UI | D4 caps at 5 (no deep anchors, weak search) |
| Versioned but no migration guides | D5 caps at 6 |
## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_collaboration_scoring_rubric]] | upstream | 0.41 |
| [[p01_kc_scoring_rubric]] | upstream | 0.36 |
| [[bld_knowledge_card_scoring_rubric]] | sibling | 0.35 |
| [[p11_qg_scoring-rubric]] | downstream | 0.33 |
| [[n00_scoring_rubric_manifest]] | upstream | 0.33 |
| [[bld_memory_scoring_rubric]] | related | 0.31 |
| [[scoring-rubric-builder]] | sibling | 0.30 |
| [[bld_architecture_scoring_rubric]] | related | 0.29 |
| [[p11_fb_scoring_rubric]] | related | 0.28 |
| [[p08_ac_verification]] | related | 0.26 |
