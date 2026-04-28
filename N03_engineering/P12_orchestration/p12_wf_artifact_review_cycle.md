---
id: p12_wf_artifact_review_cycle
kind: workflow
pillar: P12
nucleus: N03
title: Workflow - Artifact Review Cycle
version: 1.0
quality: null
tags: [review-cycle, quality-assurance, orchestration, peer-review]
---

## Overview

This workflow orchestrates a peer review cycle for CEX artifacts. It enforces quality gates, assigns reviewers from different nuclei, and automates approval/rejection with constructive feedback.

## State Machine (Text Diagram)

```
[AUTHOR_SUBMITTED]
        |
        v
[AUTOMATED_GATE]
    /         \
   /           \
FAIL/SCORE<8.0  PASS/SCORE>=8.0
  |               |
  v               v
[REJECTED]   [PEER_REVIEW_ASSIGNED]
  |               |
  |               v
  |        [PEER_EVALUATING]
  |          /        \
  |      FAIL/PASS     FAIL/SCORE<8.0
  |        |            |
  |        |            v
  |        |       [RETURNED_TO_AUTHOR]
  |        |            |
  |        |            +---> [RESUBMITTED]
  |        |                      |
  |        |                      v (loop back to AUTOMATED_GATE)
  |        |
  v        v
[APPROVED] (SCORE>=8.0)
  |
  v
[COMPILING]
  |
  v
[PUBLISHED]
  |
  v
[COMPLETE]
```

## Step 1: Author Submits Artifact

**Trigger:** `git commit` with artifact file in staging area

**Conditions:**
- File matches pattern: `N0{1-7}_*/P{01-12}_*/*.md`
- Frontmatter present with required fields (id, kind, title, version)

**Action:**
- Webhook detects commit
- Extract artifact path + kind
- Log submission timestamp
- Transition to AUTOMATED_GATE

**Output:**
```
artifact_id: {id}
timestamp: {ISO8601}
author: {git_user}
kind: {kind}
status: SUBMITTED
```

**Timeout:** 30s
**Error Handling:** If webhook fails, manual trigger via CLI: `cex_review.py --submit {file}`

---

## Step 2: Automated Quality Gate

**Trigger:** SUBMITTED → AUTOMATED_GATE

**Conditions:**
- Artifact file readable
- YAML frontmatter valid

**Action:**
```bash
python _tools/cex_doctor.py check {artifact_file} 2>&1
python _tools/cex_score.py --structural {artifact_file} --output score.json
```

**Evaluation:**
- If density < 0.75: FAIL (structural issue)
- If score < 8.0: FAIL (quality below floor)
- Otherwise: PASS

**Output:**
```json
{
  "gate": "automated",
  "density": 0.87,
  "score": 8.2,
  "status": "PASS",
  "feedback": ["Minor: wikilink D3 unresolved"]
}
```

**Timeout:** 300s
**Error Handling:**
- If cex_doctor fails: print error + REJECT
- If score undefined: retry once

**Next State:** APPROVED (score>=8.0) or REJECTED (score<8.0)

---

## Step 3: Auto-Reject with Feedback (if score<8.0)

**Trigger:** AUTOMATED_GATE score < 8.0 → REJECTED

**Conditions:**
- Score < 8.0
- Feedback reason available

**Action:**
```bash
python _tools/cex_feedback_report.py --artifact {id} --reason QUALITY_FLOOR --score {score}
git commit -m "[AUTO-REJECT] {id}: score {score} < 8.0"
```

**Output to Author:**
```
Your artifact was not approved.
Automated Quality Gate: FAILED
Score: 7.2/10 (threshold: 8.0)

Feedback:
- Density: 0.78 (target: 0.85+)
- Missing section: Implementation Checklist
- 2 wikilinks unresolved

Please revise and resubmit.
```

**Timeout:** 60s
**Next State:** AUTHOR_REVISING (waiting for resubmission)

---

## Step 4: Assign Peer Reviewer (if score>=8.0)

**Trigger:** AUTOMATED_GATE score >= 8.0 → PEER_REVIEW_ASSIGNED

**Conditions:**
- Score >= 8.0
- Artifact kind identified
- Different nucleus available

**Action:**
```bash
python _tools/cex_assign_reviewer.py --artifact {id} --kind {kind} --exclude-nucleus {author_nucleus}
```

**Selection Logic:**
- Kind → pillar → select opposite nucleus (if N03 author, pick N01/N02/N04/N05/N06)
- Prefer nucleus with lowest current review load
- Assign 1 reviewer

