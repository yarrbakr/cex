---
id: funnel_diagnostic_tool
kind: tool_card
8f: F5_call
pillar: P11
title: "Funnel Diagnostic Tool — Leak Detection & Fix Prioritization"
nucleus: N06
version: 1.0.0
created: 2026-04-07
author: n06_commercial
domain: funnel_optimization
quality: null
tags: [tool, funnel, diagnostic, conversion, N06, optimization]
tldr: "Input funnel metrics → identify biggest leak → recommend fix → estimate ROI of fix. Prevents optimizing the wrong stage."
keywords: [funnel diagnostic tool, leak detection, fix prioritization, input funnel metrics, identify biggest leak, recommend fix, estimate roi of fix, tool, funnel, diagnostic]
density_score: 0.88
related:
  - p08_pat_funnel_architecture
  - n06_funnel_cex_product
  - p10_lr_e2e_eval_builder
  - kc_canary_config
  - kc_influencer_directory_global
---

# Funnel Diagnostic Tool

## Purpose

Most teams optimize the wrong funnel stage. They pour money into ads (ATTRACT) when the real leak is checkout friction (CONVERT). This tool takes stage-level metrics, identifies the highest-ROI fix, and recommends the action.

**ROI**: Fixing a 5% checkout abandonment → +$X/mo. Running more ads into the same broken checkout → -$Y/mo wasted. The diagnostic costs 10 minutes. The wrong optimization costs months.

---

## Input: Funnel Metrics

```yaml
funnel_input:
  attract:
    monthly_visitors: 0
    qualified_pct: 0.0      # % of visitors that match ICP
    cost_per_visitor: 0.00   # if paid channels
    
  engage:
    page_views: 0            # landing page views
    signups: 0               # email, trial, or account
    signup_rate: 0.0         # auto-calculated
    
  convert:
    trials_or_leads: 0
    paying_customers: 0
    conversion_rate: 0.0     # auto-calculated
    avg_deal_value: 0.00
    
  retain:
    active_customers: 0
    churned_this_period: 0
    churn_rate: 0.0          # auto-calculated
    
  expand:
    upgrades: 0
    nrr: 0.0                # net revenue retention
```

---

## Diagnostic Logic

### Stage Benchmarks

| Stage | Metric | Poor | Average | Good | Excellent |
|-------|--------|------|---------|------|-----------|
| ATTRACT | Qualified % | < 20% | 20-40% | 40-60% | > 60% |
| ENGAGE | Signup rate | < 3% | 3-8% | 8-15% | > 15% |
| CONVERT | Trial→Paid | < 2% | 2-5% | 5-10% | > 10% |
| RETAIN | Monthly churn | > 8% | 5-8% | 3-5% | < 3% |
| EXPAND | NRR | < 90% | 90-100% | 100-120% | > 120% |

### Leak Detection Algorithm

```
FOR each stage:
  gap = benchmark_good - actual_value
  revenue_impact = gap × downstream_volume × avg_deal_value
  fix_effort = estimated_hours × hourly_rate

SORT stages by (revenue_impact / fix_effort) DESC
RETURN top_leak = stage with highest ROI-to-fix ratio
```

### Priority Matrix

| Leak Location | Revenue Impact | Fix Effort | Priority |
|--------------|---------------|-----------|----------|
| CONVERT (checkout) | Very High | Low-Medium | 🔴 Fix first |
| RETAIN (churn) | High | Medium | 🔴 Fix second |
| ENGAGE (signup) | Medium-High | Medium | 🟡 Fix third |
| EXPAND (upsell) | Medium | Low | 🟡 Quick win |
| ATTRACT (traffic) | Varies | High ($$$) | 🟢 Fix last |

**Rule**: Never pour more traffic (ATTRACT) until CONVERT and RETAIN are healthy. It's pouring water into a leaky bucket.

---

## Output: Diagnostic Report

```markdown
# Funnel Diagnostic Report — [Product] — [Date]

## Summary
- **Biggest Leak**: [STAGE] — [metric] is [value] vs benchmark [target]
- **Revenue at Stake**: $[amount]/month if fixed to benchmark
- **Recommended Fix**: [specific action]
- **Estimated ROI**: [X]:1 over [N] months

## Stage-by-Stage Analysis

### ATTRACT ✅/⚠️/🔴
- Traffic: [N] visitors/month
- Qualified: [X]%
- Assessment: [healthy | needs work | critical]
- Action: [none | specific recommendation]

### ENGAGE ✅/⚠️/🔴
[...]

### CONVERT ✅/⚠️/🔴
[...]

### RETAIN ✅/⚠️/🔴
[...]

### EXPAND ✅/⚠️/🔴
[...]

## Fix Priority Queue
1. [Stage] — [action] — est. impact $[X]/mo — effort [N] hours
2. [Stage] — [action] — est. impact $[X]/mo — effort [N] hours
3. [Stage] — [action] — est. impact $[X]/mo — effort [N] hours
```

