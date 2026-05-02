---
id: p10_out_market_snapshot
kind: output
8f: F6_produce
pillar: P10
nucleus: n01
title: "Output: Market Snapshot (TAM/SAM/SOM with Triangulated Methodology)"
version: 2.0.0
created: 2026-03-31
updated: 2026-05-02
author: n01_intelligence
domain: research-intelligence
quality: null
tags: [output, n01, market, tam, sam, som, snapshot, triangulation]
tldr: "Market sizing template with mandatory dual-method triangulation (top-down + bottom-up), IC-graded source citations, segment breakout, and CAGR projection. Anchored to kc_market_sizing_methodology."
keywords: [tam, sam, som, cagr, gartner, idc, market sizing, top-down, bottom-up, triangulation, ic standard]
density_score: 0.94
related:
  - kc_market_sizing_methodology
  - p10_out_research_brief
  - action_prompt_n01
  - p11_qg_intelligence
  - p07_eval_research_outputs
---

# Output: Market Snapshot

## Overview

A market snapshot quantifies opportunity space at three nested levels (TAM > SAM > SOM) and is the canonical N01 output for "how big is X market" intents. Per kc_market_sizing_methodology, EVERY size estimate MUST be triangulated by at least two independent methods (typically top-down from analyst reports + bottom-up from unit economics).

## Definitions

| Acronym | Full | Meaning | Typical use |
|---------|------|---------|-------------|
| TAM | Total Addressable Market | Universe -- everyone who could theoretically buy | "If we owned 100% of demand" |
| SAM | Serviceable Addressable Market | TAM filtered by who we CAN serve (geo, language, segment) | Realistic ceiling |
| SOM | Serviceable Obtainable Market | SAM filtered by who we WILL win (3-5 yr horizon) | Operational target |

## Triangulation Methods

| Method | How | Input data | Strength |
|--------|-----|-----------|----------|
| Top-down | Take published total market size; filter by segment % | Gartner, IDC, Statista, Tracxn | Fast; defensible to investors |
| Bottom-up | Count buyers x avg spend | Customer DB, census, primary survey | Defensible; specific to your funnel |
| Value-theory | Estimate value created x capture rate | Unit economics + comparable margins | Useful for new categories with no analyst coverage |

H01 of `quality_gate_intelligence` requires >= 2 of these methods to agree within 50% before publication.

## Template

```markdown
# Market Snapshot: {{CATEGORY}}
**Geography**: {{GEO}} | **Date**: {{DATE}} | **Sources**: {{COUNT}} | **Analyst**: N01

## Market Size (Triangulated)

| Metric | Top-Down | Bottom-Up | Value-Theory | Reconciled | IC Confidence |
|--------|----------|-----------|--------------|-----------|---------------|
| TAM | {{$}} [src N] | {{$}} [src N] | {{$}} [src N] | {{$}} | {{1-5}} |
| SAM | {{$}} [src N] | {{$}} [src N] | n/a | {{$}} | {{1-5}} |
| SOM | n/a | {{$}} [src N] | {{$}} [src N] | {{$}} | {{1-5}} |
| CAGR (5yr) | {{%}} [src N] | n/a | n/a | {{%}} | {{1-5}} |

## Segments

| Segment | Size | Growth | Our Position | Source IC |
|---------|------|--------|-------------|-----------|
| {{SEG1}} | {{$}} | {{%}} | {{POSITION}} | [src N: A/1] |
| {{SEG2}} | {{$}} | {{%}} | {{POSITION}} | [src N: B/2] |

## Key Metrics

- Active players: {{COUNT}} [src N]
- Avg ticket size: {{$}} [src N]
- Dominant business model: {{MODEL}} [src N]
- Regulatory regime: {{STATUS}} [src N]
- Growth driver: {{TREND}} [src N]

## Sources (with IC grading)

[Numbered list per quality_gate_intelligence H07]
```

## Worked Example (AI Agent Frameworks Market, April 2026)

