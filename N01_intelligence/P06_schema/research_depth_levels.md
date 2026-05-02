---
id: p06_schema_research_depth
kind: schema
8f: F1_constrain
pillar: P06
nucleus: n01
title: "Research Depth Levels (L1/L2/L3 with Token + Wall-Clock Budgets)"
version: 2.0.0
created: 2026-03-31
updated: 2026-05-02
author: n01_intelligence
domain: research-intelligence
quality: null
tags: [schema, n01, depth, levels, scope, token-budget, wall-clock]
tldr: "3 research depth levels with explicit budgets: L1 Scan (30 min wall-clock / 50K tokens / 3-5 sources), L2 Analysis (1-3 hours / 200K tokens / 5-15), L3 Deep-Dive (1-3 days / 1M tokens / 15-50). Used by N01 for triage and budget enforcement."
keywords: [research depth, token budget, wall-clock, source target, triangulation, l1 scan, l2 analysis, l3 deep-dive]
density_score: 0.94
related:
  - p12_wf_intelligence
  - p07_rubric_intelligence
  - p03_sp_intelligence_nucleus
  - n01_agent_intelligence
  - p10_out_research_brief
  - p11_qg_intelligence
---

# Research Depth Levels

| Level | Name | Wall-clock | Token budget | Sources | Source types | Triangulation | Output | Cost (est) |
|-------|------|-----------|--------------|---------|--------------|---------------|--------|-----------|
| L1 | Scan | < 30 min | <= 50K | 3-5 | web only | optional | Bullet-point snapshot | $0.05-0.50 |
| L2 | Analysis | 1-3 hours | 50K-200K | 5-15 | web + industry + 1 academic | 2+ sources per claim | Structured report with grids | $0.50-5 |
| L3 | Deep-Dive | 1-3 days | 200K-1M | 15-50 | all 5 types | 3+ sources per claim | Multi-section dossier with projections | $5-50 |

Costs assume Haiku for L1, Sonnet for L2, Opus for L3 reasoning + Ollama for retrieval reranking.

## L1 Scan Spec
- Sources: web only (first page results)
- Output: 5-10 bullet points
- Citations: inline URLs
- Confidence: label but don't deep-verify

## L2 Analysis Spec
- Sources: web + industry + 1 academic if available
- Output: sections with tables/grids
- Citations: full citation format
- Triangulation: 2+ sources per claim

## L3 Deep-Dive Spec
- Sources: web + academic + industry + government + social
- Output: multi-section report with executive summary
- Citations: full with reliability scores
- Triangulation: 3+ sources per claim
- Includes: trend analysis, projections, risk assessment

## Examples

**L1 Scan: "AI coding tools market"**
• GitHub Copilot dominates with 1M+ users (github.com/features/copilot)
• New entrants: Cursor, Replit, CodeT5+ gaining traction
• Pricing: $10-20/month subscription model standard
• Main use case: code completion, not full generation

**L2 Analysis: "AI coding tools competitive landscape"**
*Executive Summary*: Market consolidating around 3 tiers...
*Market Size*: $2.3B projected by 2025 (Gartner, IDC)
*Player Matrix*: [table with features vs. competitors]
*Adoption Barriers*: Security concerns (67% enterprises), accuracy gaps

**L3 Deep-Dive: "Strategic positioning in AI coding tools"**
*Executive Summary + Risk Assessment*
*Market Analysis*: 15-page section with trend projections
*Competitive Intelligence*: Patent analysis, funding rounds, team moves
*Strategic Recommendations*: 3 market entry scenarios with ROI models

## Selection Heuristic

| User signal | Recommended level |
|-------------|-------------------|
| "Quick question", "ballpark", "rough estimate" | L1 |
| "Compare X to Y", "what are the options" | L2 |
| "Should we enter market X", "investor presentation", "annual planning" | L3 |
| "Verify this fact" | L1 |
| "Audit", "regulatory review" | L3 |

## Anti-Patterns

| Anti-Pattern | Why It Fails | Correction |
|-------------|--------------|------------|
| Skipping depth selection | No budget; research drifts | L1/L2/L3 mandatory at intake |
| Choosing L3 for L1 question | Wastes 100x budget | Match level to decision stakes |
| Choosing L1 for strategic decision | False confidence on cheap data | Escalate to L2-L3 for high-stakes |
| Mixing levels mid-task | Inconsistent rigor | Re-scope and restart at correct level |

## Sources

- US IC Production Plan format -- L1/L2/L3 inspired by IC's Quick / Standard / Comprehensive intel cycles
- N01 measured costs from 2026-Q2 batch runs (logged in `.cex/learning_records/`)

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p12_wf_intelligence]] | downstream | 0.30 |
| [[p07_rubric_intelligence]] | downstream | 0.30 |
| [[p03_sp_intelligence_nucleus]] | upstream | 0.28 |
| [[n01_agent_intelligence]] | upstream | 0.26 |
| [[p10_out_research_brief]] | downstream | 0.25 |
