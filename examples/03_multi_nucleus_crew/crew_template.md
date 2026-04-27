---
id: ct_research_to_pricing
kind: crew_template
pillar: P12
title: "Research-to-Pricing Sequential Crew"
version: "1.0.0"
quality: 7.9
process: sequential
tags: [crew, research, pricing, multi-nucleus]
density_score: 1.0
updated: "2026-04-22"
related:
  - p12_ct_oss_onboarding.md
  - p12_ct_deep_research.md
  - bld_collaboration_research_pipeline
  - p12_ct_knowledge_synthesis.md
  - bld_collaboration_model_card
---

# Research-to-Pricing Crew

## Purpose

Three-role sequential crew that takes a domain topic, researches it,
documents the findings, and produces a pricing model.

## Roles

| # | Role | Nucleus | Kind | Goal |
|---|------|---------|------|------|
| 1 | Domain Researcher | N01 | knowledge_card | Research the target domain and produce structured findings |
| 2 | Knowledge Documenter | N04 | knowledge_card | Transform raw research into a polished knowledge card |
| 3 | Pricing Strategist | N06 | content_monetization | Create pricing tiers based on documented knowledge |

## Process

```
sequential:
  step_1: N01 researches domain -> produces research_brief.md
  step_2: N04 reads research_brief.md -> produces kc_domain.md
  step_3: N06 reads kc_domain.md -> produces pricing_model.md
```

## Handoff Protocol

Each role receives the previous role's artifact as context injection (F3 INJECT).
The crew layer augments each role's 8F pipeline with upstream output.

## Quality Gate

All 3 artifacts must score >= 8.0 individually. The crew-level gate
checks cross-reference consistency between the pricing model and the
research findings.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p12_ct_oss_onboarding.md]] | sibling | 0.29 |
| [[p12_ct_deep_research.md]] | sibling | 0.26 |
| [[bld_collaboration_research_pipeline]] | related | 0.25 |
| [[p12_ct_knowledge_synthesis.md]] | sibling | 0.23 |
| [[bld_collaboration_model_card]] | upstream | 0.23 |
