---
id: p10_out_swot_analysis
kind: output
8f: F6_produce
pillar: P10
nucleus: n01
title: "Output: SWOT Analysis (with Cited Evidence Per Quadrant)"
version: 2.0.0
created: 2026-03-31
updated: 2026-05-02
author: n01_intelligence
domain: research-intelligence
quality: null
tags: [output, n01, swot, strategic, analysis, evidence-grading]
tldr: "4-quadrant SWOT with mandatory IC evidence grading per item, source citation, and cross-quadrant strategic implications (SO/WO/ST/WT). Adapted from Weihrich (1982) TOWS Matrix."
keywords: [swot analysis, strengths, weaknesses, opportunities, threats, strategic implications, tows matrix, evidence grading, ic standard]
density_score: 0.93
related:
  - p06_schema_competitive_analysis
  - p10_out_competitive_grid
  - p11_qg_intelligence
  - kc_competitive_intelligence_methods
  - action_prompt_n01
---

# Output: SWOT Analysis

## Origin

SWOT (Strengths, Weaknesses, Opportunities, Threats) was formalized by Albert Humphrey (Stanford Research Institute, 1960s) and operationalized as the TOWS Matrix by Heinz Weihrich (1982) which adds the cross-quadrant strategy derivation step that distinguishes a useful SWOT from a list of bullets. N01 templates ALWAYS use the TOWS variant -- raw SWOT without cross-strategies fails H02 of `quality_gate_advanced_n01`.

## Template

```markdown
# SWOT: {{ENTITY}} in {{CATEGORY}}
**Date**: {{DATE}} | **Sources**: {{COUNT}} | **Analyst**: N01

## Matrix

|  | Helpful | Harmful |
|---|---------|---------|
| **Internal (controllable)** | **Strengths** | **Weaknesses** |
|  | S1: {{ITEM}} [grade: A1] [src: {{N}}] | W1: {{ITEM}} [grade: B2] [src: {{N}}] |
|  | S2: {{ITEM}} [grade: B2] [src: {{N}}] | W2: {{ITEM}} [grade: A1] [src: {{N}}] |
|  | S3: {{ITEM}} [grade: A1] [src: {{N}}] | W3: {{ITEM}} [grade: C3] [src: {{N}}] |
| **External (uncontrollable)** | **Opportunities** | **Threats** |
|  | O1: {{ITEM}} [grade: B2] [src: {{N}}] | T1: {{ITEM}} [grade: A1] [src: {{N}}] |
|  | O2: {{ITEM}} [grade: B2] [src: {{N}}] | T2: {{ITEM}} [grade: B2] [src: {{N}}] |
|  | O3: {{ITEM}} [grade: C3] [src: {{N}}] | T3: {{ITEM}} [grade: B2] [src: {{N}}] |

## TOWS Strategy Matrix (cross-quadrant -- mandatory)

| | O (External Opportunities) | T (External Threats) |
|---|----------------------------|----------------------|
| **S (Internal Strengths)** | **SO**: aggressive growth strategy | **ST**: defensive strategy |
| **W (Internal Weaknesses)** | **WO**: turnaround / acquire strategy | **WT**: retreat / divest strategy |

## Strategic Implications (per cell, with confidence)

- **SO** (use strengths for opportunities): {{STRATEGY}} (confidence: {{1-5}}, payoff window: {{months}})
- **WO** (fix weaknesses to capture opportunities): {{STRATEGY}} (confidence: {{1-5}}, investment: {{$/effort}})
- **ST** (use strengths to counter threats): {{STRATEGY}} (confidence: {{1-5}}, time-to-deploy: {{weeks}})
- **WT** (minimize weaknesses, avoid threats): {{STRATEGY}} (confidence: {{1-5}}, opportunity cost: {{$/lost}})

## Sources
{{ENUMERATED_CITATIONS_WITH_GRADES}}
```

## Worked Example (CEX vs LangChain Landscape, April 2026)

