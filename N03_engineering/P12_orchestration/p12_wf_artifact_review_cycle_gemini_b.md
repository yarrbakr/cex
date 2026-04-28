---
id: p12_wf_artifact_review_cycle
kind: workflow
title: Artifact Review Cycle Workflow
version: 1.0.0
quality: null
tags: [workflow, review, quality-gate, peer-review, state-machine]
---

## Overview

This workflow defines the process for reviewing and approving artifacts within the CEX system. It begins with author submission, followed by automated quality gating. Successful artifacts proceed to peer review, which can result in approval or a request for revisions. The cycle ensures artifacts meet quality standards before final publication. Key actors include the author, automated tools, peer reviewers, and the system itself.

## State Machine

```
+-----------+     +-----------+
| SUBMITTED | --> | AUTO_GATE |
+-----------+     +-----------+
     ^  |           |   ^
     |  |           |   | (score >= 8.0)
     |  |           |   |
     |  +-----------+   |
     |  (score < 8.0)   |
     |                  |
     |                  v
     |      +----------+     +----------------+     +-----------+
     +------| REJECTED |     | PENDING_REVIEW | --> | REVIEWING |
            +----------+     +----------------+     +-----------+
                                     ^    |               ^    |
                                     |    | (reviewer     |    | (peer score < 8.0)
                                     |    | assigned)    |    |
                                     |    v              |    v
                                     +-----------------+    +----------------+
                                                          | REVISION_NEEDED|
                                                          +----------------+
                                                                ^    |
                                                                |    | (author re-commits)
                                                                +----+


                                         +----------+
                                         | APPROVED |
                                         +----------+
                                              |
                                              v
                                         +-----------+
                                         | PUBLISHED |
                                         +-----------+

(Note: TIMEOUT and ERROR states are handled via policies and transitions, not explicitly drawn as separate nodes in this simplified ASCII diagram. Specific error states like GATE_ERROR, REVIEW_TIMEOUT, COMPILE_ERROR, etc., are managed during transitions and policy enforcement.)
```

## States

| State | Actor | Entry Condition | Exit Actions | Timeout |
|-------|-------|-----------------|--------------|---------|
| SUBMITTED | author | git commit detected | trigger AUTO_GATE | 5m |
| AUTO_GATE | system | artifact submitted via git commit | run `cex_doctor.py`, run `cex_score.py --structural` | 2m |
| REJECTED | system | score < 8.0 from AUTO_GATE | notify author, create issue for review, log rejection | -- |
| PENDING_REVIEW | system | AUTO_GATE passed (score >= 8.0) | assign peer reviewer (round-robin or based on availability), log assignment | 24h |
| REVIEWING | reviewer | reviewer assigned, artifact available for review | perform peer review using rubric, log review activity | 4h |
| REVISION_NEEDED | author | peer review score < 8.0 | notify author, provide reviewer feedback, log revision request | 48h |
| APPROVED | reviewer | peer review score >= 8.0 | trigger `cex_compile.py` for artifact, await compile status | 5m |
| PUBLISHED | system | compile successful, artifact indexed in repository | notify stakeholders of publication, log publication event | -- |

## Transitions

| From | To | Trigger | Guard Condition |
|------|-----|---------|-----------------|
| SUBMITTED | AUTO_GATE | git commit detected | commit is for an artifact, commit message adheres to conventions |
| AUTO_GATE | REJECTED | score calculation completed | score < 8.0 |
| AUTO_GATE | PENDING_REVIEW | score calculation completed | score >= 8.0 |
| PENDING_REVIEW | REVIEWING | reviewer assigned successfully | reviewer is available and has capacity |
| REVIEWING | APPROVED | peer review completed | peer score >= 8.0 |
| REVIEWING | REVISION_NEEDED | peer review completed | peer score < 8.0 |
| REVISION_NEEDED | SUBMITTED | author re-commits artifact | revision count < max revisions (e.g., 2) |
| APPROVED | PUBLISHED | artifact compilation successful | compile status is 'success', final artifact indexed |

## Role Matrix

| Role | Can Trigger | Can Review | Can Approve | Can Publish |
|------|------------|------------|-------------|-------------|
| Author | SUBMITTED | NO | NO | NO |
| Peer Reviewer | NO | REVIEWING | APPROVED | NO |
| System | AUTO_GATE, PENDING_REVIEW, REJECTED, PUBLISHED | NO | NO | PUBLISHED |

## Timeout Policy

- **PENDING_REVIEW timeout**: If 24h passes without reviewer assignment, escalate to N07 orchestrator for manual intervention or reassignment.
- **REVIEWING timeout**: If 4h passes without review completion, reassign the artifact to a different peer reviewer.
- **REVISION_NEEDED timeout**: If 48h passes without author re-committing, the artifact is automatically rejected and a new submission is required.

## Error Handling

| Error | State | Recovery |
|-------|-------|----------|
| `cex_doctor.py` crash | AUTO_GATE | Mark AUTO_GATE as ERROR state, notify system admin and relevant nucleus (N07), log error details. |
| Reviewer unavailable/unresponsive | PENDING_REVIEW | Reassign artifact to a new peer reviewer from the pool, log event, and potentially escalate if assignment fails repeatedly. |
| `cex_compile.py` failure | APPROVED | Transition to REJECTED state, notify author and system admin, log compilation errors. |
| Git conflict during submission | SUBMITTED | Notify author of the conflict, mark the submission as BLOCKED until manual resolution, log the conflict. |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p12_wf_auto_evolve]] | related | 0.20 |
| [[bld_instruction_hitl_config]] | related | 0.15 |
| [[bld_collaboration_state_machine]] | related | 0.15 |
