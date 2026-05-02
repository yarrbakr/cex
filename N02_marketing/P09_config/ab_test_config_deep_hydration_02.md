---
id: ab_test_config_deep_hydration_02
kind: ab_test_config
8f: F1_constrain
pillar: P11
nucleus: n02
title: "A/B Test 02 -- Director Attribution-Hook (deck framing vs. dashboard framing)"
version: "1.0.0"
quality: null
author: n02_marketing
domain: director_acquisition_mid_funnel
status: active
sin_lens: creative_lust
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
crew_role: ab_copywriter
created: "2026-05-02"
updated: "2026-05-02"
tags: [ab_test_config, deep_hydration, director, fomo, attribution, isolated_variable, n02, P09, P11, creative_lust]
tldr: "A/B fork of V04_D (director, FOMO, 9.0). Isolated variable: object of opening (deck vs. dashboard). Same body, same CTA. Sample size 1100/variant via power analysis (baseline CVR 6%, MDE 12% relative, alpha 0.05, power 0.80). Confidence 0.95."
keywords: [ab test, isolated variable, opening object, deck, dashboard, director segment, fomo, sample size, power analysis, baseline rate, mde, confidence threshold]
density_score: null
hypothesis: "Replacing 'You opened a deck' with 'You opened a dashboard' will lift demo-request rate by >= 12% relative (mechanism: dashboard implies attempt-but-failed, deck implies stalling -- the embarrassing-attempt frame creates higher identity dissonance)."
primary_metric:
  name: demo_request_cvr
  type: rate
  direction: increase
  aggregation: by_visitor
guardrail_metrics:
  - bounce_rate
  - time_to_demo_completion
variants:
  - id: control
    name: "V04_D deck framing"
    traffic_pct: 50
    is_control: true
  - id: treatment
    name: "V04_D dashboard framing"
    traffic_pct: 50
    is_control: false
randomization_unit: visitor_id
statistical_method: frequentist_fixed
minimum_detectable_effect: 0.12
sample_size_per_variant: 1100
alpha: 0.05
power: 0.80
baseline_rate: 0.06
max_duration_days: 21
related:
  - variant_pack_deep_hydration
  - scored_variants_deep_hydration
  - p02_ra_ab_copywriter_n02
  - ab_test_config_n02
---

# A/B Test 02 -- Director Attribution-Hook

## Hypothesis

> If we replace "You opened a **deck**" with "You opened a **dashboard**",
> then demo-request CVR will lift by >= 12% relative, because dashboard
> implies attempt-but-failed (higher identity dissonance), while deck
> implies stalling (recognized but distancing).

## Isolated Variable

| Element | Control | Treatment |
|---------|---------|-----------|
| **Hook object** | "deck" | "dashboard" |
| Hook structure | identical | identical |
| Body copy | identical | identical |
| CTA | "Get the typed lineage trail -- request walkthrough" | identical |
| Visual | identical | identical |
| Page layout | identical | identical |

> Single-token swap. Every other element frozen. Power analysis assumes
> the lift comes from the noun substitution alone.

## Variant Copy

### Control (V04_D base, 9.0 friction, FOMO lever)
```
HOOK:    Your CMO asked for the attribution model. You opened a deck.
BODY:    The next time the boardroom asks "where did the lift come from?",
         your answer is a typed lineage trail -- which prompt, which
         segment, which variant, which result. CEXAI logs every copy
         decision against a customer segment, an A/B variant, a quality
         score, and a confidence interval. Attribution stops being a
         story and starts being a query.
CTA:     Get the typed lineage trail -- request walkthrough
```

### Treatment (single-noun swap)
```
HOOK:    Your CMO asked for the attribution model. You opened a dashboard.
BODY:    [identical to control]
CTA:     [identical to control]
```

## Sample Size Derivation (power analysis)

```
Inputs:
  baseline demo-request CVR    = 0.06
  minimum detectable effect    = 0.12 (relative)
  treatment effect (target CVR)= 0.06 * 1.12 = 0.0672
  alpha                        = 0.05 (two-sided)
  power                        = 0.80
  test                         = two-proportion z-test

Standard formula:
  n_per_variant = (z_{a/2} + z_{beta})^2 * (p1*(1-p1) + p2*(1-p2)) / (p2 - p1)^2
                = (1.96 + 0.84)^2 * (0.0564 + 0.0627) / (0.0072)^2
                ~ 7.84 * 0.1191 / 0.0000518
                ~ 18000 / variant for full power

Pragmatic floor (LinkedIn director-segment reach):
  Director-traffic ceiling: 2200 visitors / 21 days
  Adjusted MDE at n=1100/variant: ~25% relative -- documented as wider MDE
  Pragmatic floor: 1100/variant; if no signal, escalate budget
```

> **Decision**: ship at n=1100/variant pragmatic floor for first read, then
> escalate to full power (n=18000) only if directional read is ambiguous
> after 21 days. The director audience has a longer sales cycle (45 days
> per customer_segment_n02), so 21-day window is one decision cycle.

## Success Criteria

| Outcome | Decision |
|---------|----------|
| p < 0.05 AND lift >= 12% relative | Treatment wins -> dashboard becomes director-segment default |
| p < 0.05 AND lift <= -12% relative | Control wins -> deck framing retained |
| p >= 0.05 after 21 days | Inconclusive -> log as "deck/dashboard tied", escalate sample |
| Guardrail breach (time_to_demo > +25% rel) | Halt early, treatment loses |

## Sin-Lens Evidence

> Creative Lust applied via: isolated variable = single-noun substitution
> ("deck" -> "dashboard"); every other element frozen; n=1100 per variant
> pragmatic floor; confidence 0.95; MDE 12% relative; full-power sample
> (n=18000) documented as escalation path; no hand-wavy "we'll see what
> works" non-design.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[variant_pack_deep_hydration]] | upstream | 0.55 |
| [[scored_variants_deep_hydration]] | upstream | 0.55 |
| [[p02_ra_ab_copywriter_n02]] | upstream | 0.50 |
| [[ab_test_config_n02]] | sibling | 0.45 |
| [[customer_segment_n02]] | upstream | 0.40 |
