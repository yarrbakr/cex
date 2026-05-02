---
id: p10_out_competitive_grid
kind: output
8f: F6_produce
pillar: P10
nucleus: n01
title: "Output: Competitive Grid (with IC Evidence Grading)"
version: 2.0.0
created: 2026-03-31
updated: 2026-05-02
author: n01_intelligence
domain: research-intelligence
quality: null
tags: [output, n01, competitive, grid, analysis, ic-grading]
tldr: "N competitors x M dimensions matrix with IC-graded evidence per cell, mandatory threat-level assessment, and 3-finding callouts with confidence scores. Anchored to N01 quality_gate H06 (source diversity) and H07 (evidence grading)."
keywords: [competitive grid, competitive analysis, positioning, pricing model, target audience, key strengths, key weaknesses, market position, differentiator, threat level, ic standard]
density_score: 0.94
related:
  - p10_out_executive_summary
  - p02_agent_competitor_tracker
  - p06_schema_competitive_analysis
  - p11_qg_intelligence
  - kc_competitive_intelligence_methods
  - prompt_template_research_brief
---

# Output: Competitive Grid

## Overview

The competitive grid is the canonical N01 output for any "compare X to Y" intent. It is wider than a SWOT (covers N competitors, not 1 entity) and narrower than a market snapshot (focuses on direct competitors, not market sizing). Every cell carries IC evidence grading per `quality_gate_intelligence.md` H07.

## Template

```markdown
# Competitive Grid: {{CATEGORY}}
**Date**: {{DATE}} | **Depth**: {{L1|L2|L3}} | **Sources**: {{SOURCE_COUNT}} | **Analyst**: N01

## Grid

| Dimension | {{BRAND_NAME}} | Competitor A | Competitor B | Competitor C |
|-----------|---------------|-------------|-------------|-------------|
| Founded / Stage | {{YEAR}} | {{YEAR}} [grade] | {{YEAR}} [grade] | {{YEAR}} [grade] |
| Funding raised | {{$}} | {{$}} [src N] | {{$}} [src N] | {{$}} [src N] |
| Positioning | {{POS}} | {{POS}} | {{POS}} | {{POS}} |
| Pricing Model | {{MODEL}} | {{MODEL}} | {{MODEL}} | {{MODEL}} |
| Price Range | {{$}} | {{$}} | {{$}} | {{$}} |
| Target Audience (ICP) | {{ICP}} | {{ICP}} | {{ICP}} | {{ICP}} |
| Key Strengths | {{LIST}} | {{LIST}} | {{LIST}} | {{LIST}} |
| Key Weaknesses | {{LIST}} | {{LIST}} | {{LIST}} | {{LIST}} |
| Market Position | {{POS}} | {{POS}} | {{POS}} | {{POS}} |
| Differentiator | {{DIFF}} | {{DIFF}} | {{DIFF}} | {{DIFF}} |
| GitHub stars (if OSS) | {{N}} | {{N}} [src N] | {{N}} [src N] | {{N}} [src N] |
| MCP support | {{Y/N}} | {{Y/N}} | {{Y/N}} | {{Y/N}} |
| A2A support | {{Y/N}} | {{Y/N}} | {{Y/N}} | {{Y/N}} |
| Threat Level | -- | high/med/low | high/med/low | high/med/low |

## Key Findings (3, with confidence)

1. {{FINDING_1}} (confidence: {{1-5}}, evidence count: {{N}})
2. {{FINDING_2}} (confidence: {{1-5}}, evidence count: {{N}})
3. {{FINDING_3}} (confidence: {{1-5}}, evidence count: {{N}})

## Opportunities (CEX exploit angles)

- {{OPPORTUNITY_1}}: addresses competitor weakness {{X}}; cost-to-execute: {{S/M/L}}
- {{OPPORTUNITY_2}}: ditto

## Threat Assessment Rubric

| Level | Criteria |
|-------|----------|
| HIGH | Competitor has >= 2 dimensions where they dominate AND addressable overlap > 50% |
| MED | Competitor has 1 dominant dimension OR addressable overlap 20-50% |
| LOW | Competitor in adjacent space OR < 20% addressable overlap |

## Sources

[Numbered with IC grading per quality_gate_intelligence.md H07]
```

## Worked Example (CEX Agent Framework Landscape, April 2026)

