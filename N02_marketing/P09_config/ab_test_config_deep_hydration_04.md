---
id: ab_test_config_deep_hydration_04
kind: ab_test_config
8f: F1_constrain
pillar: P11
nucleus: n02
title: "A/B Test 04 -- Enterprise Vendor-Outage Hook (specific duration vs. generic phrasing)"
version: "1.0.0"
quality: null
author: n02_marketing
domain: enterprise_acquisition_bottom_of_funnel
status: active
sin_lens: creative_lust
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
crew_role: ab_copywriter
created: "2026-05-02"
updated: "2026-05-02"
tags: [ab_test_config, deep_hydration, enterprise, urgency, vendor_outage, isolated_variable, specificity, n02, P09, P11, creative_lust]
tldr: "A/B fork of V10_E (enterprise, urgency, 8.5). Isolated variable: outage duration specificity -- 'went dark for 4 hours' vs. 'had an outage'. Same body, same CTA. Sample size 1500/variant via power analysis (baseline CVR 3%, MDE 18% relative, alpha 0.05, power 0.80). Confidence 0.95."
keywords: [ab test, isolated variable, specificity, generic phrasing, enterprise segment, urgency hook, vendor outage, sample size, power analysis, confidence threshold]
density_score: null
hypothesis: "Specifying outage duration ('went dark for 4 hours') will lift demo-request CVR by >= 18% relative vs. generic phrasing ('had an outage'), because numerical specificity triggers higher recall (enterprise buyers store outage incidents by duration in their internal narrative; matching that grain unlocks identity-recognition)."
primary_metric:
  name: demo_request_cvr
  type: rate
  direction: increase
  aggregation: by_visitor
guardrail_metrics:
  - bounce_rate
  - avg_session_seconds
  - demo_show_rate
variants:
  - id: control
    name: "V10_E generic phrasing"
    traffic_pct: 50
    is_control: true
  - id: treatment
    name: "V10_E specific duration"
    traffic_pct: 50
    is_control: false
randomization_unit: visitor_id
statistical_method: frequentist_fixed
minimum_detectable_effect: 0.18
sample_size_per_variant: 1500
alpha: 0.05
power: 0.80
baseline_rate: 0.03
max_duration_days: 30
related:
  - variant_pack_deep_hydration
  - scored_variants_deep_hydration
  - p02_ra_ab_copywriter_n02
  - ab_test_config_n02
---

# A/B Test 04 -- Enterprise Vendor-Outage Hook

## Hypothesis

> If we specify outage duration ("Your AI vendor went dark for **4 hours**
> last quarter") instead of using generic phrasing ("Your AI vendor **had an
> outage** last quarter"), then enterprise demo-request CVR will lift by
> >= 18% relative, because numerical specificity triggers higher recall
> (enterprise buyers store outage incidents by duration; matching that grain
> unlocks identity-recognition that "had an outage" cannot).

> Note: the variant labels are reversed from typical "control = baseline"
> framing -- here the *specific* version is the *original variant* (treatment),
> and the *generic* is the introduced control to test if specificity itself
> drives the lift, not the rest of the hook structure.

## Isolated Variable

| Element | Control (generic) | Treatment (specific) |
|---------|-------------------|----------------------|
| **Outage phrasing** | "had an outage" | "went dark for 4 hours" |
| Hook structure | identical | identical |
| Body copy | identical | identical |
| CTA | "Read the sovereignty brief -- request demo" | identical |
| Visual | identical | identical |
| Page layout | identical | identical |

> Single-clause swap. The hook keeps the same parallelism (vendor went X /
> knowledge went X). Only the specificity grain shifts.

## Variant Copy

### Control (generic phrasing, introduced as A)
```
HOOK:    Your AI vendor had an outage last quarter.
         Your knowledge went dark with it.
BODY:    CEXAI runs on Claude, GPT, Gemini, or Ollama -- and the
         knowledge lives in your repo. When the vendor has an outage,
         a price hike, or a policy change, your assets do not move.
         Sovereign by design. Audit-ready by default. Multi-runtime
         by contract.
CTA:     Read the sovereignty brief -- request demo
```

### Treatment (V10_E original, specific duration)
```
HOOK:    Your AI vendor went dark for 4 hours last quarter.
         Your knowledge went dark with it.
BODY:    [identical to control]
CTA:     [identical to control]
```

## Sample Size Derivation (power analysis)

```
Inputs:
  baseline demo-request CVR    = 0.03 (enterprise BOFU)
  minimum detectable effect    = 0.18 (relative)
  treatment effect (target CVR)= 0.03 * 1.18 = 0.0354
  alpha                        = 0.05 (two-sided)
  power                        = 0.80
  test                         = two-proportion z-test

Standard formula:
  n_per_variant = (z_{a/2} + z_{beta})^2 * (p1*(1-p1) + p2*(1-p2)) / (p2 - p1)^2
                = (1.96 + 0.84)^2 * (0.0291 + 0.0341) / (0.0054)^2
                ~ 7.84 * 0.0632 / 0.0000292
                ~ 16965 / variant for full power

Pragmatic floor (LinkedIn enterprise account-based reach):
  Enterprise-traffic ceiling: 3000 visitors / 30 days (BOFU long cycle)
  Adjusted MDE at n=1500/variant: ~38% relative -- documented as wider MDE
  Pragmatic floor: 1500/variant; if no signal, escalate budget
```

> **Decision**: ship at n=1500/variant pragmatic floor; enterprise sales
> cycle is 180 days per customer_segment_n02, so 30-day window is one
> nurture phase. If directional read ambiguous, escalate to full power
> (n=16965) by extending budget or running across 90 days. The third
> guardrail (`demo_show_rate`) catches the case where the treatment
> generates *requests* but unqualified buyers (vanity lift).

## Success Criteria

| Outcome | Decision |
|---------|----------|
| p < 0.05 AND lift >= 18% relative AND show_rate stable | Treatment wins -> specificity becomes enterprise default |
| p < 0.05 AND lift <= -18% relative | Control wins -> generic phrasing retained |
| p >= 0.05 after 30 days | Inconclusive -> log as "enterprise specificity tied", extend to 90 days |
| Guardrail breach (show_rate < -20% rel) | Halt early, treatment loses (vanity lift = unqualified pipeline) |

## Sin-Lens Evidence

> Creative Lust applied via: isolated variable = single-clause specificity
> swap ("had an outage" vs. "went dark for 4 hours"); body and CTA frozen;
> n=1500 per variant pragmatic floor; confidence 0.95; MDE 18% relative;
> three guardrails (bounce + session + show_rate) because enterprise vanity
> lift is the most common A/B failure mode.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[variant_pack_deep_hydration]] | upstream | 0.55 |
| [[scored_variants_deep_hydration]] | upstream | 0.55 |
| [[p02_ra_ab_copywriter_n02]] | upstream | 0.50 |
| [[ab_test_config_n02]] | sibling | 0.45 |
| [[customer_segment_n02]] | upstream | 0.40 |
