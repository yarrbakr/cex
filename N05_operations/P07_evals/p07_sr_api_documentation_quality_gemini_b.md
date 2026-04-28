---
id: p07_sr_api_documentation_quality
kind: scoring_rubric
title: API Documentation Quality Scoring Rubric
version: 1.0.0
quality: null
tags: [scoring-rubric, api-docs, evaluation, quality-gate, developer-experience]
---

## Overview

This rubric evaluates the quality of API documentation, serving as a critical tool for developers, QA engineers, and technical writers. It is applied during development cycles and as part of quality gates to ensure documentation meets high standards for developer adoption and clarity.

## Dimensions

| ID | Dimension | Weight | Description |
|----|-----------|--------|-------------|
| D1 | Completeness | 25% | All necessary information (endpoints, parameters, types, errors, examples) is present. |
| D2 | Accuracy | 25% | Information presented in the documentation precisely reflects the actual API behavior. |
| D3 | Clarity | 20% | Documentation is easy to understand, well-written, and accessible to the target audience. |
| D4 | Structure | 15% | Documentation is organized logically with clear navigation and consistent formatting. |
| D5 | Maintenance | 15% | Documentation is kept up-to-date with the API's evolution and includes versioning information. |

## Anchor Descriptions

### D1 Completeness (25%)

| Score | Description |
|-------|-------------|
| 2 | Essential endpoints are missing, crucial parameters are omitted, no error codes documented, and examples are absent or non-functional. |
| 5 | Most primary endpoints are covered, key parameters and basic error types are listed, and simple examples are provided for common operations. |
| 8 | All endpoints, request/response fields, detailed error codes and messages, sample requests/responses, and usage examples are thoroughly documented. |

### D2 Accuracy (25%)

| Score | Description |
|-------|-------------|
| 2 | Documentation contains frequent inaccuracies, such as incorrect parameter types, non-working code examples, outdated endpoint descriptions, or misstated response formats. |
| 5 | Most documentation aligns with API behavior, with only minor discrepancies in parameter types, occasional non-critical example errors, or slight outdatedness in less-used features. |
| 8 | All documented information, including types, examples, and behavior descriptions, is precisely verified against the live API and consistently matches implementation. Auto-verification mechanisms are in place. |

### D3 Clarity (20%)

| Score | Description |
|-------|-------------|
| 2 | Documentation is filled with excessive jargon, lacks context, assumes deep prior knowledge of the system, and is difficult to parse for meaning. |
| 5 | Documentation is generally readable, explains common terms, and provides sufficient context for developers familiar with similar APIs, but may contain some ambiguities. |
| 8 | Documentation uses clear, concise language, progressive disclosure, includes a glossary of terms, provides a clear quickstart guide, and is easily understood by new users. |

### D4 Structure (15%)

| Score | Description |
|-------|-------------|
| 2 | Documentation is a flat, unnavigable page with no clear sections, inconsistent formatting, and lacks any form of table of contents or search functionality. |
| 5 | Documentation is organized by resource or feature, includes a basic table of contents, and uses consistent header styles. Navigation is rudimentary. |
| 8 | Documentation is highly searchable, features cross-linking between related sections, adheres to a consistent template for each endpoint, and may include versioning information or an OpenAPI spec visualization. |

### D5 Maintenance (15%)

| Score | Description |
|-------|-------------|
| 2 | No version information is provided, content is clearly stale, and there is no changelog or history of updates available. |
| 5 | Documentation notes its current version or last updated date, is updated at least quarterly, and may have a basic changelog tracking significant modifications. |
| 8 | Documentation is automatically generated or validated against the codebase via CI, clearly indicates version compatibility, includes detailed changelogs, and employs deprecation warnings for outdated features. |

## Scoring Formula

Weighted score calculation: `weighted_score = (D1 * 0.25) + (D2 * 0.25) + (D3 * 0.20) + (D4 * 0.15) + (D5 * 0.15)`. Scores are rounded to one decimal place. If any dimension scores below 3, the total score is capped at 5.9, resulting in a 'BLOCK' action.

## Threshold and Gate

| Level | Score Range | Action |
|-------|-------------|--------|
| BLOCK | &lt;6.0 | BLOCK |
| WARN | 6.0-7.9 | WARN |
| PASS | 8.0-8.9 | PASS |
| EXCELLENT | 9.0+ | EXCELLENT |

## Example Scored Artifact

This example scores a hypothetical API documentation set:
- D1 Completeness: 7
- D2 Accuracy: 7
- D3 Clarity: 8
- D4 Structure: 7
- D5 Maintenance: 7

Calculation:
`weighted_score = (7 * 0.25) + (7 * 0.25) + (8 * 0.20) + (7 * 0.15) + (7 * 0.15)`
`weighted_score = 1.75 + 1.75 + 1.60 + 1.05 + 1.05`
`weighted_score = 7.20`

All dimensions are above the minimum threshold of 3.
Final Score: 7.2. This falls into the 'WARN' level.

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
---