```markdown
# SWOT: CEX in AI Agent Frameworks
**Date**: 2026-04-30 | **Sources**: 7 | **Analyst**: N01

## Matrix

|  | Helpful | Harmful |
|---|---------|---------|
| **Internal** | **Strengths** | **Weaknesses** |
|  | S1: 301 typed kinds (no competitor offers) [A1] [src: 1, 2] | W1: Single-developer project [A1] [src: internal] |
|  | S2: 4-runtime support (Claude/Codex/Gemini/Ollama) [A1] [src: 3] | W2: Pre-1.0 version (v1.5.0 Apr 2026) [A1] [src: CHANGELOG] |
|  | S3: Sovereign self-host model (zero per-execution fee) [A1] [src: README] | W3: <100 GitHub stars vs 124K LangChain [B2] [src: 4] |
| **External** | **Opportunities** | **Threats** |
|  | O1: MCP standardization (Anthropic+OpenAI+Google) [A1] [src: 5] | T1: LangChain Series B $125M raised Apr 2026 [A1] [src: 6] |
|  | O2: Brazilian CrewAI founder = BR-to-BR seeding angle [B2] [src: 7] | T2: CrewAI 60% Fortune 500 penetration [B2] [src: 1] |
|  | O3: Open-source backlash to LangSmith pricing [B2] [src: HN threads] | T3: Vendor lock-in via LangSmith creates ecosystem moat [A1] [src: 4] |

## TOWS Strategy Matrix

| | O | T |
|---|---|---|
| **S** | **SO**: Lead with MCP-native gateway + multi-runtime as differentiation; target teams burned by LangChain v1.0 breaking changes | **ST**: Position 4-runtime as anti-lock-in narrative against LangSmith pricing |
| **W** | **WO**: Recruit 3-5 contributors via BR community before LangChain establishes BR foothold | **WT**: Avoid frontal feature competition; double down on typed-knowledge differentiation |

## Strategic Implications

- **SO**: Ship "Why CEX over LangChain" comparison page exploiting MCP gap (confidence: 4/5, payoff window: 3-6 months)
- **WO**: Open Discord + create starter videos in PT-BR within 60 days (confidence: 3/5, investment: $0 + 40h)
- **ST**: Author "Sovereign AI" positioning whitepaper (confidence: 4/5, time-to-deploy: 4 weeks)
- **WT**: Defer competing on UX/visual editor (CrewAI Cloud feature); CEX wins on rigor not UI (confidence: 5/5, opportunity cost: -)

## Sources

[1] CrewAI OSS 1.0 GA announcement, blog.crewai.com, 2025-10. Accessed: 2026-04-30. Reliability: B/2.
[2] CEX repo: .cex/kinds_meta.json (301 kinds verified). Reliability: A/1.
[3] CEX repo: .cex/config/nucleus_models.yaml (4-runtime fallback chains). Reliability: A/1.
[4] LangChain - 2026 Company Profile, Tracxn, 2026-04. Accessed: 2026-04-30. Reliability: A/2.
[5] Model Context Protocol announcement, anthropic.com, 2024-11-25. Accessed: 2026-04-30. Reliability: A/1.
[6] LangChain $1.25B valuation, TechBuzz, 2026-04. Accessed: 2026-04-30. Reliability: B/2.
[7] CrewAI founder background, blog.crewai.com/author/joao/, 2026-04. Accessed: 2026-04-30. Reliability: B/2.
```

## Usage Guidelines

| Use When | Don't Use When |
|----------|----------------|
| Strategic positioning decisions | Tactical / operational decisions |
| Investor / board presentations | Daily standup |
| Annual planning cycles | Sprint planning |
| Competitive entry/exit decisions | Bug-fix prioritization |

## Anti-Patterns

| Anti-Pattern | Why It Fails | Correction |
|-------------|--------------|------------|
| SWOT without TOWS | Lists become inert; no decision derived | ALWAYS include cross-quadrant strategy table |
| Internal/external confusion (e.g., listing competitors as Weakness) | Categorical error | Internal = controllable; External = market-determined |
| Unsourced bullets | Cannot defend in review | Require IC grading per item |
| 10+ items per quadrant | Cognitive overload | Cap at 5 per quadrant; rank-order |
| Symmetric SWOT (3 of each just because) | Implies false balance | Quadrants need NOT be equal -- some entities are S-heavy |

## Sources

- Humphrey, Albert (1960s, SRI International) -- original SWOT framework
- Weihrich, Heinz (1982), "The TOWS Matrix: A Tool for Situational Analysis," Long Range Planning, vol. 15 issue 2, pp. 54-66
- Helms & Nixon (2010), "Exploring SWOT analysis -- where are we now?", Journal of Strategy and Management, 3(3), pp. 215-251

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_schema_competitive_analysis]] | upstream | 0.32 |
| [[p10_out_competitive_grid]] | sibling | 0.30 |
| [[p11_qg_intelligence]] | downstream | 0.28 |
| [[kc_competitive_intelligence_methods]] | upstream | 0.25 |
| [[action_prompt_n01]] | upstream | 0.22 |
