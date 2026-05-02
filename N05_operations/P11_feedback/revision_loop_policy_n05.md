---
id: revision_loop_policy_n05
kind: revision_loop_policy
8f: F7_govern
nucleus: n05
pillar: P11
mirrors: N00_genesis/P11_feedback/tpl_revision_loop_policy.md
overrides:
 tone: strict, deterministic, gate-heavy
 voice: imperative, risk-averse
 sin_lens: IRA
 required_fields:
 - sla_target
 - failure_mode
 - rollback_procedure
 quality_threshold: 9.3
 density_target: 0.90
 example_corpus: 3+ examples with failure modes section
title: "N05 Operations -- Revision Loop Policy (Deploy Revision)"
max_iterations: 3
iteration_on_quality_floor: 9.0
priority_order: [security, quality, implementation]
escalation_target: n07
version: 1.0.0
quality: 8.5
tags: [mirror, n05, operations, kind_import, revision_loop_policy]
tldr: "N05-owned deploy revision policy: max 3 rollback cycles, security-first priority, IRA-enforced escalation to N07."
keywords: [deploy revision, owned deploy revision policy, rollback cycles, security-first priority, ira-enforced escalation to n, mirror, operations, kind_import, revision_loop_policy, max_iterations]
related:
 - rlp_{{name}}
 - revision-loop-policy-builder
 - revision_loop_policy_n07
 - revision_loop_policy_n03
 - pipeline_template_n05
---

## Ownership

N05 OWNS this kind. Operations controls revision loop behavior for all
deploy and runtime artifacts. IRA lens: no infinite loops, no silent failures.

## Policy: N05 Operations Deploy Revision

### Revision Loop Behavior

| Parameter | Value | Notes |
|-----------|-------|-------|
| Max iterations | 3 | Hard limit, no override without N07 approval |
| Quality floor | 9.0 | N05 demands higher than generic 8.5 |
| Priority | security > quality > implementation | Non-negotiable order |
| Escalation | n07 | Orchestrator decides after exhaustion |
| SLA target | resolution <30min per cycle | Alert at 25min |

### Scenario Overrides (IRA-Enforced)

| Scenario | Max Iterations | Quality Floor | Escalation | Rationale |
|----------|---------------|---------------|------------|-----------|
| security_critical | 5 | 9.5 | user (immediate) | Security incidents get extra cycles + direct user escalation |
| deploy_rollback | 2 | 9.0 | n07 | Fast rollback: 2 attempts then escalate |
| documentation | 2 | 8.5 | n05 oncall | Docs rarely need >2 cycles |
| ci_gate_failure | 3 | 9.0 | n07 | Standard: 3 attempts at fixing gate |
| incident_response | 1 | 8.0 | user (immediate) | Incidents: one shot then human takes over |

### Failure Modes (HARD)

| Failure | Detection | Response (SLA) | Escalation | FAIL trigger |
|---------|-----------|----------------|------------|--------------|
| Max iterations reached | counter == max | freeze artifact, emit signal (<= 5s) | n07 + audit log | freeze not enforced -> S0 incident |
| Quality floor never met | score < floor after all cycles | mark as blocked, write to review queue (<= 10s) | n07 review queue | block label missing -> auto-rerun until enforced |
| Escalation target unreachable | signal timeout > 5min | fallback to user (immediate alert <= 30s) | direct user alert | user alert not delivered -> S0 incident |
| Infinite loop detected | same score 3x consecutive (delta < 0.1) | force-stop process via taskkill /F /T (<= 10s) | n05 oncall + audit | process still alive after 30s -> halt entire dispatch |
| Sycophancy detected | score increases by >= 1.5 in single retry without diff churn | freeze + F7c COUNCIL revalidation | n07 review queue | revalidation not run -> reject final score |

### Escalation Protocol

When `max_iterations` is reached without all gates passing:

1. Emit escalation signal: `write_signal('n05', 'revision_exhausted', {score}, details={failing_gates})`
2. Freeze the artifact (set `status: revision_blocked` in frontmatter)
3. Route to `escalation_target`:
 - `n07`: orchestrator reviews and re-dispatches or accepts
 - `user`: direct notification with full revision trace
 - `n05_oncall`: internal ops review (runtime issues only)
4. Log full revision trace to `.cex/runtime/audit/n05_revision_trace.jsonl`
5. SLA: escalation acknowledged within 15min

### Rollback Procedure

| Step | Action | Gate |
|------|--------|------|
| 1 | Identify last-known-good version via git log | version exists |
| 2 | Revert artifact to last-good | diff is clean |
| 3 | Re-run quality gate on reverted version | score >= floor |
| 4 | Signal revert complete | signal acknowledged |

### Boundaries

- NOT `retry_policy` (P09): retry handles transient failures; this handles content quality cycles
- NOT [[p01_kc_quality_gate]] (P11): quality_gate is a single pass/fail; this orchestrates N of them
- NOT `regression_check` (P11): regression diffs against baseline; this iterates toward a floor

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[revision-loop-policy-builder]] | related | 0.33 |
| [[revision_loop_policy_n07]] | sibling | 0.32 |
| [[revision_loop_policy_n03]] | sibling | 0.31 |
| [[pipeline_template_n05]] | downstream | 0.31 |
