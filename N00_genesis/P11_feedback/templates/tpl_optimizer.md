---
# TEMPLATE: Optimizer (P11 Feedback)
# Valide contra P11_feedback/_schema.yaml (types.optimizer)
# Max 4096 bytes

id: p11_opt_{{TARGET_SLUG}}
kind: optimizer
8f: F8_collaborate
pillar: P11
title: "Optimizer: {{TARGET_NAME}}"
version: 1.0.0
quality: 8.7
density_score: 1.0
related:
  - bld_collaboration_optimizer
  - bld_architecture_optimizer
  - p01_kc_optimizer
  - n00_optimizer_manifest
  - bld_memory_optimizer
---

# Optimizer: {{TARGET_NAME}}

## Objective
{{ONE_SENTENCE_ON_THE_METRIC_TO_IMPROVE}}

## Signals
| Metric | Threshold | Action |
|--------|-----------|--------|
| {{METRIC_1}} | {{THRESHOLD_1}} | {{ACTION_1}} |
| {{METRIC_2}} | {{THRESHOLD_2}} | {{ACTION_2}} |
| {{METRIC_3}} | {{THRESHOLD_3}} | {{ACTION_3}} |

## Loop
1. {{MEASURE}}
2. {{CHOOSE_CHANGE}}
3. {{VERIFY_EFFECT}}

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_collaboration_optimizer]] | related | 0.29 |
| [[bld_architecture_optimizer]] | upstream | 0.25 |
| [[p01_kc_optimizer]] | related | 0.22 |
| [[n00_optimizer_manifest]] | related | 0.22 |
| [[bld_memory_optimizer]] | upstream | 0.22 |
