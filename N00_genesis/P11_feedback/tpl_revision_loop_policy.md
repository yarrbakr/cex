---
id: rlp_{{name}}
kind: revision_loop_policy
8f: F7_govern
pillar: P11
title: "Revision Policy: {{name}}"
max_iterations: 3
iteration_on_quality_floor: 8.5
priority_order: [security, quality, implementation]
escalation_target: user
escalation_message_template: "Reached {{max_iterations}} revisions without passing gates: {{failing_gates}}"
per_scenario_overrides:
 security_critical: 5
 documentation: 2
version: 1.0.0
quality: 8.1
tags: [hermes_origin, revision, escalation, policy]
density_score: 1.0
updated: "2026-04-22"
related:
 - p11_out_tpl_revision_loop_policy
 - revision_loop_policy_n05
 - revision-loop-policy-builder
 - n00_revision_loop_policy_manifest
 - kc_revision_loop_policy
---

## Policy: {{name}}

### Revision Loop Behavior

| Parameter | Value | Notes |
|-----------|-------|-------|
| Quality floor | 8.5 | Trigger revision if score below this |
| Priority | security > quality > implementation | Conflict resolution order |
| Escalation | user | After max_iterations exhausted |

### Scenario Overrides

| Scenario | Max Iterations | Rationale |
|----------|---------------|-----------|
| security_critical | 5 | Extra cycles for security-sensitive artifacts |
| documentation | 2 | Docs rarely need >2 revision cycles |

### Escalation Protocol

When `max_iterations` is reached without all gates passing:
1. Emit escalation message: `Reached {{max_iterations}} revisions without passing gates: {{failing_gates}}`
2. Route to `escalation_target` (user / senior_nucleus / freeze)
3. Log revision trace for post-escalation review

### Boundaries

- NOT `retry_policy` (P09) -- retry_policy handles transient failures (network, timeout); this handles content quality cycles
- NOT `quality_gate` (P11) -- quality_gate is a single pass/fail check; revision_loop_policy orchestrates N of them
- NOT `regression_check` (P11) -- regression_check diffs against a baseline; this iterates toward a quality floor

### Usage in pipeline_template

```yaml
revision_loop:
 policy_ref: rlp_{{name}}
 max_iterations: 3
 escalation_target: user
```

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_out_tpl_revision_loop_policy]] | upstream | 0.62 |
| [[revision_loop_policy_n05]] | sibling | 0.56 |
| [[revision-loop-policy-builder]] | related | 0.53 |
| [[n00_revision_loop_policy_manifest]] | related | 0.52 |
| [[kc_revision_loop_policy]] | upstream | 0.49 |
