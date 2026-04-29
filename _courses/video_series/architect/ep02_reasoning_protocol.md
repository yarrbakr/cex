---
id: ep02_architect_reasoning_protocol
kind: course_module
pillar: P05
nucleus: n04
title: "Mandatory Reasoning Protocol -- Auditable AI for Executive Governance"
version: 1.0.0
quality: null
tier: architect
language: en
module_number: 2
course: cexai_video_series
domain: 8f_pipeline
difficulty: advanced
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text]
bloom_levels: [Analyze, Evaluate]
episode: 2
series: architect
concept: 8f_pipeline
analogy_set: [sox_compliance, iso_9001, fda_process]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 3
instructor_led: false
prerequisites: [ep01_architect_cexai_typed_knowledge_system]
tldr: "8F as mandatory reasoning protocol: 8 auditable steps per AI call, maps to ISO 42001 + EU AI Act + SOC 2."
learning_outcomes:
  - id: lo01
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze an AI workflow against 8F gate sequence and identify steps lacking audit trail evidence."
  - id: lo02
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate an AI output for publication readiness using the H01-H10 hard gate checklist."
  - id: lo03
    verb: Critique
    bloom_level: Evaluate
    statement: "Critique the regulatory adequacy of a raw-LLM deployment against ISO 42001 Art. 6.1 and EU AI Act Art. 9."
assessment_items:
  - id: a01
    type: scenario_analysis
    bloom_level: Analyze
    outcome_ref: lo01
    prompt: "Team uses GPT-4 direct API. Outputs vary for identical inputs. Map to 8F trace. Name three missing functions and their evidence."
  - id: a02
    type: checklist_audit
    bloom_level: Evaluate
    outcome_ref: lo02
    prompt: "AI report: no frontmatter, quality: 9.5 self-scored. Apply H01-H10. List failing gates and severity."
  - id: a03
    type: short_essay
    bloom_level: Evaluate
    outcome_ref: lo03
    prompt: "150-word gap analysis: raw-LLM vs 8F-governed deployment under EU AI Act Article 9."
tags: [course_module, video, architect, 8f_pipeline, governance, compliance, audit_trail]
related:
  - "[[p01_kc_8f_pipeline]]"
  - "[[ep01_architect_cexai_typed_knowledge_system]]"
  - "[[ep03_architect_twelve_pillar_governance]]"
  - "[[p01_kc_cex_orchestration_architecture]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Ep02, Architect Series. CTOs, compliance officers, AI governance leads.
Argument: unauditable AI is regulatory debt. 8F converts every AI call into a
documented, gate-validated decision record. Analogies: SOX Sec. 302, ISO 42001, EU AI Act Art. 9.

## [0:00-0:30] HOOK

"Can you audit every AI decision your organization made last month?"
[3-second silence.]

Not reconstruct. Audit -- trace, timestamp, gate log, approver signature.
If no: compliance gap. Today we close it.

## [0:30-1:30] PROBLEM

SOX Sec. 302: CFOs certify controls catch material misstatements. Apply to AI.
Who signed off on the reasoning? What gate caught hallucinations? Nowhere.

ISO 9001: nonconformance log required -- failure documented, corrective action assigned.
Raw LLM: no log. EU AI Act Art. 9: risk management system required.
ISO 42001: documented AI controls mandatory. None satisfied by a chat session.

## [1:30-3:00] CONCEPT -- 8F as Mandatory Reasoning Protocol

| Function | Governance Purpose | Audit Evidence |
|----------|-------------------|---------------|
| F1 CONSTRAIN | Scope lock | kind, pillar, max_bytes logged |
| F2 BECOME | Role accountability | builder ISOs, identity confirmed |
| F3 INJECT | Provenance -- sources before generation | context bundle, match %, paths |
| F4 REASON | Documented plan | section plan, approach |
| F5 CALL | Tool inventory | tool manifest, reuse set |
| F6 PRODUCE | Single LLM call, bounded by prior state | bytes, density, model, ts |
| F7 GOVERN | Hard gates + scoring | gate log, structural_score, retries |
| F8 COLLABORATE | Permanent record | file path, git hash, signal |

F6 is the ONLY LLM step. Seven functions are deterministic with verifiable evidence.

## [3:00-5:00] DEMO -- 8F Trace as Compliance Artifact

