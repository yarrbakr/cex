---
id: p06_schema_source_quality
kind: schema
8f: F1_constrain
pillar: P06
nucleus: n01
title: "Source Quality Contract (Authority + Freshness + Bias + IC Mapping)"
version: 2.0.0
created: 2026-03-31
updated: 2026-05-02
author: n01_intelligence
domain: research-intelligence
quality: null
tags: [schema, n01, source, quality, scoring, citation, ic-grading]
tldr: "Source quality card: authority (1-5), freshness scoring with stale-flag, bias assessment (low/med/high), accessibility, plus IC A1-F6 mapping for internal governance. Computed reliability formula and 5 worked examples."
keywords: [authority, freshness_score, bias, reliability formula, source quality card, ic standard, stale flag, weighting]
density_score: 0.94
related:
  - p10_out_source_dossier
  - kno_citation_n01
  - bias_audit_n01
  - kc_research_bias_taxonomy
  - p04_tool_search_config
  - citation_format_contract
  - p11_qg_intelligence
---

# Source Quality Contract

## Source Quality Card

| Field | Type | Description |
|-------|------|-------------|
| url | string | Full URL |
| title | string | Page/document title |
| type | enum: web\|academic\|industry\|government\|social\|internal | Source type |
| authority | int 1-5 | 1=blog, 2=news, 3=industry report, 4=academic, 5=primary/government |
| freshness | date | Publication or last update date |
| bias | enum: low\|medium\|high | Potential bias assessment |
| accessibility | enum: free\|paywall\|registration | Access level |
| accessed_at | date | When we read it |
| reliability | float 0-1 | Computed: (authority/5 × 0.4) + (freshness_score × 0.3) + (bias_inv × 0.3) |

## Freshness Scoring
| Age | Score |
|-----|-------|
| <30 days | 1.0 |
| 30-90 days | 0.8 |
| 90-180 days | 0.5 |
| 180-365 days | 0.3 |
| >1 year | 0.1 ⚠️ |

## Implementation Guidelines

| When to Use | When NOT to Use | Anti-patterns |
|-------------|-----------------|---------------|
| Research briefs | Internal memos | Scoring opinion as fact |
| Competitive analysis | Quick status updates | Ignoring publication date |
| Market reports | Brainstorm sessions | Missing bias assessment |
| Citation validation | Creative writing | Over-weighting blog posts |

**Workflow**: Score during research → filter <0.4 reliability → flag bias conflicts → archive with metadata

## Reliability Formula (canonical)

```
reliability = (authority/5 * 0.4) + (freshness_score * 0.3) + (bias_inv * 0.3)
where bias_inv = 1.0 if low, 0.5 if medium, 0.1 if high
```

Threshold for inclusion in N01 deliverables: reliability >= 0.40 (filter applied at search_strategy step).

## IC Standard Mapping (for governance)

| Authority + Bias | IC Letter | Output reliability | Use |
|-----------------|-----------|---------------------|-----|
| 5 + low | A | 0.86-1.00 | Cite freely |
| 4 + low | B | 0.70-0.85 | Cite, note source |
| 3 + low/med | C | 0.50-0.69 | Use as supporting; not primary |
| 2 + medium | D | 0.30-0.49 | Use only with corroboration |
| 1 + high | E | 0.10-0.29 | Discard or flag for context only |
| Cannot judge | F | n/a | Reject |

## Usage Examples (worked)

| Source | Authority | Freshness | Bias | Reliability | IC | Notes |
|--------|-----------|-----------|------|-------------|----|----|
| Federal Reserve research paper | 5 | 0.8 (60 days) | low | 0.86 | A | Primary government, gold standard |
| Anthropic MCP launch blog post | 4 | 1.0 (15 days) | medium (vendor) | 0.65 | B | Authoritative for fact, biased for framing |
| TechCrunch article | 2 | 1.0 (15 days) | medium | 0.50 | C | News with commercial bias |
| MIT research paper | 4 | 0.5 (120 days) | low | 0.74 | B | Academic authority, slightly stale |
| Company press release (LangChain Series B) | 3 | 1.0 (5 days) | high | 0.42 | D | Fresh but high bias; corroborate before citing |
| Personal blog (anonymous) | 1 | 0.3 (200 days) | high | 0.22 | E | Low authority + stale + high bias |
| Twitter post by named CEO | 2 | 1.0 (1 day) | high | 0.43 | D | Self-disclosure useful but interest-aligned |
| GitHub README of OSS project | 4 | 1.0 (active) | low | 0.82 | B | Self-documented but verifiable in code |

## Workflow

```
1. Search returns N candidate sources
2. Score each on authority + freshness + bias -> reliability
3. Filter: keep reliability >= 0.40 (configurable per task)
4. Tag each with IC grade (A-F)
5. Pass to F4 REASON; flag bias conflicts
6. Archive all sources (kept + discarded) with metadata
```

## Anti-Patterns

| Anti-Pattern | Why It Fails | Correction |
|-------------|--------------|------------|
| Scoring opinion-pieces as authority 4-5 | Inflates reliability of speculation | Reserve 4-5 for primary or peer-reviewed |
| Ignoring publication date | Stale data presented as current | freshness_score MUST be calculated |
| Single-bias-tag for multi-bias source | Loses nuance | Use multi-tag (e.g., bias=high; bias_type=commercial) |
| Over-weighting blog posts | Adds noise to corpus | reliability >= 0.40 floor |
| Auto-trusting recent dates | Recency != accuracy | Combine freshness with authority |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p10_out_source_dossier]] | downstream | 0.35 |
| [[kno_citation_n01]] | upstream | 0.31 |
| [[bias_audit_n01]] | downstream | 0.30 |
| [[kc_research_bias_taxonomy]] | upstream | 0.26 |
| [[p04_tool_search_config]] | upstream | 0.24 |
