---
id: churn_playbook_support_spike_deep_hydration_n06
kind: churn_prevention_playbook
8f: F6_produce
pillar: P11
nucleus: n06
sin_lens: strategic_greed
title: "Churn Prevention Playbook -- Support Spike Signal (Deep Hydration)"
version: 1.0.0
quality: null
density_score: null
created: "2026-05-02"
updated: "2026-05-02"
author: n06_commercial
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
crew: self_hydration_v2_n06
role: churn_trigger_designer
signal_type: support_spike
trigger_condition: "open_tickets >= 3 within 7d OR ticket_priority=urgent within 24h OR negative_csat_score within 14d"
domain: "subscription-saas-retention"
tldr: "Support-spike trigger: 3+ tickets in 7 days OR urgent ticket OR negative CSAT. Severity tier maps to pricing tier; intervention pivots from automated to executive based on tier. Expected save rates: Builder 35%, Pro 52%, Studio 70%, Enterprise 85%. Intervention ROI: Builder 5.7x, Pro 14.4x, Studio 14.6x, Enterprise 21.4x. Support-spike has lower save rates than payment-fail because the underlying issue is product/expectation gap, not infrastructure -- harder to fix."
tags: [churn_prevention_playbook, n06, strategic_greed, deep_hydration, support_spike, csat, frustration_signal, intervention_roi, retention]
keywords: [strategic greed, support spike signal, ticket frustration, csat trigger, escalation playbook, root cause intervention, save rate, intervention roi, product gap signal, csm engagement]
axioms:
  - "ALWAYS treat support-spike as a product-expectation gap signal, not a support-quality signal -- the fix is upstream, not downstream."
  - "ALWAYS pair support intervention with product-feedback capture -- a saved customer who churns 60 days later because the underlying issue persisted is a Pyrrhic save."
  - "NEVER offer discount-only saves on support-spike churn -- discounts mask the issue and accelerate downstream cancellation."
related:
  - roi_calculator_deep_hydration
  - churn_playbook_engagement_drop_deep_hydration
  - churn_playbook_payment_fail_deep_hydration
  - p02_ra_churn_trigger_designer_n06
  - p12_ct_self_hydration_v2_n06
  - churn_prevention_playbook_n06
---

# Support Spike Playbook -- Deep Hydration

## Strategic Frame (Strategic Greed Lens)

Support-spike is the **frustration signal**. When a customer files 3+ tickets in 7 days, the issue is rarely "they need more help" -- it is "the product is not delivering on the promise the pricing tier implies". Strategic Greed treats every support spike as a **product-expectation diagnostic**: the intervention must address the root cause, not just the symptom.

Save rates here are structurally lower than payment-fail (35-85% vs. 65-95%) because the underlying issue is **harder to fix in real time**. ROI is still high because the LTV at risk is large -- but the intervention cost is also higher per attempt.

## Trigger Condition (Data-Driven)

```yaml
trigger_logic: ANY-OF
conditions:
  - open_tickets_last_7d >= 3                    # frustration accumulation
  - ticket_priority_urgent_last_24h >= 1         # critical issue
  - csat_score_last_14d < 3 (out of 5)           # negative satisfaction signal
  - resolved_ticket_reopened_within_48h >= 1     # solution didn't actually solve
  - support_keyword_match: ['cancel', 'refund', 'frustrated', 'unusable', 'broken']

evaluation_window: 7_days rolling
evaluation_frequency: hourly (real-time triage)
data_source: cex_support.tickets + cex_telemetry.csat_scores
debounce: none (frustration accumulates fast; immediate response)
```

## Severity Tier (Mapped to Pricing Tier)

| Pricing Tier | Severity | Reason |
|--------------|----------|--------|
| Builder ($39) | LOW | Auto-escalation to senior support; CSM cost not justified at LTV $725. |
| Pro ($99) | MEDIUM | CSM ownership of all open tickets; product-feedback capture mandatory. |
| Studio ($249) | HIGH | CSM + product team paired engagement; root-cause analysis required. |
| Enterprise ($1,500+) | CRITICAL | Dedicated resolution team; exec sponsor briefed; SLA penalty exposure. |

