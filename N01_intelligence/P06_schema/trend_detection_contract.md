---
id: p06_schema_trend_detection
kind: schema
8f: F1_constrain
pillar: P06
nucleus: n01
title: "Trend Detection Contract (Indicator Type + Momentum + IC Confidence)"
version: 2.0.0
created: 2026-03-31
updated: 2026-05-02
author: n01_intelligence
domain: research-intelligence
quality: null
tags: [schema, n01, trend, detection, momentum, leading-indicator, ic-grading]
tldr: "Trend signal schema with mandatory indicator-type tag (leading/lagging/coincident), quantified momentum (% change over period), IC confidence mapping, evidence count, and counter-evidence field. Adapted from CIA Tradecraft Primer indicator analysis."
keywords: [trend signal, momentum, leading indicator, lagging indicator, coincident indicator, confidence mapping, source quality card, ic standard, counter-evidence]
density_score: 0.94
related:
  - p10_out_trend_report
  - action_prompt_n01
  - trend_detector_n01
  - p11_qg_intelligence
  - p01_kc_confidence_scoring
  - kc_research_bias_taxonomy
---

# Trend Detection Contract

## Trend Signal (canonical schema)

| Field | Type | Description | Required |
|-------|------|-------------|----------|
| name | string | Trend name (verb-led where possible: "MCP adoption rising") | YES |
| category | enum: tech\|market\|regulatory\|consumer\|competitive | Trend type | YES |
| indicator_type | enum: leading\|lagging\|coincident | When does signal arrive vs the trend it tracks? | YES |
| momentum | enum: rising\|stable\|declining | Direction | YES |
| momentum_pct | float | % change over observation period (e.g., +20x in 17mo) | YES |
| timeframe | string | Observation window (ISO-8601: "2024-11/2026-04") | YES |
| confidence | int 1-5 | IC confidence (see mapping below) | YES |
| evidence_count | int | Number of supporting data points | YES |
| source_diversity | int | Distinct source types backing the trend | YES |
| sources | list[SourceQualityCard] | Supporting sources with IC grades | YES |
| counter_evidence | list[string] | Contradicting signals (NULL if none -- but require explicit NULL) | YES |
| impact | enum: HIGH\|MED\|LOW | Potential impact on user's business | YES |
| so_what | string | Action recommendation tied to specific timeframe | YES |

## Confidence Mapping (calibrated to IC scale 1-5)

| Evidence count | Source diversity | Source quality | IC confidence | Use |
|---------------|------------------|---------------|---------------|-----|
| 5+ points | 3+ source types | 3+ A/B grade | 5/5 | Cite as confirmed trend |
| 3-4 points | 2 source types | 2+ B grade | 4/5 | Cite as probably true |
| 2 points | 2 source types | mixed | 3/5 | Cite as possibly true |
| 1-2 points | 1 source type | any | 2/5 | Flag as emerging signal |
| 1 point | 1 source | weak | 1/5 | Discard or escalate to L2 research |

## Indicator Type Field (CIA Tradecraft Primer adaptation)

| Type | Definition | Example | Best for |
|------|-----------|---------|----------|
| Leading | Signal precedes the trend | GitHub PR velocity in framework X | Strategic positioning, early action |
| Lagging | Signal confirms past trend | Quarterly revenue results | Validation, post-mortem |
| Coincident | Signal tracks current state | Active monthly users | Operational awareness, monitoring |

The indicator type drives the so_what field: leading -> proactive recommendations; lagging -> retrospective conclusions; coincident -> ongoing monitoring tasks.

## Usage Guidelines

**When to use:**
- Tracking industry shifts that could affect business strategy
- Monitoring competitive landscape changes
- Identifying emerging technologies or market opportunities
- Quarterly business review trend analysis

**Anti-patterns:**
- Single-source trend identification (confidence < 0.70)
- Mixing different timeframes in one analysis
- Treating declining trends as automatically negative
- Ignoring regulatory trends for compliance-heavy industries

**Examples (with indicator type):**
- Rising LEADING: "MCP standardization" (tech, +20x in 17mo, 5/5 confidence, 12 data points)
- Rising LEADING: "Multi-runtime agent architectures" (tech, 4/5 top tools, 4/5 confidence, 5 data points)
- Stable COINCIDENT: "Remote work adoption" (market, 4/5 confidence, 5 sources)
- Declining LAGGING: "Traditional retail expansion" (market, 4/5 confidence, 6 sources)

## Sources

- CIA Center for the Study of Intelligence, "A Tradecraft Primer: Structured Analytic Techniques" (2009)
- US Conference Board Leading Economic Index methodology (2010)
- N01 audit batch on trend reports: showed indicator type missing in 65% of pre-template reports

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p10_out_trend_report]] | downstream | 0.40 |
| [[action_prompt_n01]] | upstream | 0.31 |
| [[trend_detector_n01]] | upstream | 0.30 |
| [[p11_qg_intelligence]] | downstream | 0.27 |
| [[p01_kc_confidence_scoring]] | upstream | 0.25 |
