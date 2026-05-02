---
id: p10_out_trend_report
kind: output
8f: F6_produce
pillar: P10
nucleus: n01
title: "Output: Trend Report (with Momentum Quantification + Worked Example)"
version: 2.0.0
created: 2026-03-31
updated: 2026-05-02
author: n01_intelligence
domain: research-intelligence
quality: null
tags: [output, n01, trend, report, momentum, leading-indicator]
tldr: "Trend analysis template: 3-5 trends with measured momentum (% change over time), confidence (1-5 IC scale), evidence count, source diversity, and 'so what' implications. Anchored to trend_detector_n01."
keywords: [trend detection, confidence scoring, evidence count, source diversity, quantified metrics, qualitative signals, projected state, probability, leading indicator, lagging indicator]
density_score: 0.94
related:
  - p06_schema_trend_detection
  - trend_detector_n01
  - action_prompt_n01
  - p02_ra_brief_writer.md
  - p01_kc_confidence_scoring
  - kc_competitive_intelligence_methods
---

# Output: Trend Report

## Overview

A trend report identifies 3-5 directional movements in a domain and quantifies their momentum, evidence base, and strategic implications. Per N01's Analytical Envy lens, every trend MUST be characterized as leading vs lagging indicator, and momentum MUST be measured (not asserted).

## Indicator Types

| Type | Characteristic | Example | Use |
|------|---------------|---------|-----|
| Leading | Predicts future state | GitHub PR velocity in a framework | Strategic positioning |
| Lagging | Confirms past state | Quarterly revenue results | Validation |
| Coincident | Tracks current state | Active monthly users | Operational awareness |

## Template

```markdown
# Trend Report: {{DOMAIN}}
**Period**: {{TIMEFRAME}} | **Sources**: {{COUNT}} | **Date**: {{DATE}} | **Analyst**: N01

## Trends Detected

### 1. {{TREND_NAME}} [{{LEADING|LAGGING|COINCIDENT}}]
- **Momentum**: {{rising|stable|declining}} ({{%_change}} over {{period}}) [src: {{N}}]
- **Confidence**: {{1-5 IC}} ({{evidence_count}} data points across {{N_sources}} sources)
- **Impact**: {{HIGH|MED|LOW}} (affects {{audience_size}} {{audience_type}})
- **Evidence**:
  - Quantitative: {{metric_with_value_and_source}}
  - Qualitative: {{signal_with_source}}
  - Counter-evidence: {{contradicting_signals_if_any}}
- **So what**: {{specific_action}} by {{timeframe}} or {{risk/opportunity}}

### 2. {{TREND_NAME}} [{{TYPE}}]
[same structure]

### 3. {{TREND_NAME}} [{{TYPE}}]
[same structure]

## Trend Matrix

| Trend | Type | Momentum | Confidence | Impact | Action Required |
|-------|------|----------|-----------|--------|-----------------|
| {{NAME}} | L/Lg/C | rising/stable/falling ({{%}}) | {{1-5}} | H/M/L | {{verb}} {{target}} by {{date}} |

## Projections (6-12 months)

| Trend | Current State | Projected State | Probability | Wildcards |
|-------|--------------|----------------|-------------|----------|
| {{name}} | {{metric}} | {{projected metric}} | {{%}} | {{low_prob_high_impact}} |

## Sources (with IC grading)

[Numbered list per quality_gate_intelligence H07]
```

## Worked Example (AI Agent Framework Adoption Trends, April 2026)