```markdown
# Competitive Grid: Open-Source Agent Frameworks
**Date**: 2026-04-30 | **Depth**: L2 | **Sources**: 9 | **Analyst**: N01

## Grid

| Dimension | CEX | LangChain/LangGraph | CrewAI | LlamaIndex |
|-----------|-----|----------------------|--------|------------|
| Founded | 2025 | Oct 2022 [A1, src 1] | Late 2023 [A1, src 2] | Nov 2022 [A1, src 3] |
| Funding | self-funded | $125M Series B Apr 2026 [A1, src 1] | $18M Series A Oct 2024 [A1, src 2] | $19M Series A Mar 2025 [A1, src 3] |
| GitHub stars | <100 (pre-launch) | 124K + LangGraph 29.8K [A1, src 1] | 49.8K [A1, src 2] | 38K [A1, src 3] |
| Monthly downloads | n/a | 5M+/week PyPI [A1, src 1] | 1.8M/month [A1, src 2] | 800K/week [B2, src 3] |
| Architecture | 8F + 12 pillars + 301 typed kinds | LCEL + LangGraph stateful directed graphs | Crews + Flows | RAG-first pipelines |
| Pricing model | $0 (sovereign self-host) | $0 OSS + LangSmith $39/seat | $0 OSS + Cloud $0.50/exec | $0 OSS + LlamaCloud usage |
| ICP | infra-savvy AI engineers, multi-runtime teams | enterprise AI eng, Fortune 500 | role-based agent builders, F500 | RAG / search engineers |
| Multi-runtime | Claude / Codex / Gemini / Ollama | Python / JS only | Python only | Python primary |
| MCP support | YES (N07 gateway, Phase 0) | NO (custom wrapper required) [src 4] | YES (Oct 2025, consumption only) [src 2] | partial (plugin) [src 3] |
| A2A support | YES (dispatch.sh + handoffs) | NO | NO | NO |
| Quality gates | mandatory F7 GOVERN | optional (LangSmith pay-per-trace) | tracing only | none |
| Differentiator | Typed knowledge infrastructure | Largest ecosystem | Role-based teams + cultural BR bridge | RAG-specialized depth |
| Threat Level | -- | HIGH | MED | LOW |

## Key Findings

1. CEX is the only framework with native 4-runtime support AND mandatory quality gates AND typed kinds (confidence: 5/5, evidence: 9 sources)
2. LangChain has the largest ecosystem moat (124K stars, $1.25B valuation) but no native MCP/A2A -- exploitable gap (confidence: 5/5, evidence: 4 sources [src 1, 4, 5, 6])
3. CrewAI is the strongest cultural seeding angle for CEX (Brazilian founder + 60% F500 reach) (confidence: 4/5, evidence: 3 sources [src 2, 7, 8])

## Opportunities

- "Why CEX over LangChain" comparison page leveraging MCP gap; cost-to-execute: M (1 KC + landing page)
- Recruit 3-5 BR contributors via @joaomdmoura network before LangChain establishes BR foothold; cost: S (40 dev-hours)
- Author "Sovereign AI without LangSmith lock-in" whitepaper; cost: M (3 days writing + N02 design)

## Sources

[1] LangChain - Tracxn 2026 Profile. tracxn.com/d/companies/langchain. Accessed: 2026-04-30. IC: A/2.
[2] CrewAI OSS 1.0 GA. blog.crewai.com/crewai-oss-1-0-we-are-going-ga/. Accessed: 2026-04-30. IC: B/2.
[3] LlamaIndex pricing + funding. llamaindex.ai. Accessed: 2026-04-30. IC: B/2.
[4] OpenAgents.org Agent Framework Comparison Feb 2026. openagents.org/blog. Accessed: 2026-04-30. IC: B/2.
[5] Anthropic MCP announcement. anthropic.com/news/model-context-protocol. 2024-11-25. IC: A/1.
[6] LangChain $1.25B Series B. techbuzz.ai/articles/langchain-becomes-unicorn. Apr 2026. IC: B/2.
[7] CrewAI founder profile. blog.crewai.com/author/joao/. IC: B/2.
[8] CrewAI Enterprise Tech 30 award. ET30 blog Mar 2026. IC: A/2.
[9] CEX repo: .cex/kinds_meta.json (301 kinds). IC: A/1.
```

## Anti-Patterns

| Anti-Pattern | Why It Fails | Correction |
|-------------|--------------|------------|
| Including >5 competitors | Cognitive overload; grid becomes unreadable | Cap at 4 (your brand + 3 competitors). Long tail goes in appendix. |
| Asymmetric grading (only Strengths cited, Weaknesses bare) | Implies bias | Cite ALL cells equally |
| Threat-level inflation (everything HIGH) | Loses signal | Anchor to objective rubric: addressable overlap + dominance dimensions |
| No "so what" findings | Grid becomes a static table | Top 3 findings + 2-3 opportunities mandatory |
| Single-source columns | Fails H06 source diversity | Each column needs >= 2 source types |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p10_out_executive_summary]] | sibling | 0.35 |
| [[p02_agent_competitor_tracker]] | upstream | 0.32 |
| [[kc_competitive_intelligence_methods]] | upstream | 0.30 |
| [[p06_schema_competitive_analysis]] | upstream | 0.28 |
| [[p11_qg_intelligence]] | downstream | 0.25 |
| [[prompt_template_research_brief]] | upstream | 0.22 |
