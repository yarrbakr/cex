---
id: p08_wf_code_review
kind: workflow
title: Code Review Workflow
version: 1.0.0
quality: null
tags: [workflow, code-review, approval]
related:
  - n04_qg_knowledge
  - bld_memory_lifecycle_rule
  - bld_collaboration_quality_gate
  - bld_architecture_state_machine
  - p11_qg_n03_primary
  - p11_qg_enum_def
  - p12_wf_auto_review
  - p01_kc_quality_gates
  - bld_memory_quality_gate
  - bld_knowledge_card_state_machine
---

## Overview

Collaborative code review workflow with explicit gate semantics.
States are immutable transitions: a PR cannot skip a state, and every transition
has a guard that must evaluate `true` before the transition fires.

```
Draft -- (push commits) --> Review
Review -- (gates pass + 2 approvals) --> Approved
Review -- (any gate fails) --> Draft
Approved -- (merge clicked, no new commits) --> Merged
```

## States

| State | Owner | Entry condition | Exit condition |
|-------|-------|----------------|----------------|
| **Draft** | Author | PR opened | At least one commit pushed |
| **Review** | Bot + reviewers | All gates queued | All gates resolved (pass or fail) |
| **Approved** | Reviewers | All hard gates pass + >= 2 approvals + 0 unresolved threads | Merge button clicked |
| **Merged** | Bot | Squash-merge succeeded | -- (terminal) |

## Transitions

| From     | To       | Trigger             | Guard (must hold)                          |
|----------|----------|---------------------|--------------------------------------------|
| Draft    | Review   | Push commits        | branch builds locally                      |
| Review   | Approved | Gates evaluated     | CI green AND >= 2 approvals AND 0 changes-requested |
| Review   | Draft    | Gate failure OR new push | author needs to address feedback      |
| Approved | Merged   | Click merge         | head_sha unchanged since approval          |

## Hard Gates (block transition Review -> Approved)

| Gate | Tool | Pass condition |
|------|------|---------------|
| Lint | ruff/eslint | exit 0 |
| Type check | mypy/tsc | exit 0 |
| Unit tests | pytest/jest | exit 0, coverage >= 80% |
| Security | bandit/semgrep | 0 CRITICAL findings |
| ASCII compliance | cex_sanitize.py --check | exit 0 |
| Frontmatter | cex_doctor.py | 0 FAIL |

## Anti-Patterns

- Approving while gates are still red (use auto-approve only when gates pass)
- Force-pushing to a branch in Approved state (re-triggers Draft -> Review automatically)
- Merging with unresolved threads (the guard `0 unresolved threads` exists to prevent this)


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[n04_qg_knowledge]] | related | 0.23 |
| [[bld_memory_lifecycle_rule]] | related | 0.21 |
| [[bld_collaboration_quality_gate]] | related | 0.21 |
| [[bld_architecture_state_machine]] | related | 0.21 |
| [[p11_qg_n03_primary]] | related | 0.20 |
| [[p11_qg_enum_def]] | related | 0.19 |
| [[p12_wf_auto_review]] | sibling | 0.19 |
| [[p01_kc_quality_gates]] | related | 0.19 |
| [[bld_memory_quality_gate]] | related | 0.19 |
| [[bld_knowledge_card_state_machine]] | related | 0.19 |