```markdown
# Market Snapshot: Open-Source AI Agent Frameworks
**Geography**: Global | **Date**: 2026-04-30 | **Sources**: 8 | **Analyst**: N01

## Market Size (Triangulated)

| Metric | Top-Down | Bottom-Up | Value-Theory | Reconciled | IC Confidence |
|--------|----------|-----------|--------------|-----------|---------------|
| TAM | $84B AI agent market 2026 [Statista, A/2] | 2.3M AI eng x $250 avg license = $575M direct OSS-adjacent revenue | $5T enterprise value created x 2% capture | $84B platform / $5-15B OSS-adjacent | 3/5 |
| SAM | $24B framework + observability [Gartner, A/2] | 600K active monthly users LangChain + 100K certified CrewAI = ~700K [B2] | -- | $2.5-5B paid layer of OSS frameworks | 3/5 |
| SOM (CEX 3yr) | n/a | 50K target users x $0 (CEX is OSS) = -- monetization via infoproducts | $5M/year infoproduct revenue (per project memory) | -- | 4/5 |
| CAGR (2025-2030) | 32% [Statista A/2] | -- | -- | 30-35% | 3/5 |

## Segments

| Segment | Size 2026 | Growth | Our Position | Source IC |
|---------|-----------|--------|-------------|-----------|
| Enterprise Fortune 500 | $12B | 28% | NOT TARGETING (CEX is solo-builder) | A/2 (Gartner) |
| Mid-market (100-1000 employees) | $6B | 35% | candidate | B/2 (IDC) |
| SMB / startups | $3B | 42% | PRIMARY ICP | B/2 (estimate) |
| Solo developers / hackers | $0.5B (LTV terms) | 65% | PRIMARY ICP | C/3 (extrapolation) |

## Key Metrics

- Active players: 30+ open frameworks; top 5 (LangChain, CrewAI, LlamaIndex, AutoGen, OpenAI Agents SDK) = ~85% mindshare [B/2]
- Avg ticket: $0 OSS / $39-39+/seat for managed (LangSmith, CrewAI Cloud) [A/1]
- Dominant model: Free OSS + paid hosted SaaS upsell [A/1]
- Regulatory: Emerging EU AI Act (Aug 2024) + ISO/IEC 42001 (Dec 2023) [A/1]
- Growth driver: MCP standardization (Nov 2024) + multi-agent enterprise pilots [A/1]

## Sources

[1] Statista AI agent market 2026, 2026-Q1. statista.com. Accessed: 2026-04-30. IC: A/2.
[2] Gartner Magic Quadrant AI Engineering 2026, 2026-03. IC: A/1.
[3] IDC Worldwide AI Spending Guide 2026, 2026-02. IDC. IC: A/1.
[4] LangChain Tracxn 2026 Profile. tracxn.com. IC: A/2.
[5] CrewAI 100K certified developers. crewai.com. IC: B/2.
[6] EU AI Act timeline. europarl.europa.eu. 2024-08. IC: A/1.
[7] ISO/IEC 42001:2023. iso.org. IC: A/1.
[8] CEX project memory: monetization_strategy.md. Internal. IC: A/1.
```

## Usage Guidelines

| Use When | Don't Use When |
|----------|----------------|
| Strategic positioning ("should we enter X market?") | Tactical operational decisions |
| Investor / board presentations | Daily standup updates |
| Annual planning + 3-year projections | Sprint planning |
| New segment evaluation | Bug-fix prioritization |

## Anti-Patterns

| Anti-Pattern | Why It Fails | Correction |
|-------------|--------------|------------|
| Single-method TAM (top-down only) | Analyst numbers can drift 50-100% across reports | Always triangulate with bottom-up |
| Same number for TAM/SAM/SOM | Implies analyst is conflating definitions | Distinct calculation per layer |
| No CAGR | Static snapshots can't drive decisions | Always include 3-5 yr CAGR with source |
| Vague "high growth market" | Unfalsifiable | Quantify CAGR with source |
| Mixing geographies | Distorts segment view | Lock geo at top of doc |

## Sources

- Kim & Mauborgne (2005), "Blue Ocean Strategy" -- TAM/SAM/SOM popularization in modern strategy
- Gartner Worldwide AI Market Forecast methodology (annual): https://www.gartner.com/en
- IDC Worldwide AI Software Market Forecast (annual): https://www.idc.com/
- CB Insights State of AI report series: https://www.cbinsights.com/research/

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[kc_market_sizing_methodology]] | upstream | 0.45 |
| [[p10_out_research_brief]] | sibling | 0.35 |
| [[action_prompt_n01]] | upstream | 0.30 |
| [[p11_qg_intelligence]] | downstream | 0.28 |
| [[p07_eval_research_outputs]] | upstream | 0.25 |
