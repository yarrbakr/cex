---
id: p07_qg_commercial
kind: quality_gate
8f: F7_govern
pillar: P07
title: "N06 Quality Gate — Brand + Monetization (14 Checks)"
version: 4.0.0
created: 2026-03-30
updated: 2026-04-01
author: n06_commercial
domain: brand-identity-monetization
gate_count: 24
pass_threshold: 20
quality: null
updated: 2026-04-07
tags: [quality_gate, commercial, N06, brand, monetization]
tldr: "14-check quality gate for N06 dual-role: 8 brand checks (config, archetype, voice, positioning, naming, book, consistency, propagation) + 6 revenue checks (pricing, funnel, transformation, platform, LTV, compliance)."
keywords: [quality gate, brand checks, revenue checks, quality_gate, commercial, brand, monetization, brand_validate.py, brand_audit.py, brand_propagate.py]
density_score: 0.94
axioms:
  - "NEVER publish below 8.0 — quality gate is a hard stop, not a suggestion."
  - "ALWAYS run brand audit before monetization checks — brand informs revenue."
linked_artifacts:
  primary: p07_sr_commercial
  related: [p02_agent_commercial_nucleus, n06_schema_brand_audit, n06_schema_brand_book]
related:
  - p03_sp_commercial_nucleus
  - p03_sp_brand_nucleus
  - p02_agent_brand_nucleus
  - spec_n06_part2
  - p02_agent_commercial_nucleus
---

# N06 Quality Gate — Brand + Monetization

## Brand Checks (8)

| # | Gate | Threshold | Required | Description |
|---|------|-----------|----------|-------------|
| 1 | config_complete | 13 fields | ✅ | All 13 required brand_config.yaml fields filled with non-placeholder values |
| 2 | config_valid | schema pass | ✅ | `brand_validate.py` returns 0 errors |
| 3 | archetype_real | 1/12 Jungian | ✅ | BRAND_ARCHETYPE is exactly one of: creator, hero, sage, explorer, rebel, magician, lover, caregiver, jester, ruler, innocent, everyman |
| 4 | voice_5d | 5 dims scored | ✅ | All 5 voice dimensions (formality, enthusiasm, humor, warmth, authority) have integer scores 1-5 |
| 5 | voice_consistent | within tolerance | ✅ | Voice scores across channel outputs stay within ±1 of brand_config base values |
| 6 | positioning_unique | UVP ≠ competitor | ✅ | UVP statement does not duplicate any competitor's positioning |
| 7 | naming_screened | domain + trademark | ❌ | Brand name checked for domain availability and trademark conflicts |
| 8 | brand_book_18 | 18/32 blocks | ✅ | Minimum 18 of 32 brand book blocks completed |
| 9 | brand_book_32 | 32/32 blocks | ❌ | All 32 brand book blocks completed (gold standard) |
| 10 | consistency_score | >= 0.85 | ✅ | `brand_audit.py` overall score passes threshold |
| 11 | uniqueness_score | >= 8.0 | ✅ | Brand uniqueness vs. competitors rated 8.0+ |
| 12 | propagation_test | nuclei resolve | ✅ | All target nuclei can resolve their BRAND_* variables via `brand_propagate.py` |
| 13 | visual_contrast | WCAG 4.5:1 | ✅ | Color contrast ratios meet WCAG AA standard |
| 14 | transformation_arc | From/To/Through | ✅ | BRAND_TRANSFORMATION follows "From X to Y through Z" pattern |

## Pass Criteria

- **Required gates**: 12 of 14 (gates 7 and 9 are optional)
- **Minimum score**: 8.0 to publish
- **Gold standard**: All 14 gates pass = 9.5+

## Gate Execution

```bash
# Run all brand checks
python _tools/brand_validate.py           # Gates 1-2
python _tools/brand_audit.py --verbose    # Gates 3-6, 10-11, 13-14
python _tools/brand_propagate.py --dry-run # Gate 12
```

## Revenue Checks (supplementary, from original N06)

| # | Gate | Threshold | Description |
|---|------|-----------|-------------|
| R1 | pricing_rationale | present + numeric WHY | Every price has a WHY section with specific dollar comparison (e.g., "Below $300 psychological threshold; matches LangSmith Plus at $149/mo"). Generic "premium pricing" FAILS. |
| R2 | tier_structure | 2-4 tiers; >=25% adjacent uplift | At least 2 pricing tiers; adjacent tiers differ by >=25% in price AND distinct value metric. STARTER->PRO: $49->$149 = +204% (PASS). PRO->ENTERPRISE: $149->$500 = +236% (PASS). |
| R3 | transformation_arc | present + measurable | Course/product has clear before -> after with measurable delta (e.g., "92 hrs/mo manual -> 5 hrs/mo with CEX = $6,900/mo saved at $75/hr"). |
| R4 | platform_specified | named + fee disclosed | Deployment platform explicitly named with fee % (Hotmart 9.9% + R$1, Kiwify 4.99%, Stripe 2.9% + $0.30, MercadoPago 4.99%). |
| R5 | ltv_path | defined + numeric | Every offer has upsell/downsell path for LTV. Required: starting tier price + LTV target (e.g., FREE -> STARTER ($49) -> PRO ($149) -> ENTERPRISE ($500+); blended LTV target $2,900). |
| R6 | compliance_br | checked + listed | Brazilian market: BRL price stated, PIX discount % stated (default 5-10%), parcelamento limit (1-12x) stated, CONAR compliance flagged for course pages. |
| R7 | ltv_cac_ratio | >=3:1 | LTV / CAC must be >= 3.0. CEXAI blended target: $2,900 / $150 = 19.3:1. Below 3:1 BLOCKS publication. |
| R8 | payback_period | <12 months | Months to recover CAC. CEXAI STARTER target: $90 CAC / $49 MRR = 1.8 mo. Above 12 mo BLOCKS publication. |
| R9 | margin_floor | >=30% gross margin | Per-tier gross margin must be >=30%. STARTER: 82% margin, PRO: 74%, ENTERPRISE: 70%+. Below 30% BLOCKS publication. |
| R10 | conversion_target | named + % | Free-to-paid conversion target stated as %. CEXAI target: 8% (vs industry 2-5%). Missing % FAILS. |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p03_sp_commercial_nucleus]] | upstream | 0.35 |
| [[p03_sp_brand_nucleus]] | upstream | 0.34 |
| [[p02_agent_brand_nucleus]] | upstream | 0.33 |
| [[spec_n06_part2]] | upstream | 0.33 |
| [[p02_agent_commercial_nucleus]] | upstream | 0.32 |