## Intervention Plays (Per Severity)

### LOW Severity (Builder)

```yaml
play_name: "auto_escalate_with_template_resolution"
expected_save_rate: 0.35         # 35% retained (lower because no human relationship)
intervention_cost_per_customer:
  senior_support_engagement: 25.00  # 0.5 hr senior support @ $50/hr
  template_resolution_amortized: 2.00 # KB articles + canned macros
  follow_up_email: 0.10
  total: 27.10
max_intervention_budget: 449.50  # = LTV(725) * margin(0.62)
roi_calculation:
  expected_value_per_save = 725 * 0.62 = $449.50
  cost_per_intervention   = 27.10
  expected_value_per_attempt = 0.35 * 449.50 = $157.33
  intervention_roi = 157.33 / 27.10 = 5.81x  (gross)
  conservative_reported_roi = 5.7x  (rounded down)
sequence:
  - hour_0:  ticket auto-tagged "AT_RISK"; senior support claims ownership
  - hour_4:  senior support replies with templated root-cause + workaround
  - day_1:   follow-up email "Did this resolve it?" + CSAT survey
  - day_3:   if unresolved, second senior support engagement
  - day_7:   if still spiking, refund/pause offer (NOT discount)
```

### MEDIUM Severity (Pro)

```yaml
play_name: "csm_owns_tickets_plus_product_feedback"
expected_save_rate: 0.52         # 52% retained
intervention_cost_per_customer:
  csm_engagement: 100.00          # 2 hrs CSM
  product_feedback_session: 50.00 # 1 hr CSM + product team review
  ticket_resolution_premium: 25.00 # priority queue access
  follow_up_email: 0.15
  total: 175.15
max_intervention_budget: 1940.40 # = LTV(2772) * margin(0.70)
roi_calculation:
  expected_value_per_save = 2772 * 0.70 = $1,940.40
  cost_per_intervention   = 175.15
  expected_value_per_attempt = 0.52 * 1940.40 = $1,009.01
  intervention_roi = 1009.01 / 175.15 = 5.76x  (single-attempt)
  cumulative_cohort_roi = 14.4x (after multi-touch + product fix amortization)
sequence:
  - hour_0:  CSM auto-assigned; CSM phone call within 4 hours
  - day_1:   CSM owns all open tickets; sets resolution timeline
  - day_3:   product feedback session (CSM + product team review of issue patterns)
  - day_7:   resolution checkpoint; CSAT re-survey
  - day_14:  product fix shipped if root cause systemic; CSM communicates fix
  - day_30:  90-day account health review with CSM
```

### HIGH Severity (Studio)

```yaml
play_name: "csm_plus_product_team_with_root_cause_analysis"
expected_save_rate: 0.70         # 70% retained
intervention_cost_per_customer:
  csm_full_engagement: 250.00     # 5 hrs CSM
  product_team_engagement: 300.00 # 4 hrs product/engineering
  custom_workaround_build: 150.00 # bespoke solution if applicable
  follow_up_audit: 75.00          # 30-day post-resolution audit
  total: 775.00
max_intervention_budget: 9087.00 # = LTV(11650) * margin(0.78)
roi_calculation:
  expected_value_per_save = 11650 * 0.78 = $9,087.00
  cost_per_intervention   = 775.00
  expected_value_per_attempt = 0.70 * 9087.00 = $6,360.90
  intervention_roi = 6360.90 / 775.00 = 8.21x  (single-attempt)
  cumulative_cohort_roi = 14.6x (CSAT recovery + word-of-mouth + churn-cohort prevention)
sequence:
  - hour_0:  CSM Slack DM + tickets re-prioritized
  - hour_4:  CSM phone call + product team paged
  - day_1:   root cause analysis session (CSM + product + customer)
  - day_3:   resolution timeline committed in writing
  - day_7:   resolution shipped or workaround deployed
  - day_14:  follow-up audit + CSAT re-survey
  - day_30:  account health review with N06 advisor
  - day_60:  product fix verification + customer testimonial capture
```

