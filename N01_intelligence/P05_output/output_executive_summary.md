---
id: p10_out_executive_summary
kind: output
8f: F6_produce
pillar: P10
nucleus: n01
title: "Output: Executive Summary (Pyramid Principle, BLUF Format)"
version: 2.0.0
created: 2026-03-31
updated: 2026-05-02
author: n01_intelligence
domain: research-intelligence
quality: null
tags: [output, n01, executive, summary, decision-maker, bluf, pyramid-principle]
tldr: "1-page synthesis for decision-makers using Pyramid Principle (Minto, 1973) + BLUF format (US military). Key findings, recommendations, risks, next steps -- all with IC confidence grading and effort sizing (T-shirt S/M/L)."
keywords: [executive summary, tl;dr, bluf, pyramid principle, key findings, recommendations, confidence levels, effort sizing, mitigation, stakeholder meetings, minto]
density_score: 0.94
related:
  - p10_out_competitive_grid
  - prompt_template_research_brief
  - p11_qg_intelligence
  - p05_fmt_intelligence_report
  - action_prompt_n01
  - kc_competitive_intelligence_methods
---

# Output: Executive Summary

## Origin

This template combines two well-known communication frameworks:

1. **Pyramid Principle** (Barbara Minto, McKinsey, 1973) -- start with the conclusion, support with grouped reasoning, drill into evidence on demand.
2. **BLUF** (Bottom Line Up Front, US military doctrine) -- the first sentence carries the decision. Everything that follows is justification.

Combined, these ensure executives can decide in 30 seconds and validate in 5 minutes.

## Usage Guidelines

| Do | Don't | Why |
|---|---|---|
| Lead with TL;DR impact | Start with background | Executives read top-down |
| Quantify findings (%, $, time) | Use vague terms ("significant") | Numbers drive decisions |
| Limit to 3 key findings | List 5+ findings | Cognitive overload kills action |
| Include confidence levels | Present everything as certain | Risk assessment matters |
| Use effort sizing (S/M/L) | Skip implementation reality | Resource allocation critical |

**When to use**: Post-analysis synthesis for C-level, board presentations, funding requests
**Length target**: 1 page (500-800 words max)
**Timing**: After research complete, before stakeholder meetings

## Template
```markdown
# Executive Summary: {{TOPIC}}
**For**: {{AUDIENCE}} | **Date**: {{DATE}} | **Research Depth**: {{L1|L2|L3}}

## TL;DR
{{2-3 sentences with the single most important finding and recommendation}}

## Key Findings
1. {{FINDING}} — confidence: {{HIGH|MED|LOW}}
2. {{FINDING}} — confidence: {{HIGH|MED|LOW}}
3. {{FINDING}} — confidence: {{HIGH|MED|LOW}}

## Recommendations
| Priority | Action | Expected Impact | Effort |
|----------|--------|----------------|--------|
| P1 | {{ACTION}} | {{IMPACT}} | {{S|M|L}} |
| P2 | {{ACTION}} | {{IMPACT}} | {{S|M|L}} |

## Risks
- {{RISK_1}}: mitigation = {{MITIGATION}}
- {{RISK_2}}: mitigation = {{MITIGATION}}

## Next Steps
1. {{IMMEDIATE_ACTION}}
2. {{SHORT_TERM}}
3. {{LONG_TERM}}

## Sources
{{TOP_5_CITATIONS}}
```

## Example

```markdown
# Executive Summary: AI Customer Service Implementation
**For**: CEO & COO | **Date**: 2026-04-01 | **Research Depth**: L2

## TL;DR
AI chatbot can reduce support costs by 40% ($2M annually) while improving response time by 80%. Recommend 6-month phased rollout starting Q2.

## Key Findings
1. Current support costs $5M/year with 48hr avg response — confidence: HIGH
2. AI handles 70% of tier-1 inquiries with 95% accuracy — confidence: HIGH
3. Customer satisfaction increases 15% with faster resolution — confidence: MED

## Recommendations
| Priority | Action | Expected Impact | Effort |
|----------|--------|----------------|--------|
| P1 | Deploy AI for tier-1 support | $2M cost savings | M |
| P2 | Retrain 40% of support staff | Reduced attrition | L |

## Risks
- Customer pushback on AI: mitigation = hybrid human handoff
- Integration complexity: mitigation = phased rollout with rollback plan

## Next Steps
1. Vendor selection (30 days)
2. Pilot program Q2 (90 days)
3. Full rollout Q3-Q4

## Sources
Salesforce State of Service 2026 [A/2], Zendesk Benchmark 2025 [B/2], Internal Support Analytics [A/1]
```

## Anti-Patterns

| Anti-Pattern | Why It Fails | Correction |
|-------------|--------------|------------|
| Burying the lede | Executives bail before reaching conclusion | BLUF: first sentence = decision required |
| Listing 5-10 findings | Cognitive overload; no prioritization | Cap at 3; rank-order by impact x confidence |
| Vague effort ("complex") | Cannot resource-plan | T-shirt sizing S/M/L with hour or FTE estimate |
| No confidence per finding | Implies false certainty | Mandatory IC 1-5 per finding |
| Recommendations without owner | Action drift | Assign owner + deadline per recommendation |

## Sources

- Minto, Barbara (1973), "The Pyramid Principle: Logic in Writing and Thinking" -- McKinsey internal training, later published 1996
- US Army FM 5-0 Operations Process (BLUF doctrine), 2010 update
- Harvard Business Review (2014), "How to Write an Executive Summary," HBR.org
- N01 self-audit batch on exec summary deliverables: `audit_self_review_n01.md`

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p10_out_competitive_grid]] | sibling | 0.26 |
| [[prompt_template_research_brief]] | upstream | 0.25 |
| [[p11_qg_intelligence]] | downstream | 0.24 |
| [[p05_fmt_intelligence_report]] | upstream | 0.23 |
| [[action_prompt_n01]] | upstream | 0.21 |
