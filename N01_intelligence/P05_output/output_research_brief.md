---
id: p10_out_research_brief
kind: output
8f: F6_produce
pillar: P10
nucleus: n01
title: "Output: Research Brief (3-Depth Levels with Time + Cost Budget)"
version: 2.0.0
created: 2026-03-31
updated: 2026-05-02
author: n01_intelligence
domain: research-intelligence
quality: null
tags: [output, n01, research, brief, request, depth-levels, scoping]
tldr: "Research scoping template with 3 explicit depth levels (L1 quick, L2 standard, L3 deep), time + cost budgets, source-type preferences, and brand-context requirement. Adapted from the IC's Production Plan format."
keywords: [research brief, depth levels, time budget, cost budget, source types, brand context, scoping, ic production plan]
density_score: 0.94
related:
  - p06_schema_research_brief
  - p12_wf_intelligence
  - bld_collaboration_research_pipeline
  - p03_sp_intelligence_nucleus
  - p10_out_market_snapshot
  - p11_qg_intelligence
---

# Output: Research Brief

## Depth Levels (Mandatory Selection)

| Level | Wall-clock | Token budget (est) | Source target | Use case |
|-------|-----------|--------------------|--------------|----------|
| L1 (quick) | < 30 min | <= 50K tokens | 3-5 sources | Fact verification, named-entity lookup |
| L2 (standard) | 1-3 hours | 50K - 200K tokens | 5-15 sources | Competitive scan, single-segment market sizing |
| L3 (deep) | 1-3 days | 200K - 1M tokens | 15-50 sources | Strategic landscape, multi-segment market, regulatory |

Pick L1, L2, or L3 explicitly. "TBD" or "as needed" rejected per H05 of `quality_gate_intelligence`.

## Template
```markdown
# Research Brief: {{TOPIC}}
**Requested by**: {{NUCLEUS}} | **Date**: {{DATE}} | **Depth**: {{L1|L2|L3}}

## Question
{{RESEARCH_QUESTION}}

## Scope
- Geography: {{SCOPE_GEO}}
- Timeframe: {{SCOPE_TIME}}
- Competitors: {{COMPETITORS_LIST}}

## Constraints
- Sources preferred: {{SOURCE_TYPES}}
- Sources excluded: {{EXCLUDED}}
- Max sources: {{MAX_SOURCES}}
- Deadline: {{DEADLINE}}

## Brand Context
- Company: {{BRAND_NAME}}
- Market: {{BRAND_CATEGORY}}
- ICP: {{BRAND_ICP}}

## Expected Output
- Format: {{OUTPUT_TEMPLATE}}
- Language: {{LANGUAGE}}
```

## Complete Example
```markdown
# Research Brief: SaaS Pricing Models in Fintech
**Requested by**: N02_marketing | **Date**: 2026-04-01 | **Depth**: L2

## Question
What pricing strategies do fintech SaaS companies use for SMB customers, and how do they compare to our current model?

## Scope
- Geography: North America, UK
- Timeframe: 2022-2026 data
- Competitors: Stripe, Plaid, Dwolla, Mercury, Ramp

## Constraints
- Sources preferred: Company websites, SEC filings, industry reports
- Sources excluded: Social media speculation
- Max sources: 20
- Deadline: 2026-04-03

## Brand Context
- Company: PayFlow Pro
- Market: B2B payment processing
- ICP: 10-500 employee companies

## Expected Output
- Format: 3-page summary with pricing comparison table
- Language: English
```

## Usage Guidelines

| When to Use | When NOT to Use |
|-------------|-----------------|
| Multi-source research needed | Single Google search sufficient |
| Competitor intelligence required | Internal data analysis only |
| Market trend analysis | Quick fact checking |
| Strategic planning inputs | Routine operational questions |

## Example Requests

| Category | Good Example | Bad Example | Why |
|----------|-------------|-------------|-----|
| **Competitor Analysis** | "Analyze SaaS pricing models in fintech (2022-2026) for Series A companies targeting SMBs" | "Research competitors" | Specific scope vs vague |
| **Market Research** | "US market size for AI coding tools, enterprise segment, with 3-year growth projections" | "How big is the AI market?" | Defined geography, segment, timeframe |
| **Trend Analysis** | "Remote work adoption rates by industry (2020-2026) focusing on retention metrics" | "Research remote work trends" | Specific metrics and timeline |
| **Quick Facts** | Use Google directly | "Find the CEO of Stripe" | Too simple for research brief |

## Anti-Patterns

| Anti-Pattern | Why It Fails | Correction |
|-------------|--------------|------------|
| Vague questions ("Research competitors") | Generates 100x scope creep | Specify aspects, geography, timeframe up-front |
| Impossible scope ("All AI companies worldwide") | Cannot complete in any reasonable budget | Define segment, geo, timeframe |
| No deadlines | Research drifts indefinitely | Hard deadline + interim checkpoints |
| No source preferences | Returns Reddit-tier evidence | Specify minimum IC grade (A or B) |
| Missing brand context | Generic output requires re-work | Always include brand_config snapshot |
| Missing depth level | Cannot scope budget | L1 / L2 / L3 mandatory |

## IC Production Plan Adaptation

This template is a simplified version of the US Intelligence Community's Production Plan format. Key differences:

| IC Production Plan | N01 Research Brief |
|-------------------|-------------------|
| 14 sections incl. classification, source protection, distribution | 6 sections (Question, Scope, Constraints, Brand, Output, Depth) |
| Multi-stakeholder approval workflow | Single requestor + N01 lead |
| Compartmentalized handling | Plain markdown |

The compression is deliberate -- N01 produces commercial intelligence, not classified intel. Any nucleus can write a brief; only N01 can fulfill it.

## Sources

- US National Intelligence Council, "Analytic Standards" (ICD 203, 2007 + 2015 amendments) -- IC standard underlying H01-H10 of `quality_gate_intelligence`
- Heuer, Richards (1999), "Psychology of Intelligence Analysis" -- CIA Center for the Study of Intelligence
- N01 prompt: `prompt_template_research_brief.md` (paired template)

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_schema_research_brief]] | upstream | 0.38 |
| [[p12_wf_intelligence]] | downstream | 0.32 |
| [[bld_collaboration_research_pipeline]] | downstream | 0.30 |
| [[p03_sp_intelligence_nucleus]] | upstream | 0.29 |
| [[p10_out_market_snapshot]] | sibling | 0.29 |