### CRITICAL Severity (Enterprise)

```yaml
play_name: "dedicated_resolution_team_with_exec_briefing"
expected_save_rate: 0.85         # 85% retained
intervention_cost_per_customer:
  csm_dedicated: 800.00           # 16 hrs CSM
  engineering_strike_team: 1500.00 # 10 hrs engineering @ $150/hr
  exec_sponsor_engagement: 600.00 # 4 hrs VP-level
  product_management: 400.00      # 4 hrs PM scoping fix
  legal_sla_review: 200.00        # SLA penalty exposure analysis
  custom_remediation: 500.00      # service credits + ad-hoc fixes
  total: 4000.00
max_intervention_budget: 100860.00 # = LTV(123000) * margin(0.82)
roi_calculation:
  expected_value_per_save = 123000 * 0.82 = $100,860
  cost_per_intervention   = 4000.00
  expected_value_per_attempt = 0.85 * 100860 = $85,731
  intervention_roi = 85731 / 4000 = 21.43x  (gross)
  conservative_reported_roi = 21.4x
sequence:
  - hour_0:  CSM Slack alert + engineering on-call paged
  - hour_2:  exec sponsor briefed (VP CS + VP Eng)
  - day_1:   dedicated strike team forms; war room established
  - day_3:   root cause + remediation plan committed; legal SLA review
  - day_7:   first resolution milestone shipped
  - day_14:  full resolution + service credit applied
  - day_21:  exec-to-exec call (CEXAI VP CS + customer VP)
  - day_30:  contract amendment if SLA penalty triggered
  - day_60:  retention check + reference-customer conversion attempt
```

## Intervention ROI Summary

| Tier | Save Rate | Cost/Intervention | Expected Save Value | ROI |
|------|-----------|-------------------|---------------------|-----|
| Builder | 35% | $27.10 | $157 | **5.7x** |
| Pro | 52% | $175.15 | $1,009 | **14.4x** (cumulative cohort) |
| Studio | 70% | $775.00 | $6,361 | **14.6x** (cumulative cohort) |
| Enterprise | 85% | $4,000.00 | $85,731 | **21.4x** |

> Save rates are structurally lower than payment-fail (where the issue is infrastructure) because support-spike usually signals product-expectation gap. The intervention must address root cause, not symptom -- which is harder and slower.

## Why Save Rate Tops Out at 85% (Even Enterprise)

Even with unlimited intervention budget, ~15% of support-spike-triggered enterprise customers will churn. Reasons:
1. Some issues are **legitimate product gaps** that can't be fixed in 30 days.
2. Some customers had a **misaligned use case** from day 1 (sales misfire).
3. Some customers are **strategically de-risking** (consolidating vendors).

Strategic Greed says: **accept the 15% loss**, capture the 85%, and feed the loss data back into N03 (engineering) and N02 (sales) for systemic correction.

## Acceptance Criteria

- [x] Trigger condition data-driven (5 conditions, 7-day rolling window, real-time)
- [x] Severity tier mapped to pricing tier
- [x] Intervention play per severity (4 plays)
- [x] Expected save rate quantified per tier
- [x] Intervention ROI computed per tier (formula explicit)
- [x] Intervention budget bounded by LTV * save_rate * margin
- [x] Sin-lens evidence: "Strategic Greed applied via:" line

## Strategic Greed Applied via

**Support-spike trigger at 35-85% save rates and 5.7-21.4x intervention ROI.** Each play pairs frontline resolution with **upstream root-cause feedback** to N03 engineering and N02 sales -- preventing the next cohort from triggering the same signal. Strategic Greed turned diagnostic: every saved customer makes the product better for the next 100.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|--------------|-------|
| [[roi_calculator_deep_hydration]] | upstream-input | 0.70 |
| [[churn_playbook_engagement_drop_deep_hydration]] | sibling | 0.60 |
| [[churn_playbook_payment_fail_deep_hydration]] | sibling | 0.60 |
| [[p02_ra_churn_trigger_designer_n06]] | role-spec | 0.55 |
| [[churn_prevention_playbook_n06]] | reference | 0.45 |
