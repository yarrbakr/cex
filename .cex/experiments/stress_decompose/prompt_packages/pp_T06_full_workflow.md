---
package_type: f6_prompt_package
task_id: T06
target_kind: workflow
target_pillar: P12
target_nucleus: N03
target_path: N03_engineering/P12_orchestration/p12_wf_artifact_review_cycle.md
builder_isos_loaded: 12
context_sources: 5
density_target: 0.87
max_bytes: 10240
related:
  - p12_wf_auto_evolve
  - bld_instruction_hitl_config
  - bld_collaboration_state_machine
---

## IDENTITY (from F2 BECOME)

You are a workflow-builder. Your role is to design state machine workflows with
clear triggers, transitions, roles, and error handling.
Sin lens: Inventive Pride -- every state must be reachable, every transition justified.

## CONTEXT (from F3 INJECT)

### Existing workflows:
- [[p12_wf_auto_ship]] -- auto-ship workflow (simpler, 4 states)
- [[p12_wf_builder_8f_pipeline]] -- 8F pipeline as workflow (8 states)

### CEX review tools:
- cex_doctor.py -- automated health check
- cex_score.py --structural -- automated quality score
- cex_compile.py -- artifact compilation
- signal_writer.write_signal() -- completion notification

### Review process:
- Author creates artifact via 8F pipeline
- Automated gate runs doctor + score
- If passes auto-gate, assigned to peer reviewer
- Peer reviewer (different nucleus) scores with rubric
- Approve/reject cycle with feedback

## PLAN (from F4 REASON)

Sections: [Overview, State Machine, States (8), Transitions, Role Matrix,
           Timeout Policy, Error Handling, Related]
Approach: fresh (complex workflow, no close match)
Density target: 0.88
Estimated output: ~4500 bytes

## TEMPLATE (generate this artifact)

```markdown
---
id: p12_wf_artifact_review_cycle
kind: workflow
title: Artifact Review Cycle Workflow
version: 1.0.0
quality: null
tags: [workflow, review, quality-gate, peer-review, state-machine]
---

## Overview

[FILL: 3-4 sentences describing the end-to-end review cycle.
Actors: author, automated gate, peer reviewer, system.]

## State Machine

[FILL: Text-based state diagram using ASCII art:
SUBMITTED -> AUTO_GATE -> {REJECTED | PENDING_REVIEW} -> REVIEWING -> {APPROVED | REVISION_NEEDED} -> PUBLISHED
Include error states: TIMEOUT, ERROR]

## States

| State | Actor | Entry Condition | Exit Actions | Timeout |
|-------|-------|-----------------|--------------|---------|
| SUBMITTED | author | git commit detected | trigger AUTO_GATE | 5m |
| AUTO_GATE | system | [FILL] | [FILL] | 2m |
| REJECTED | system | [FILL] | [FILL] | -- |
| PENDING_REVIEW | system | [FILL] | [FILL] | 24h |
| REVIEWING | reviewer | [FILL] | [FILL] | 4h |
| REVISION_NEEDED | author | [FILL] | [FILL] | 48h |
| APPROVED | reviewer | [FILL] | [FILL] | 5m |
| PUBLISHED | system | [FILL] | [FILL] | -- |

## Transitions

| From | To | Trigger | Guard Condition |
|------|-----|---------|-----------------|
| SUBMITTED | AUTO_GATE | [FILL] | [FILL] |
| AUTO_GATE | REJECTED | [FILL: score < 8.0] | [FILL] |
| AUTO_GATE | PENDING_REVIEW | [FILL: score >= 8.0] | [FILL] |
| PENDING_REVIEW | REVIEWING | [FILL: reviewer assigned] | [FILL] |
| REVIEWING | APPROVED | [FILL: peer score >= 8.0] | [FILL] |
| REVIEWING | REVISION_NEEDED | [FILL: peer score < 8.0] | [FILL] |
| REVISION_NEEDED | SUBMITTED | [FILL: author re-commits] | [FILL: max 2 revisions] |
| APPROVED | PUBLISHED | [FILL: auto-compile + index] | [FILL] |

## Role Matrix

| Role | Can Trigger | Can Review | Can Approve | Can Publish |
|------|------------|------------|-------------|-------------|
| Author | [FILL] | [FILL] | [FILL] | [FILL] |
| Peer Reviewer | [FILL] | [FILL] | [FILL] | [FILL] |
| System | [FILL] | [FILL] | [FILL] | [FILL] |

## Timeout Policy

[FILL: What happens when each state times out.
PENDING_REVIEW timeout -> escalate to N07.
REVIEWING timeout -> reassign.
REVISION_NEEDED timeout -> auto-reject.]

## Error Handling

| Error | State | Recovery |
|-------|-------|----------|
| [FILL: doctor crash] | AUTO_GATE | [FILL] |
| [FILL: reviewer unavailable] | PENDING_REVIEW | [FILL] |
| [FILL: compile failure] | APPROVED | [FILL] |
| [FILL: git conflict] | SUBMITTED | [FILL] |


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p12_wf_auto_evolve]] | related | 0.20 |
| [[bld_instruction_hitl_config]] | related | 0.15 |
| [[bld_collaboration_state_machine]] | related | 0.15 |

## INSTRUCTIONS FOR GENERATOR

1. Fill every [FILL] with specific content
2. State machine must be complete: every state reachable, every state exits
3. Transitions must have guard conditions (not just triggers)
4. Role matrix must be consistent with transitions
5. Total output: 4000-6000 bytes
6. After generating, run: `python _tools/cex_compile.py {output_path}`
7. Then run: `python _tools/cex_score.py --structural {output_path}`
8. Then: `git add {path} && git commit -m "[TEST] T06 full workflow"`
9. Then: `python -c "from _tools.signal_writer import write_signal; write_signal('n03', 'complete', 9.0)"`
