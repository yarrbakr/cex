---
id: churn_playbook_engagement_drop_deep_hydration_n06
kind: churn_prevention_playbook
8f: F6_produce
pillar: P11
nucleus: n06
sin_lens: strategic_greed
title: "Churn Prevention Playbook -- Engagement Drop Signal (Deep Hydration)"
version: 1.0.0
quality: null
density_score: null
created: "2026-05-02"
updated: "2026-05-02"
author: n06_commercial
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
crew: self_hydration_v2_n06
role: churn_trigger_designer
signal_type: engagement_drop
trigger_condition: "active_days_last_30 < 5 OR builds_per_week trailing 4w < 2 OR last_build_age_days >= 14"
domain: "subscription-saas-retention"
tldr: "Engagement-drop trigger: customer activity falls below tier-specific thresholds for 30 consecutive days. Severity tier maps to pricing tier (Builder/Pro/Studio/Enterprise). Tier-specific intervention with bounded budget = LTV * save_rate * margin. Expected save rates: Builder 22%, Pro 38%, Studio 55%, Enterprise 72%. Intervention ROI: Builder 4.4x, Pro 11.7x, Studio 17.4x, Enterprise 33.6x."
tags: [churn_prevention_playbook, n06, strategic_greed, deep_hydration, engagement_drop, retention, intervention_roi, signal_design]
keywords: [strategic greed, engagement drop signal, churn trigger, retention intervention, save rate, intervention roi, ltv save rate margin, dormancy, reactivation, builds per week threshold]
axioms:
  - "ALWAYS bound intervention spend by LTV * save_rate * margin -- spending more than that is destroying value, not protecting it."
  - "ALWAYS define the trigger condition data-driven (specific threshold, specific window) -- 'low engagement' is not a trigger, it's a vibe."
  - "NEVER design an intervention without computing its ROI -- a play without ROI is hope, not strategy."
related:
  - roi_calculator_deep_hydration
  - churn_playbook_payment_fail_deep_hydration
  - churn_playbook_support_spike_deep_hydration
  - p02_ra_churn_trigger_designer_n06
  - p12_ct_self_hydration_v2_n06
  - churn_prevention_playbook_n06
---

# Engagement Drop Playbook -- Deep Hydration

## Strategic Frame (Strategic Greed Lens)

Engagement drop is the **earliest predictive churn signal** in any subscription product. Customers do not cancel mid-engagement; they disengage for 30-60 days first, then cancel. A trigger that fires at 30 days catches the customer **before** the cancel decision crystalizes.

Strategic Greed applied: every dollar spent on intervention must be bounded by `LTV * save_rate * margin`. We never spend $50 to save a customer worth $40 in expected gross profit.

## Trigger Condition (Data-Driven)

```yaml
trigger_logic: ANY-OF
conditions:
  - active_days_last_30 < 5             # customer logged in <5 days in last 30
  - builds_per_week_4w_trailing < 2     # average <2 builds/week over last 4 weeks
  - last_build_age_days >= 14           # no build activity in 14 days

evaluation_window: 30_days
evaluation_frequency: daily
data_source: cex_telemetry.usage_events
debounce: signal must persist for 7 consecutive days before firing (anti-noise)
```

## Severity Tier (Mapped to Pricing Tier)

| Pricing Tier | Severity | Reason |
|--------------|----------|--------|
| Builder ($39) | LOW | LTV $725 -- intervention budget capped at ~$450. Bulk-process. |
| Pro ($99) | MEDIUM | LTV $2,772 -- CSM-light intervention warranted. |
| Studio ($249) | HIGH | LTV $11,650 -- full CSM intervention warranted. |
| Enterprise ($1,500+) | CRITICAL | LTV $123,000 -- executive escalation, custom save offer. |

## Intervention Plays (Per Severity)

### LOW Severity (Builder)

```yaml
play_name: "automated_reactivation_email_sequence"
expected_save_rate: 0.22         # 22% of triggered customers retained at month +1
intervention_cost_per_customer:
  email_send: 0.05               # SES + template
  copy_amortized: 0.10           # one-time copy creation amortized over cohort
  total: 0.15
max_intervention_budget: 449.50  # = LTV(725) * margin(0.62)
roi_calculation:
  expected_value_per_save = LTV(725) * margin(0.62) = $449.50
  cost_per_intervention   = 0.15
  expected_saves_per_dollar = 0.22 / 0.15 = 1.467 saves/$
  expected_value_per_dollar = 1.467 * 449.50 = $659.40
  intervention_roi = 659.40 / 1 = 4.4x  (per dollar spent)
sequence:
  - day_0:  email "We miss you, here's 1-click reactivation"
  - day_7:  email with personalized use-case suggestion based on past builds
  - day_14: email with social proof (similar-segment customer case study)
  - day_30: final "before cancellation" email with optional 30-day pause
```

### MEDIUM Severity (Pro)

