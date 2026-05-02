---
id: pricing_optimization_memory
kind: memory_summary
8f: F3_inject
pillar: P10
title: "Pricing Optimization Memory — N06 Commercial"
nucleus: N06
version: 1.0.0
created: 2026-04-07
author: n06_commercial
domain: pricing_experiments
quality: 9.0
tags: [memory, pricing, optimization, A/B, conversion, N06]
tldr: "Tracks pricing experiments, tier performance, and conversion data to drive data-backed pricing decisions."
scope: pricing_performance_learning
keywords: [pricing optimization memory, tracks pricing experiments, tier performance, memory, pricing, optimization, conversion, purpose

pricing, pricing experiment template, active pricing models]
density_score: 1.0
related:
  - p08_pat_pricing_framework
  - n00_pricing_page_manifest
  - p01_kc_brand_monetization_models
  - regression_check_n06
  - kc_pricing_strategy
---

# Pricing Optimization Memory

## Purpose

Pricing is the single highest-leverage commercial lever. A 1% price optimization outperforms a 1% traffic increase every time. This memory tracks what we've tried, what worked, and what the data says.

---

## Pricing Experiment Template

```yaml
experiment_id: "PX-YYYY-MM-DD-NNN"
date: "2026-MM-DD"
product: "product_name"
hypothesis: "What we expected"
variant_a: "control — current pricing"
variant_b: "test — proposed pricing"
metric: "conversion_rate | revenue_per_visitor | ARPU"
duration_days: 14
sample_size: 0
result:
  variant_a_value: 0.0
  variant_b_value: 0.0
  lift_pct: 0.0
  confidence: 0.0  # p-value or Bayesian credible interval
  winner: "a | b | inconclusive"
decision: "keep_a | adopt_b | extend_test | redesign"
learnings: "What we learned"
```

---

## Active Pricing Models

### CEXAI Core SaaS (live 2026-04)
```yaml
product: "cexai_core"
model: "freemium + subscription tiers"
tiers:
  - name: "FREE"
    price: 0
    features: ["10 builds/month", "N04 only", "1 seat"]
    target: "trial users / OSS consumers"
    conversion_to_paid: 0.08         # 8% (target: 8% vs industry 2-5%)
    monthly_active_target: 70000     # M12
  - name: "STARTER"
    price: 49                        # $49/month, $470/yr (20% off)
    features: ["100 builds/month", "N01/N02/N04/N06", "1 seat"]
    target: "solo consultants, freelancers"
    conversion_to_next: 0.30         # 30% upgrade to PRO
    monthly_churn_rate: 0.06         # 6% MoM (target <8%)
    ltv_target_usd: 816              # $49 / 0.06 = $816
  - name: "PRO"
    price: 149                       # $149/month, $1,430/yr
    features: ["Unlimited builds", "All N01-N06", "5 seats", "API 60 RPM"]
    target: "marketing teams 3-5 people"
    conversion_to_next: 0.15         # 15% upgrade to ENTERPRISE
    monthly_churn_rate: 0.04         # 4% MoM
    ltv_target_usd: 3725             # $149 / 0.04 = $3,725
  - name: "ENTERPRISE"
    price: 500                       # $500+ floor (custom)
    avg_contract_value: 24000        # $2,000/mo x 12mo expected
    features: ["All N01-N07", "Unlimited seats", "SSO", "SLA 99.9%"]
    target: "Fortune 500 marketing depts, agencies"
    monthly_churn_rate: 0.015        # 1.5% MoM (sticky)
    ltv_target_usd: 133333           # $2,000 / 0.015 = $133,333
last_updated: "2026-04-28"
```

### Content Factory (live 2026-04)
```yaml
product: "content_factory"
model: "credit-based + subscription"
tiers:
  - name: "Tripwire eBook"
    price: 19                        # R$19 BRL (~$3.80 USD)
    target: "first-time buyer"
    margin_pct: 51                   # R$10.20 profit on R$19 sale
  - name: "Core Content Pack"
    price: 147                       # R$147 BRL (~$29.40 USD)
    target: "active prospects"
    conversion_from_tripwire: 0.30   # 30% buy core after tripwire
    value_delivered: 8100            # R$8,100 at freelancer rates
  - name: "Creator Subscription"
    price: 147                       # R$147/mo
    target: "habit-formed buyers"
    monthly_churn: 0.06
  - name: "Pro Subscription"
    price: 497                       # R$497/mo
    target: "agencies, multi-brand"
    monthly_churn: 0.04
last_updated: "2026-04-28"
```

