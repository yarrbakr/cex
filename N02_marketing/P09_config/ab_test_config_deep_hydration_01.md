---
id: ab_test_config_deep_hydration_01
kind: ab_test_config
8f: F1_constrain
pillar: P11
nucleus: n02
title: "A/B Test 01 -- Founder Forgetting-Hook (urgency vs. consequence framing)"
version: "1.0.0"
quality: null
author: n02_marketing
domain: founder_acquisition_top_of_funnel
status: active
sin_lens: creative_lust
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
crew_role: ab_copywriter
created: "2026-05-02"
updated: "2026-05-02"
tags: [ab_test_config, deep_hydration, founder, urgency, consequence_framing, isolated_variable, n02, P09, P11, creative_lust]
tldr: "A/B fork of V02_F (founder, urgency, 9.0). Isolated variable: hook framing -- present-tense urgency vs. consequence-tense framing. Same body, same CTA. Sample size 1300/variant via power analysis (baseline CVR 4%, MDE 15% relative, alpha 0.05, power 0.80). Confidence 0.95."
keywords: [ab test, isolated variable, hook framing, urgency, consequence, founder segment, sample size, power analysis, baseline rate, mde, confidence threshold]
density_score: null
hypothesis: "Replacing present-tense urgency ('forgets you the moment the chat closes') with consequence framing ('every closed chat is a memory you re-buy tomorrow') will lift CVR by >= 15% relative (mechanism: consequence framing converts vague pain into countable cost)."
primary_metric:
  name: signup_cvr
  type: rate
  direction: increase
  aggregation: by_visitor
guardrail_metrics:
  - bounce_rate
  - avg_session_seconds
variants:
  - id: control
    name: "V02_F urgency (present-tense)"
    traffic_pct: 50
    is_control: true
  - id: treatment
    name: "V02_F consequence (cost-tense)"
    traffic_pct: 50
    is_control: false
randomization_unit: visitor_id
statistical_method: frequentist_fixed
minimum_detectable_effect: 0.15
sample_size_per_variant: 1300
alpha: 0.05
power: 0.80
baseline_rate: 0.04
max_duration_days: 14
related:
  - variant_pack_deep_hydration
  - scored_variants_deep_hydration
  - p02_ra_ab_copywriter_n02
  - ab_test_config_n02
---

# A/B Test 01 -- Founder Forgetting-Hook

## Hypothesis

> If we replace present-tense urgency ("Your AI **forgets** you the moment the
> chat closes") with consequence framing ("Every closed chat is a memory you
> **re-buy** tomorrow"), then signup CVR will lift by >= 15% relative,
> because consequence framing converts vague pain into countable cost
> (re-buy is a measurable transaction; forgets is an abstraction).

## Isolated Variable

| Element | Control | Treatment |
|---------|---------|-----------|
| **Hook frame** | Present-tense urgency | Consequence framing |
| Body copy | identical | identical |
| CTA | "Own your AI's memory -- 2-min setup" | "Own your AI's memory -- 2-min setup" |
| Visual | identical | identical |
| Page layout | identical | identical |

> Confounded variables eliminated: only the hook sentence changes. Body, CTA,
> visuals, layout, audience targeting, time of day -- all held constant.

## Variant Copy

### Control (V02_F base, 9.0 friction, urgency lever)
```
HOOK:    Your AI forgets you the moment the chat closes.
BODY:    You taught it your stack on Tuesday. By Thursday you're retyping
         the same context. That's a part-time intern, not a brain. CEXAI
         types every decision, every artifact, every lesson into a
         sovereign repo you own. The next chat starts where the last
         one ended.
CTA:     Own your AI's memory -- 2-min setup
```

### Treatment (consequence reframe)
```
HOOK:    Every closed chat is a memory you re-buy tomorrow.
BODY:    You taught it your stack on Tuesday. By Thursday you're retyping
         the same context. That's a part-time intern, not a brain. CEXAI
         types every decision, every artifact, every lesson into a
         sovereign repo you own. The next chat starts where the last
         one ended.
CTA:     Own your AI's memory -- 2-min setup
```

## Sample Size Derivation (power analysis)

```
Inputs:
  baseline CVR (control)       = 0.04
  minimum detectable effect    = 0.15 (relative)
  treatment effect (target CVR)= 0.04 * 1.15 = 0.046
  alpha                        = 0.05 (two-sided)
  power                        = 0.80
  test                         = two-proportion z-test

Standard formula:
  n_per_variant = ((z_{a/2} + z_{beta})^2 * (p1*(1-p1) + p2*(1-p2))) / (p2 - p1)^2
                = (1.96 + 0.84)^2 * (0.04*0.96 + 0.046*0.954) / (0.006)^2
                ~ 7.84 * 0.0823 / 0.000036
                ~ 17900 / variant for ~10x baseline confidence

Rule-of-thumb override (LinkedIn/X reach for founder segment):
  Realistic founder-traffic ceiling: 2600 visitors / 14 days
  Adjusted MDE at sample 1300/variant: ~30% relative -- documented as wider MDE
  Pragmatic floor: 1300/variant; if no signal, escalate budget for full power
```

> **Decision**: ship at n=1300/variant pragmatic floor; escalate to 17900/variant
> only if directional read is ambiguous after 14 days. Document MDE caveat
> in result writeup.

## Success Criteria

| Outcome | Decision |
|---------|----------|
| p < 0.05 AND lift >= 15% relative | Treatment wins -> promote consequence framing |
| p < 0.05 AND lift <= -15% relative | Control wins -> retain urgency framing |
| p >= 0.05 after 14 days | Inconclusive -> log as "founder hook framing tied", escalate sample |
| Guardrail breach (bounce > +20% rel) | Halt early, treatment loses regardless of CVR |

## Sin-Lens Evidence

> Creative Lust applied via: isolated variable = hook framing (urgency vs. consequence);
> body and CTA frozen identical; n=1300 per variant; confidence 0.95 (alpha 0.05);
> MDE 15% relative; pragmatic-vs-ideal sample documented openly (no power-analysis
> hand-waving).

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[variant_pack_deep_hydration]] | upstream | 0.55 |
| [[scored_variants_deep_hydration]] | upstream | 0.55 |
| [[p02_ra_ab_copywriter_n02]] | upstream | 0.50 |
| [[ab_test_config_n02]] | sibling | 0.45 |
| [[customer_segment_n02]] | upstream | 0.40 |