```
F1: kind=knowledge_card, pillar=P01 [AUDIT] scope_lock: 2026-04-29T14:32:01Z
F3: 3 examples. Match: 78%. [AUDIT] provenance: f3_sources.json
F6: 3,840 bytes, density=0.88. [AUDIT] model: claude-sonnet-4-6 ts: 14:32:08Z
F7: H01-H10: all PASS. Score: 8.8/10. [AUDIT] gate_log: govern_20260429.json
F8: Committed: git sha 9a1c4f2. [AUDIT] permanent_record: git log --follow
```

H10 enforces `quality: null`. No self-scoring. Peer review assigns score.
CFO independence requirement -- enforced structurally.

## [5:00-7:00] DEEP DIVE -- Regulatory Mapping

| Regulation | Requirement | 8F Control |
|------------|-------------|-----------|
| ISO 42001 Art. 6.1 | Document AI objectives + scope | F1 scope_lock |
| ISO 42001 Art. 8.4 | Documented AI development process | F1-F8 full trace |
| EU AI Act Art. 9 | Risk management system | F7 gate log |
| EU AI Act Art. 13 | Transparency and traceability | F3 provenance + F8 git hash |
| SOC 2 CC6.1 | Logical access controls | F2 builder identity |
| SOX Sec. 302 | Material control certification | F7 gate log + quality floor |
| FDA 21 CFR 11 | Audit trail | F8 commit + signal + compile |

| Severity | Trigger | Action |
|----------|---------|--------|
| BLOCKING | Frontmatter missing, schema invalid | Halt. Logged. |
| HIGH | Quality < 8.0, compile broken | Block + one F6 retry. Logged. |
| MEDIUM | Size > soft cap, density 0.78-0.85 | Log + proceed. |

BLOCKING = AI material misstatement. Pipeline halts. Max two retries.

## [7:00-8:30] EXERCISE -- Gap Analysis

Four-question audit of your current AI deployment:

| # | Question | Evidence Required |
|---|----------|-----------------|
| 1. Scope lock (F1) | Every call declares output type before generation? | kind, schema, size constraint per call |
| 2. Provenance (F3) | Sources declared before LLM generates? | context bundle path, match score, timestamps |
| 3. Gate log (F7) | Output checked against hard gates before delivery? | pass/fail per gate, retry count, quality floor |
| 4. Permanent record (F8) | Output committed with traceable ID? | git hash, timestamp, model version |

| Gaps | Assessment | Next Step |
|------|-----------|-----------|
| 0 | Audit-ready | Extend to additional use cases |
| 1-2 | Partial governance | Add logging at missing stages |
| 3-4 | Uncontrolled AI | 8F adoption before next audit |

## [8:30-9:30] RECAP

**1. 8F produces a compliance artifact.** Seven deterministic functions. One LLM call.
Every function logs state. The log is the audit trail.

**2. Regulatory mapping is direct.** ISO 42001, EU AI Act Art. 9, SOC 2, FDA 21 CFR 11 --
each maps to an 8F control. Uncontrolled AI fails all four.

**3. quality: null is a governance primitive.** Self-scoring is an AI anti-pattern.
Peer-review-assigned scores satisfy the independence requirement for credible audit evidence.

## [9:30-10:00] CTA

Open source. Gate log format documented. github.com/GatoaoCubo/cex
Episode 3: 12-pillar domain model -- 301 artifact types. Ten minutes.

## Accessibility Notes

- 4.5:1 contrast minimum (WCAG 2.2 AA, SC 1.4.3)
- Closed captions on all video (WCAG 1.2.2)
- Table headers: scope="col" in HTML export (WCAG 1.3.1)
- No color-only signals; PASS/FAIL in text (WCAG 1.4.1)
- Terminal: monospace, 14px min, high-contrast

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 | 3-question survey (relevance, credibility, actionability) | End of video |
| L2 | Assessment items a01-a03 | Immediately after |
| L3 | Gap analysis applied to real deployment? | 30 days post |
| L4 | Compliance audit pass rate delta for cohort | 6-month close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_8f_pipeline]] | upstream source | 0.80 |
| [[ep01_architect_cexai_typed_knowledge_system]] | prerequisite | 0.68 |
| [[ep03_architect_twelve_pillar_governance]] | downstream | 0.60 |
| [[p01_kc_cex_orchestration_architecture]] | related | 0.44 |
| [[n00_course_module_manifest]] | related | 0.31 |
