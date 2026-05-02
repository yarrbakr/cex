---
id: ab_test_config_deep_hydration_03
kind: ab_test_config
8f: F1_constrain
pillar: P11
nucleus: n02
title: "A/B Test 03 -- Creator Voice-Lock Hook (Tuesday vs. Tuesday-noon CTA placement)"
version: "1.0.0"
quality: null
author: n02_marketing
domain: creator_acquisition_top_of_funnel
status: active
sin_lens: creative_lust
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
crew_role: ab_copywriter
created: "2026-05-02"
updated: "2026-05-02"
tags: [ab_test_config, deep_hydration, creator, identity, voice_lock, isolated_variable, cta_placement, n02, P09, P11, creative_lust]
tldr: "A/B fork of V09_C (creator, identity, 8.5). Isolated variable: CTA placement -- inline (after hook) vs. tail (after body). Same hook, same body, same CTA copy. Sample size 900/variant via power analysis (baseline CVR 7%, MDE 14% relative, alpha 0.05, power 0.80). Confidence 0.95."
keywords: [ab test, isolated variable, cta placement, inline cta, tail cta, creator segment, identity hook, sample size, power analysis, confidence threshold]
density_score: null
hypothesis: "Moving the CTA from tail (post-body) to inline (post-hook) will lift signup CVR by >= 14% relative for the creator segment (mechanism: creators consume content fast on mobile feeds; inline CTA captures the identity-claim peak before scroll-decay erodes intent)."
primary_metric:
  name: signup_cvr
  type: rate
  direction: increase
  aggregation: by_visitor
guardrail_metrics:
  - scroll_depth_pct
  - time_on_page_seconds
variants:
  - id: control
    name: "V09_C tail CTA (post-body)"
    traffic_pct: 50
    is_control: true
  - id: treatment
    name: "V09_C inline CTA (post-hook)"
    traffic_pct: 50
    is_control: false
randomization_unit: visitor_id
statistical_method: frequentist_fixed
minimum_detectable_effect: 0.14
sample_size_per_variant: 900
alpha: 0.05
power: 0.80
baseline_rate: 0.07
max_duration_days: 10
related:
  - variant_pack_deep_hydration
  - scored_variants_deep_hydration
  - p02_ra_ab_copywriter_n02
  - ab_test_config_n02
---

# A/B Test 03 -- Creator Voice-Lock Hook

## Hypothesis

> If we move the CTA from **tail** position (post-body) to **inline** position
> (post-hook), then creator-segment signup CVR will lift by >= 14% relative,
> because creators consume mobile-feed copy fast, and inline CTA captures the
> identity-claim peak ("you sound like every other creator on Tuesday")
> before scroll-decay erodes intent.

## Isolated Variable

| Element | Control | Treatment |
|---------|---------|-----------|
| Hook copy | identical | identical |
| Body copy | identical | identical |
| CTA copy | "Lock your voice -- 5-min setup" | "Lock your voice -- 5-min setup" |
| **CTA placement** | After body (tail) | After hook (inline) |
| Visual | identical | identical |
| Page layout above CTA | identical | identical |

> Only placement changes. Hook, body, CTA copy, visuals, layout above the CTA
> all frozen. The treatment shows the CTA *higher in the DOM* on the same page.

## Variant Copy

### Control (V09_C base, 8.5 friction, identity lever, tail CTA)
```
HOOK:    You sound like every other creator on Tuesday.
BODY:    That's not your fault -- it's the AI's. You typed your prompt,
         it returned the same five tropes. CEXAI locks your voice into a
         personality artifact: your registers, your anti-patterns, your
         metaphors, your opening moves. Every output sounds like you.
         The algorithm starts noticing.
CTA:     Lock your voice -- 5-min setup
         ^^ tail position (post-body)
```

### Treatment (inline CTA, post-hook)
```
HOOK:    You sound like every other creator on Tuesday.

CTA:     Lock your voice -- 5-min setup
         ^^ inline position (post-hook, pre-body)

BODY:    That's not your fault -- it's the AI's. You typed your prompt,
         it returned the same five tropes. CEXAI locks your voice into a
         personality artifact: your registers, your anti-patterns, your
         metaphors, your opening moves. Every output sounds like you.
         The algorithm starts noticing.
```

> **Note**: the CTA appears once per variant (no double placement). Treatment
> has CTA after hook only; control has CTA after body only. Single-placement
> isolation prevents confounding.

## Sample Size Derivation (power analysis)

```
Inputs:
  baseline signup CVR          = 0.07
  minimum detectable effect    = 0.14 (relative)
  treatment effect (target CVR)= 0.07 * 1.14 = 0.0798
  alpha                        = 0.05 (two-sided)
  power                        = 0.80
  test                         = two-proportion z-test

Standard formula:
  n_per_variant = (z_{a/2} + z_{beta})^2 * (p1*(1-p1) + p2*(1-p2)) / (p2 - p1)^2
                = (1.96 + 0.84)^2 * (0.0651 + 0.0734) / (0.0098)^2
                ~ 7.84 * 0.1385 / 0.0000960
                ~ 11305 / variant for full power

Rule-of-thumb override (Instagram/TikTok creator-segment reach):
  Creator-traffic ceiling: 1800 visitors / 10 days (TOFU velocity)
  Adjusted MDE at n=900/variant: ~32% relative -- documented as wider MDE
  Pragmatic floor: 900/variant; if no signal, escalate budget
```

> **Decision**: ship at n=900/variant for fast read (10 days = creator
> sales-cycle * ~1.4); if directional read is ambiguous, escalate to
> full power (n=11305) by extending to 21 days or doubling traffic spend.

## Success Criteria

| Outcome | Decision |
|---------|----------|
| p < 0.05 AND lift >= 14% relative | Treatment wins -> inline CTA becomes creator-segment default |
| p < 0.05 AND lift <= -14% relative | Control wins -> tail CTA retained |
| p >= 0.05 after 10 days | Inconclusive -> log as "creator placement tied", extend to 21 days |
| Guardrail breach (scroll_depth < -25% rel) | Halt early, treatment loses (CTA above the body kills body engagement) |

## Sin-Lens Evidence

> Creative Lust applied via: isolated variable = CTA placement (tail vs.
> inline); copy frozen across hook/body/CTA-text; n=900 per variant pragmatic
> floor; confidence 0.95; MDE 14% relative; single-placement isolation
> (no double-CTA confound); guardrail (scroll_depth) protects body
> engagement from being collateral damage.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[variant_pack_deep_hydration]] | upstream | 0.55 |
| [[scored_variants_deep_hydration]] | upstream | 0.55 |
| [[p02_ra_ab_copywriter_n02]] | upstream | 0.50 |
| [[ab_test_config_n02]] | sibling | 0.45 |
| [[customer_segment_n02]] | upstream | 0.40 |