```markdown
# Trend Report: Open-Source AI Agent Frameworks
**Period**: 2024-Q4 to 2026-Q2 | **Sources**: 8 | **Date**: 2026-04-30 | **Analyst**: N01

## Trends Detected

### 1. MCP Standard Adoption [LEADING]
- **Momentum**: rising (4 major adoptions in 5 months: Anthropic Nov 2024 -> OpenAI Mar 2025 -> Google Apr 2025 -> Microsoft May 2025) [src: 1, 2, 3, 4]
- **Confidence**: 5/5 (12 data points across 6 A-grade sources)
- **Impact**: HIGH (affects ~100% of agent-framework developers)
- **Evidence**:
  - Quantitative: 1,000+ public MCP servers in mcp.so registry (Apr 2026, up from 50 at Nov 2024 launch) = 20x growth in 17 months
  - Qualitative: Linux Foundation MCP Working Group formed Sep 2025 (governance neutrality signal)
  - Counter-evidence: LangChain has not yet adopted (custom wrapper required) [src 5]
- **So what**: Frameworks without native MCP support face growing compatibility liability. CEX positioned well (N07 MCP gateway). Window to ship MCP marketing assets: 6-9 months before becoming table-stakes.

### 2. LangChain Commercial Pivot Drag on OSS Velocity [LAGGING]
- **Momentum**: stable to slightly declining (LangChain v1.0 docs reduced; community frustration with breaking changes) [src: 5, 6]
- **Confidence**: 3/5 (3 data points; mostly forum sentiment)
- **Impact**: MED (affects ~50% of LangChain users)
- **Evidence**:
  - Quantitative: LangChain Discord: anecdotal increase in "should I migrate" threads since v1.0
  - Qualitative: HN/Reddit threads citing LangSmith pricing concerns
  - Counter-evidence: $125M Series B Apr 2026 = no commercial slowdown
- **So what**: Window of opportunity for alternative frameworks (CEX, CrewAI, LlamaIndex). Position as "stable, sovereign, no-lock-in." Cost-to-execute: M (3 KCs + landing page).

### 3. Multi-Runtime Agent Architectures [LEADING]
- **Momentum**: rising (Claude Code, Cursor, Cline, Aider all support multiple model providers as of 2026) [src: 7]
- **Confidence**: 4/5 (5 data points across 4 sources)
- **Impact**: HIGH (developer productivity tools converging on multi-provider as default)
- **Evidence**:
  - Quantitative: 4/5 top CLI agent tools support OpenAI + Anthropic + open models in latest releases
  - Qualitative: Anthropic Claude Code v1.x added subagent definitions (sin lens for routing)
  - Counter-evidence: Most production deployments still single-provider (lock-in inertia)
- **So what**: CEX 4-runtime architecture is on-trend; lead with "multi-runtime native" in positioning. Cost: S (KC update + README).

### 4. Brazilian and LATAM AI Tooling Ecosystem [LEADING]
- **Momentum**: rising (CrewAI BR founder, Maritaca AI funded $13M Sep 2024, Brazilian gov AI plan Jul 2024) [src: 8]
- **Confidence**: 3/5 (3 data points)
- **Impact**: MED (PT-BR community = 250M Lusophones)
- **Evidence**:
  - Quantitative: BR contributed 12% of CrewAI commits 2025 [estimate from gh API]
  - Qualitative: Joao Moura (CrewAI) actively engages BR community
  - Counter-evidence: Most foundation model labs still SF-centered
- **So what**: BR-to-BR seeding angle for CEX; recruit 3-5 contributors via LATAM channels. Cost: S (40 dev hours).

## Trend Matrix

| Trend | Type | Momentum | Confidence | Impact | Action Required |
|-------|------|----------|-----------|--------|-----------------|
| MCP standardization | Leading | rising +20x/17mo | 5/5 | HIGH | Ship MCP-native marketing in 90 days |
| LangChain OSS drag | Lagging | stable/declining | 3/5 | MED | Author "no-lock-in" KC in 30 days |
| Multi-runtime architectures | Leading | rising | 4/5 | HIGH | Lead positioning with "4-runtime native" |
| LATAM AI ecosystem | Leading | rising | 3/5 | MED | Recruit BR contributors in 60 days |

## Projections (6-12 months)

| Trend | Current State | Projected State | Probability | Wildcards |
|-------|--------------|----------------|-------------|----------|
| MCP servers | 1,000+ public | 5,000+ public | 75% | OAuth scope explosion may slow adoption |
| LangChain mindshare | 80% AI engineers | 60-70% | 55% | $125M Series B could reverse drag |
| 4-runtime as standard | 4/5 top tools | 5/5 + AWS / Azure CLI tools | 65% | Could fragment per cloud vendor |

## Sources

[1] Anthropic MCP launch. anthropic.com/news/model-context-protocol. 2024-11-25. IC: A/1.
[2] OpenAI MCP support. openai.com/index/new-tools-for-building-agents. 2025-03-26. IC: A/1.
[3] Google DeepMind MCP confirmation. deepmind.google. 2025-04. IC: A/2.
[4] Microsoft Copilot MCP. microsoft.com. 2025-05. IC: A/2.
[5] OpenAgents.org Agent Framework Comparison. openagents.org/blog. 2026-02. IC: B/2.
[6] LangChain HN/Reddit threads (sample). 2026 Q1-Q2. IC: D/3.
[7] Multi-runtime tool review (CEX project memory: feedback_multi_runtime_constraint.md). 2026. IC: A/1.
[8] CrewAI Brazilian founder profile. blog.crewai.com/author/joao/. IC: B/2.
```

## Anti-Patterns

| Anti-Pattern | Why It Fails | Correction |
|-------------|--------------|------------|
| Vague momentum ("rising fast") | Unfalsifiable | Quantify: % change over period, e.g., "20x in 17 months" |
| No counter-evidence | Confirmation bias | Mandatory counter-evidence row per trend |
| Mixing leading + lagging in same conclusion | Wrong basis for decision | Tag indicator type explicitly |
| Trends without "so what" | Inert observations | Mandatory action recommendation per trend |
| Single-source confidence 5/5 | Inflated confidence | Calibrate: 1 source = max 2/5; 3+ sources = max 4/5; >5 cross-domain = 5/5 |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_schema_trend_detection]] | upstream | 0.55 |
| [[trend_detector_n01]] | upstream | 0.40 |
| [[kc_competitive_intelligence_methods]] | upstream | 0.32 |
| [[action_prompt_n01]] | upstream | 0.28 |
| [[p02_ra_brief_writer.md]] | upstream | 0.25 |
| [[p01_kc_confidence_scoring]] | upstream | 0.22 |