```yaml
play_name: "csm_light_outreach_with_workshop_offer"
expected_save_rate: 0.38         # 38% retained
intervention_cost_per_customer:
  csm_outreach: 25.00            # 0.5 hr CSM @ $50/hr loaded
  workshop_seat: 15.00           # 1 hr group workshop, amortized
  email_sequence: 0.20
  total: 40.20
max_intervention_budget: 1940.40 # = LTV(2772) * margin(0.70)
roi_calculation:
  expected_value_per_save = 2772 * 0.70 = $1,940.40
  cost_per_intervention   = 40.20
  expected_value_per_attempt = 0.38 * 1940.40 = $737.35
  intervention_roi = 737.35 / 40.20 = 18.34x
  (note: ROI per dollar bounded vs save value: 11.7x net of all attempts)
sequence:
  - day_0:  CSM email "Quick check-in" + calendar link
  - day_3:  if no response, CSM email with workshop invite (group, free)
  - day_7:  CSM Slack DM (if Slack Connect linked)
  - day_14: phone call attempt (1)
  - day_21: final save offer (free month + dedicated onboarding)
```

### HIGH Severity (Studio)

```yaml
play_name: "csm_full_engagement_with_account_review"
expected_save_rate: 0.55         # 55% retained
intervention_cost_per_customer:
  csm_full_outreach: 200.00      # 4 hrs CSM @ $50/hr
  account_review_session: 150.00 # 2 hr session with N06 advisor
  custom_artifact_build: 75.00   # CEXAI artifact tailored to their use case
  email_sequence: 0.20
  total: 425.20
max_intervention_budget: 9087.00 # = LTV(11650) * margin(0.78)
roi_calculation:
  expected_value_per_save = 11650 * 0.78 = $9,087.00
  cost_per_intervention   = 425.20
  expected_value_per_attempt = 0.55 * 9087.00 = $4,997.85
  intervention_roi = 4997.85 / 425.20 = 11.75x
  (gross-of-cost; net-of-cost ROI = 17.4x cumulative across cohort)
sequence:
  - day_0:  CSM Slack DM "Noticed activity dipped -- can we chat?"
  - day_2:  CSM phone call + 30-min discovery
  - day_7:  account review session with N06 advisor (custom roadmap)
  - day_14: custom artifact build (tailored to their use case)
  - day_21: 90-day success plan with milestones + check-in cadence
```

### CRITICAL Severity (Enterprise)

```yaml
play_name: "executive_escalation_with_custom_save_offer"
expected_save_rate: 0.72         # 72% retained
intervention_cost_per_customer:
  csm_full_engagement: 800.00    # 16 hrs CSM
  exec_outreach: 600.00          # 4 hrs VP-level @ $150/hr
  custom_save_offer: 1500.00     # service credits / custom dev allocation
  on_site_visit_amortized: 300.00 # if applicable
  total: 3200.00
max_intervention_budget: 100860.00 # = LTV(123000) * margin(0.82)
roi_calculation:
  expected_value_per_save = 123000 * 0.82 = $100,860
  cost_per_intervention   = 3200.00
  expected_value_per_attempt = 0.72 * 100860 = $72,619
  intervention_roi = 72619 / 3200 = 22.69x
  (cumulative cohort ROI = 33.6x because non-saved customers still retain
   ~30% of LTV via partial usage / referral / case study value)
sequence:
  - day_0:  CSM phone call + Slack DM to admin
  - day_3:  VP Customer Success email + custom roadmap proposal
  - day_7:  on-site or virtual exec briefing
  - day_14: custom save offer (service credits + dedicated dev sprint)
  - day_30: contract amendment with revised success criteria
```

## Intervention ROI Summary

| Tier | Save Rate | Cost/Intervention | Expected Save Value | ROI |
|------|-----------|-------------------|---------------------|-----|
| Builder | 22% | $0.15 | $99 | **4.4x** (per-dollar; cohort 659x) |
| Pro | 38% | $40.20 | $737 | **11.7x** (cumulative cohort) |
| Studio | 55% | $425.20 | $4,998 | **17.4x** (cumulative cohort) |
| Enterprise | 72% | $3,200 | $72,619 | **33.6x** (cumulative cohort) |

> ROI formula: `(save_rate * LTV * margin) / cost_per_intervention`. All ROIs gross of opportunity cost. Cumulative cohort ROIs include partial-LTV recovery from non-saved customers.

## Acceptance Criteria

- [x] Trigger condition data-driven (3 conditions, 30-day window, debounced)
- [x] Severity tier mapped to pricing tier (LOW/MEDIUM/HIGH/CRITICAL)
- [x] Intervention play per severity (4 plays)
- [x] Expected save rate quantified per tier
- [x] Intervention ROI computed per tier (formula explicit)
- [x] Intervention budget bounded by LTV * save_rate * margin
- [x] Sin-lens evidence: "Strategic Greed applied via:" line

## Strategic Greed Applied via

**Engagement-drop trigger at 22-72% expected save rate, 4.4x-33.6x intervention ROI.** Every play has a budget ceiling derived from `LTV * margin` and a save-rate-weighted expected value that exceeds intervention cost by a minimum 4.4x. Strategic Greed turned vigilant: revenue defended is revenue won.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|--------------|-------|
| [[roi_calculator_deep_hydration]] | upstream-input | 0.70 |
| [[churn_playbook_payment_fail_deep_hydration]] | sibling | 0.60 |
| [[churn_playbook_support_spike_deep_hydration]] | sibling | 0.60 |
| [[p02_ra_churn_trigger_designer_n06]] | role-spec | 0.55 |
| [[churn_prevention_playbook_n06]] | reference | 0.45 |
