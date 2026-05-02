---
id: revision_loop_policy_n03
kind: revision_loop_policy
8f: F7_govern
nucleus: n03
pillar: P11
mirrors: N00_genesis/P11_feedback/tpl_revision_loop_policy.md
overrides:
 tone: precise, principled, no-magic
 sin_lens: SOBERBA INVENTIVA
 quality_threshold: 9.3
 density_target: 0.90
max_iterations: 3
iteration_on_quality_floor: 8.5
priority_order: [quality, tests, implementation]
escalation_target: user
per_scenario_overrides:
 security_critical: 5
 documentation: 2
 schema_breaking_change: 4
version: 1.0.0
quality: 8.4
tags: [mirror, n03, engineering, kind_import, revision_loop_policy]
tldr: "N03 revision policy: max 3 cycles, quality>tests>implementation priority. Schema breaks get 4 cycles."
created: "2026-04-18"
keywords: [revision_loop, policy_ref, max_iterations, escalation_target, priority_order, quality_floor, scenario_overrides, anti-patterns, pipeline_template]
density_score: 1.0
updated: "2026-04-22"
related:
 - rlp_{{name}}
 - revision_loop_policy_n07
 - p11_out_tpl_revision_loop_policy
 - revision-loop-policy-builder
 - revision_loop_policy_n05
---

## Axioms

1. **Revision is not retry** -- each cycle must change the approach, not repeat it.
2. **Quality before tests** -- a well-structured artifact that fails tests is better than passing tests on bad structure.
3. **Three cycles is discipline** -- if you need more than 3 cycles, the spec is wrong; escalate.

## Policy Table (N03 Overrides)

| Parameter | N00 Default | N03 Override | Reason |
|-----------|-------------|-------------|--------|
| max_iterations | 3 | 3 | Proven default; no override needed |
| quality_floor | 8.5 | 8.5 | N03 floor; quality gate raises to 9.3 |
| priority_order | security>quality>impl | quality>tests>impl | N03 rarely handles security kinds directly |
| escalation_target | user | user | N07 dispatch issues escalate to user, not N07 |

## Scenario Overrides (N03-Specific)

| Scenario | Max Cycles | Rationale |
|----------|-----------|-----------|
| security_critical | 5 | Security kinds (guardrail, secret_config) need extra review |
| documentation | 2 | KC / context_file rarely need more than 2 passes |
| schema_breaking_change | 4 | Breaking change to type_def / input_schema warrants extra care |
| standard_build | 3 | Default for all other kinds |

## Anti-Patterns

| Anti-Pattern | Risk | Fix |
|-------------|------|-----|
| Same approach on retry | Zero progress, wastes cycles | Change strategy: template-first -> hybrid -> fresh |
| Ignoring gate failure reason | F7 fails again | Read gate output before retry |
| Silent escalation | User unaware of failure | Write escalation message with failing_gates list |
| Increasing max_iterations ad hoc | Infinite loop risk | Only override via scenario_overrides, never inline |

## Integration in pipeline_template

```yaml
revision_loop:
 policy_ref: revision_loop_policy_n03
 max_iterations: 3
 escalation_target: user
 priority_order: [quality, tests, implementation]
```

## Worked Example

### A schema_breaking_change build that goes through 4 cycles

```
Cycle 1: F6 produces type_def with new required field "owner_nucleus"
         F7: H05 fails (callers in 3 places do not pass owner_nucleus)
         => quality=7.2, retry with feedback

Cycle 2: F6 adds default value "n03" to owner_nucleus
         F7: H05 passes; H08 (custom) fails -- migration not documented
         => quality=7.8, retry

Cycle 3: F6 adds migration script + deprecation note
         F7: all gates pass; quality=8.6
         BUT priority_order says quality > tests; tests not yet run
         => run tests, all pass; quality=8.6

Cycle 4: would have run, but quality already >= 8.5 floor
         => COMPLETE at cycle 3 (within 4-cycle scenario_override)
```

Without `scenario_overrides.schema_breaking_change=4`, the standard 3-cycle
limit would have rejected this artifact at cycle 3 even though F7 passed --
because tests had not yet been added.

## Edge Cases

| Edge case | Behavior |
|-----------|----------|
| Same gate fails 3 times in a row (no progress) | Anti-pattern detected: revision_loop emits `escalate_no_progress` to user; halts |
| Quality oscillates around 8.5 (cycle1=8.6, cycle2=8.4, cycle3=8.5) | Each cycle MUST change approach (Axiom 1); detected by hashing the F6 output -- if hash unchanged, the cycle is rejected |
| F7 reports score=NaN (LLM judge error) | Treated as below floor; cycle counts; if 3 NaN in a row, escalate to user with "judge unstable" |
| `documentation` scenario hits cycle 2 with quality=7.5 | Scenario floor is 2; cycle 2 is the LAST chance; result: artifact REJECTED with `escalate_below_floor` |
| User sets `max_iterations: 99` inline (anti-pattern) | Pre-commit hook in `cex_doctor.py --policy` flags it; build is allowed but logs a warning to user audit trail |
| Quality floor is met at cycle 1 | Loop exits immediately; remaining iterations are NOT consumed -- they are not a budget to spend |

## Invariants

1. **Each cycle MUST change strategy** (template-first -> hybrid -> fresh, or different builder ISOs); identical re-runs are prohibited.
2. **Escalation always carries the failing-gates list** -- silent escalation is a guardrail violation (G04 cousin).
3. **`max_iterations` is a CEILING, not a target** -- the loop exits the moment quality_floor is met.
4. **Scenario overrides apply ONLY to the cycle ceiling**, never to the priority_order or quality_floor (those are global).
5. **Priority order is enforced top-down**: a quality fix in cycle N+1 may NOT regress a test that passed in cycle N.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[revision_loop_policy_n07]] | sibling | 0.32 |
| [[p11_out_tpl_revision_loop_policy]] | upstream | 0.31 |
| [[revision-loop-policy-builder]] | related | 0.29 |
| [[revision_loop_policy_n05]] | sibling | 0.29 |
