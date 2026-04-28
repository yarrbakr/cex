---
id: p08_wf_code_review
kind: workflow
title: Code Review Workflow
version: 1.0.0
quality: null
tags: [workflow, code-review, approval]
---

## Overview

Collaborative code review workflow: draft PR -> automated checks -> human review -> approval -> merge.

## States

1. **Draft**: Create PR, assign reviewers
2. **Review**: Bot runs checks, gates evaluated
3. **Approved**: Gates pass, 2+ approvals, ready to merge
4. **Merged**: Squash and merge, deploy triggered

## Transitions

| From | To | Trigger | Condition |
|------|----|---------|-|----------|
| Draft | Review | Push commits | any |
| Review | Approved | All gates pass | CI green + 2 approvals |
| Approved | Merged | Click merge | No new changes |
| Review | Draft | Author push | Gate failure |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[workflow-builder]] | related | 0.40 |