**Output:**
```json
{
  "artifact_id": "{id}",
  "reviewer_nucleus": "N05",
  "deadline": "{ISO8601 +24h}",
  "rubric_to_use": "p07_sr_api_documentation_quality"
}
```

**Timeout:** 60s
**Error Handling:** If no reviewers available, queue for manual assignment
**Next State:** PEER_REVIEW_ASSIGNED

---

## Step 5: Peer Reviewer Evaluates

**Trigger:** PEER_REVIEW_ASSIGNED → PEER_EVALUATING

**Conditions:**
- Reviewer acknowledged assignment
- Reviewer nucleus ready

**Action:**
Reviewer runs (manual or automated):
```bash
python _tools/cex_score.py --full {artifact_file} --rubric {rubric_path} --reviewer {nucleus}
```

**Reviewer Criteria:**
- Apply full 5D scoring rubric (not just structural)
- Check wikilink targets exist
- Evaluate density + completeness
- Provide specific, actionable feedback

**Output:**
```json
{
  "peer_score": 8.7,
  "dimensions": {D1: 8, D2: 9, D3: 8, D4: 9, D5: 8},
  "feedback": ["Strong examples", "Consider expanding D5 maintenance section"],
  "decision": "APPROVE",
  "signed_by": "N05"
}
```

**Timeout:** 86400s (24 hours)
**Error Handling:**
- If timeout exceeded: escalate to N07 orchestrator
- If reviewer unavailable: reassign

**Next State:** APPROVED (score>=8.0) or RETURNED_TO_AUTHOR (score<8.0)

---

## Step 6: Return to Author (if peer score<8.0)

**Trigger:** PEER_EVALUATING score < 8.0 → RETURNED_TO_AUTHOR

**Conditions:**
- Peer score < 8.0
- Feedback provided

**Action:**
```bash
git commit -m "[PEER-FEEDBACK] {id}: {peer_nucleus} score {score}"
notify_author({id}, {feedback})
```

**Feedback Format:**
```
Peer Review: REQUEST CHANGES
Reviewer: N05_operations
Score: 7.5/10

Feedback:
- D3 Clarity: Add examples for edge cases
- D4 Structure: TOC missing
- Overall: Strong work; address these 2 items and resubmit

Resubmit by: {deadline +24h}
```

**Timeout:** 60s
**Next State:** RETURNED_TO_AUTHOR (await author resubmission)

---

## Step 7: Approve & Publish (if peer score>=8.0)

**Trigger:** PEER_EVALUATING score >= 8.0 → APPROVED

**Conditions:**
- Peer score >= 8.0
- Both automated + peer gates passed

**Action:**
```bash
python _tools/cex_compile.py {artifact_file}
python _tools/cex_index.py --add {artifact_file}
git commit -m "[APPROVED] {id}: score {score} by {reviewer_nucleus}"
echo "{id}" >> .cex/runtime/published.log
```

**Output:**
```
Artifact APPROVED and published.
ID: {id}
Score: 8.7/10
Reviewer: N05_operations
Timestamp: {ISO8601}
Published to: N00_genesis and all referencing indices
```

**Timeout:** 120s
**Error Handling:**
- If compile fails: rollback approval, return to REJECTED
- If index fails: manual intervention required

**Next State:** PUBLISHED

---

## Step 8: Complete & Signal

**Trigger:** PUBLISHED → COMPLETE

**Conditions:**
- All prior steps succeeded
- Artifact indexed

**Action:**
```bash
python -c "from _tools.signal_writer import write_signal; write_signal('review_cycle', 'complete', 9.0)"
git log --oneline -1 N03_engineering/P12_orchestration/p12_wf_artifact_review_cycle.md
```

**Output:**
```
Review cycle complete.
Artifact: {id}
Final Score: 8.7/10
Status: PUBLISHED
```

**Timeout:** 60s
**Next State:** COMPLETE (workflow terminated)

---

## Role Assignments

| Role | Nucleus | Responsibilities | Tools |
|------|---------|------------------|-------|
| **Author** | N03 (typical) | Submits artifact; revises based on feedback | git, text editor |
| **Automated Gate** | System | Runs cex_doctor + cex_score | cex_doctor.py, cex_score.py |
| **Peer Reviewer** | N01-N06 (opposite to author) | Evaluates completeness, accuracy, clarity | cex_score.py --full, rubric |
| **Orchestrator** | N07 | Assigns reviewers; escalates timeouts | cex_assign_reviewer.py, signal_writer.py |

---

## Related Artifacts

[[bld_orchestration_default]] -- Default orchestration patterns
[[p01_kc_workflow]] -- Workflow design best practices
[[p12_wf_auto_ship]] -- Related: automated shipping workflow