---

## Common Fixes by Stage

### ATTRACT Fixes
| Problem | Fix | Cost | Expected Impact | Annualized $ at 100K MRR |
|---------|-----|------|----------------|-------------------------:|
| Low traffic | Content marketing (SEO) | $5K-10K | +50-200% traffic in 3-6 months | $300K-1.2M new ARR |
| Low traffic (urgent) | Paid ads | $5K-50K/mo | +immediate; stops when budget stops | +1:1 to +3:1 ROAS |
| Unqualified traffic | Refine targeting | $500-2K | +20-40% qualified rate | +$120K-240K ARR |

### ENGAGE Fixes
| Problem | Fix | Cost | Expected Impact | Annualized $ at 5K monthly visitors |
|---------|-----|------|----------------|------------------------------------:|
| Low signup rate | Rewrite value prop | $500-2K | +30-100% signup | +$45K-150K ARR (assuming 5% paid conv) |
| Low signup rate | Add social proof | $200 | +10-30% signup | +$15K-45K ARR |
| Low signup rate | Reduce form fields | $100 | +10-25% signup | +$15K-37.5K ARR |
| High bounce rate | Improve page speed | $1K | +5-15% engagement | +$7.5K-22.5K ARR |

### CONVERT Fixes
| Problem | Fix | Cost | Expected Impact | Annualized $ at 100 trials/mo |
|---------|-----|------|----------------|------------------------------:|
| Low trial->paid | Fix onboarding | $2K-5K | +20-50% conversion | +$11.7K-29.4K ARR (at $49 STARTER) |
| Cart abandonment | Simplify checkout | $500-1.5K | +10-30% conversion | +$5.9K-17.6K ARR |
| Cart abandonment | Add payment options (PIX) | $500 | +15% conversion (BR only) | +$8.8K ARR |
| Price objection | Add social proof/ROI calc | $1K | +10-20% conversion | +$5.9K-11.8K ARR |

### RETAIN Fixes
| Problem | Fix | Cost | Expected Impact | Annualized $ at 1,000 customers, $100 MRR |
|---------|-----|------|----------------|------------------------------------------:|
| High early churn | Improve first 7 days | $3K-8K | -30-50% churn (8% -> 4-5.6%) | $360K-540K ARR preserved |
| Feature churn | Build requested features | $20K-50K | -20-40% churn | $240K-480K ARR preserved |
| Price churn | Introduce annual lock-in (20% off) | $500 | -15-25% churn (annual cohort) | $180K-300K ARR preserved |
| Silent churn | Add engagement emails | $500 | -10-20% churn | $120K-240K ARR preserved |

### EXPAND Fixes
| Problem | Fix | Cost | Expected Impact | Annualized $ at 500 paid customers |
|---------|-----|------|----------------|----------------------------------:|
| No upsells | Create premium tier | $5K-10K | +10-30% ARPU | +$60K-180K ARR |
| No referrals | Add referral program (1mo free per ref) | $2K | +5-15% new customers (K-factor 0.10-0.30) | +$30K-90K ARR |
| Flat NRR | Usage-based pricing component | $3K-8K | +10-25% NRR | +$60K-150K ARR |

## Decision Calculator (Strategic Greed)

Compute fix priority using ROI:fix_effort ratio:

```python
def fix_roi(stage_revenue_at_risk, fix_cost_usd, time_to_implement_weeks):
    annual_value = stage_revenue_at_risk * 12  # convert MRR -> ARR
    return annual_value / (fix_cost_usd * (1 + time_to_implement_weeks / 4))

# Example
checkout_fix_roi = fix_roi(
    stage_revenue_at_risk = 5_000,    # $5K/mo MRR at risk
    fix_cost_usd = 1_500,              # $1,500 fix
    time_to_implement_weeks = 1
)
# = 60_000 / (1_500 * 1.25) = 32x ROI
```

| ROI band | Action |
|---------|--------|
| >20x | Fix immediately (within 2 weeks) |
| 10-20x | Fix this quarter |
| 5-10x | Schedule next quarter |
| 2-5x | Backlog -- fix when capacity allows |
| <2x | Do not fix -- find higher-ROI work |

---

## Integration

| CEX Component | Role |
|---------------|------|
| `pattern_funnel_architecture.md` | Defines funnel stages (reference) |
| `pricing_optimization_memory.md` | Stores diagnostic results over time |
| Stripe MCP | Pulls conversion + churn data |
| N02 Marketing | Executes ATTRACT + ENGAGE fixes |
| N05 Operations | Executes RETAIN technical fixes |
| N03 Engineering | Builds checkout/UX improvements |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p08_pat_funnel_architecture]] | upstream | 0.44 |
| [[n06_funnel_cex_product]] | related | 0.22 |
| [[p10_lr_e2e_eval_builder]] | upstream | 0.18 |
| [[kc_canary_config]] | upstream | 0.18 |
| [[kc_influencer_directory_global]] | upstream | 0.17 |
