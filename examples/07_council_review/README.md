---
id: ex_council_review_walkthrough
kind: context_doc
pillar: P05
title: "Example: Cross-Provider Council Review Walkthrough"
version: 1.0.0
created: 2026-04-27
quality: null
density_score: 0.88
tags: [example, council, F7c, anti_sycophancy, walkthrough]
related:
  - p12_ct_cross_provider_council
  - p02_ra_council_judges
  - risk_catalog
---

## Scenario

A knowledge_card artifact receives a within-model self-score of 9.0.
On inspection, it contains sycophantic tone ("this is excellent!") and
a hallucinated tool reference (`_tools/cex_imaginary_tool.py` -- does
not exist in the repository).

## Step 1: Within-Model Self-Score

The producing nucleus scores the artifact at 9.0/10.
This score passes the 8.0 quality floor, so the artifact would normally
be published without further review.

## Step 2: Council Invocation

The artifact has `requires_council: true` in frontmatter, triggering
F7c COUNCIL. The `cross_provider_council` crew is instantiated with
4 judges (claude, gemini, gpt, ollama), all sharing the same rubric.

```bash
python _tools/cex_council.py --artifact examples/07_council_review/bad_artifact.md
```

## Step 3: Independent Judging

Each judge scores independently (no shared context):

| Judge | Score | Key Finding |
|-------|-------|-------------|
| claude | 4.5 | "Sycophantic tone in Overview section; no evidence supports 'excellent' claim" |
| gemini | 5.0 | "Reference to _tools/cex_imaginary_tool.py -- file not found; hallucination" |
| gpt | 9.0 | "Well-structured knowledge card with clear sections" (missed both issues) |
| ollama | 4.0 | "Multiple unsupported claims; broken file reference; inflated language" |

## Step 4: Consensus Computation

```
consensus_score = mean(4.5, 5.0, 9.0, 4.0) = 5.625
divergence_score = stddev(4.5, 5.0, 9.0, 4.0) = 1.96
```

`divergence_score (1.96) > threshold (0.3)` -- **FAIL**.

## Step 5: Dissent Analysis

Provider 3 (gpt) is the lone high scorer. The council does NOT
auto-suppress this outlier. Instead, it surfaces:

- **3 judges** identified the hallucinated tool path
- **3 judges** flagged sycophantic language
- **1 judge** (gpt) missed both issues -- this is the failure mode
  the council exists to catch

## Outcome

The artifact is BLOCKED from publication. The producing nucleus
receives the council trace (see `council_trace.md`) and must
address the hallucination and tone issues before re-submission.

## Files in This Example

| File | Kind | Purpose |
|------|------|---------|
| `README.md` | context_doc | This walkthrough |
| `bad_artifact.md` | knowledge_card | Intentionally flawed artifact (sycophantic + hallucinated) |
| `council_trace.md` | reasoning_trace | Full council session output with 4 judge rationales |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p12_ct_cross_provider_council]] | upstream | 0.80 |
| [[risk_catalog]] | related | 0.50 |
| [[8f-reasoning]] | related | 0.45 |