---

## Pricing Insights Log

### Insight Template
```yaml
insight_id: "PI-NNN"
date: "2026-MM-DD"
source: "experiment | competitor_analysis | user_feedback | market_research"
insight: "What we learned"
confidence: "high | medium | low"
actionable: true | false
action_taken: "What we did about it (if any)"
```

---

## Competitor Pricing Benchmarks

| Competitor | Model | Free Tier | Pro Price | Enterprise | Source | Date |
|-----------|-------|-----------|-----------|-----------|--------|------|
| LangChain/LangSmith | OSS + SaaS | OSS core | $39-149/mo | Custom ($1K-10K+/mo) | langchain.com/pricing | 2026-04-15 |
| CrewAI Enterprise | Multi-agent OSS | OSS core | (no public mid-tier) | Custom | crewai.com | 2026-04-15 |
| Jasper AI | Content SaaS | None | $49/mo (Creator) | $125/mo (Teams) | jasper.ai | 2026-04-15 |
| OpenAI API | Pay-per-token | $5 free credit | usage | usage | openai.com/api | 2026-04-15 |
| Anthropic API | Pay-per-token | $5 free credit | usage | usage | anthropic.com | 2026-04-15 |
| PromptLayer | Freemium | Free | $50/mo | Custom | promptlayer.com | 2026-04-15 |
| Make.com (Integromat) | Operations-based | 1000 ops free | $9/$16/$29/mo | Custom | make.com | 2026-04-15 |
| Zapier | Tasks-based | 100 tasks free | $19.99-$73.50/mo | $103.50+/mo | zapier.com | 2026-04-15 |
| **CEXAI** | OSS + SaaS | Full repo (MIT) + 10 builds/mo | $49/$149/mo | $500+ floor | github.com/cex | 2026-04-28 |

_Last update: 2026-04-28. Refresh quarterly via `fetch` MCP + manual research._

---

## Pricing Principles (Earned Through Experience)

1. **Price on value, not cost** — what does it save/earn the customer?
2. **Anchor high** — the enterprise tier makes pro look reasonable
3. **Free must convert** — if free doesn't feed paid, kill it
4. **Annual discount = cash flow** — offer 20% annual discount to lock revenue
5. **Price increases are easier than you think** — existing customers tolerate 10-15% if value grew

---

## Metrics Dashboard

| Metric | Current (M01) | Target (M12) | Gap | Trend |
|--------|--------------:|-------------:|----:|-------|
| ARPU (paid users blended) | $80 | $116 | -$36 | improving |
| Conversion (free->paid) | 5.0% | 8.0% | -3.0pp | improving |
| Churn (monthly, blended) | 7.0% | 4.0% | +3.0pp | declining (good) |
| LTV (blended) | $1,143 | $2,900 | -$1,757 | improving |
| CAC (blended) | $90 | $150 | +$60 | rising (acceptable) |
| LTV/CAC ratio | 12.7 | 19.3 | +6.6 | strong (target >=3.0) |
| Payback period (months) | 1.1 | 1.3 | flat | flat (target <12mo) |
| Net Revenue Retention | 98% | 115% | +17pp | trending up |
| Annual share of paid | 20% | 45% | +25pp | improving |

_Last update: 2026-04-28 -- refresh monthly via cex_score.py + Stripe export._

### Pricing Experiments Logged

| ID | Date | Hypothesis | Variant A | Variant B | Result | Lift | Decision |
|----|------|------------|-----------|-----------|--------|------|----------|
| PX-2026-04-001 | 2026-04-12 | Annual default checkout | Monthly default | Annual default | 32% annual share | +12pp | Adopt B |
| PX-2026-04-002 | 2026-04-19 | STARTER price ceiling | $49 | $59 | $49 wins on signups -8% | -3.5% net rev | Keep $49 |
| PX-2026-04-003 | 2026-04-26 | "Most popular" badge on PRO | No badge | Badge on PRO | +18% PRO selection | +18pp | Adopt B |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p08_pat_pricing_framework]] | upstream | 0.49 |
| [[n00_pricing_page_manifest]] | upstream | 0.34 |
| [[p01_kc_brand_monetization_models]] | upstream | 0.32 |
| [[regression_check_n06]] | upstream | 0.29 |
| [[kc_pricing_strategy]] | upstream | 0.28 |
