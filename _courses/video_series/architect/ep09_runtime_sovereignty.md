---
id: ep09_architect_runtime_sovereignty
kind: course_module
pillar: P05
nucleus: n04
title: "Runtime Sovereignty -- The CTO's Multi-Runtime Imperative"
version: 1.0.0
quality: null
tier: architect
language: en
module_number: 9
course: cexai_video_series
domain: multi_runtime
difficulty: advanced
duration_minutes: 10
format: video_10min
episode: 9
series: architect
concept: multi_runtime
analogy_set: [multi_cloud, data_sovereignty, vendor_risk_management]
bloom_levels: [Analyze, Evaluate]
content_format: [video, text]
cohort_mode: self_paced
instructor_led: false
kirkpatrick_level: 3
scorm_version: "none"
xapi_enabled: false
wcag_level: AA
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
prerequisites: [ep02_architect_8f_pipeline]
tldr: "Ep09 Architect: Runtime sovereignty reframes multi-runtime as a procurement and compliance imperative. Switching cost near zero when the brain lives in your git repo."
learning_outcomes:
  - id: lo01
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze AI vendor lock-in surface across prompts, data, workflows, and compliance posture to quantify switching cost."
  - id: lo02
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate runtime sovereignty as a procurement negotiation lever against AI vendors using switching cost reduction as evidence."
  - id: lo03
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate your organization's AI stack against the four-dimension sovereignty audit and prioritize remediation."
assessment_items:
  - id: a01
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo01
    prompt: "A competitor migrated from OpenAI to Gemini in 48 hours. Identify 3 architectural decisions that made this possible and 2 lock-in vectors they must have eliminated first."
  - id: a02
    type: scenario
    bloom_level: Evaluate
    outcome_ref: lo02
    prompt: "Your AI vendor raises prices 40% at renewal. Using the sovereignty framework, outline your negotiation position and the fallback you invoke if talks fail."
  - id: a03
    type: audit_task
    bloom_level: Evaluate
    outcome_ref: lo03
    prompt: "Score your stack on: (1) knowledge portability, (2) provider dependency surface, (3) offline execution, (4) compliance residency. Score 0-3 each. Identify highest-risk gap and propose remediation."
tags: [course_module, video, architect, multi_runtime, sovereignty, vendor_risk, procurement, compliance, cto]
related:
  - "[[ep02_architect_8f_pipeline]]"
  - "[[ep09_driver_multi_runtime]]"
  - "[[ep09_mechanic_multi_runtime]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[p05_cm_ep10_build_your_jarvis]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Ep 9 of 10. Architect tier. Prereq: Ep02 Architect. Bloom: Analyze -> Evaluate.
Target: CTO or procurement lead managing AI vendor risk. This episode reframes
runtime portability from an engineering feature into a board-level strategic posture.

## [0:00-0:30] HOOK

[VISUAL: Vendor email. Subject: "Pricing update effective next quarter."]

Your AI provider raises prices 40%. Can you switch by Friday?

[VISUAL: Two columns -- "Vendor-locked" vs "Sovereign."]

Most organizations cannot answer that. This episode ensures yours can -- and
leverages that capability before the email arrives.

## [0:30-1:30] PROBLEM

[Tone: analytical. CTO-register.]
[VISUAL: Four lock-in vectors appear sequentially.]

**Prompt dependency.** System prompts, chains, and templates tuned to one
provider's API surface. Migration means unpredictable regressions.

**Data residency.** Embeddings and fine-tune datasets on a vendor's servers.
GDPR Article 46, LGPD, and sector regulations restrict cross-border transfer.
When the provider is the only option, compliance is not a choice -- it is a
hostage situation.

**Workflow coupling.** Orchestration and evaluation wired to provider SDKs.
Switching cost is not one API call -- it is 18 months of integrations.

**Negotiation asymmetry.** A vendor who knows you cannot switch has no incentive
to compete on price, SLA, or data governance.

[VISUAL: "Lock-in is a procurement problem, not a technical one."]

## [1:30-3:00] CONCEPT

[Tone: architectural. Analogy-driven.]

**Multi-cloud posture.** Mature cloud strategy means portable workloads: same
Terraform, different provider. Runtime sovereignty applies the same discipline to
AI. The brain -- knowledge, pipeline, quality gates -- lives in your git repo.
The provider processes tokens; it does not store intelligence.

**Data sovereignty parallel.** GDPR forced organizations to audit where personal
data lives and who controls it. Runtime sovereignty applies the same audit to AI
knowledge assets: where do your prompts live, who controls your embeddings, can
artifacts be audited independent of a vendor console?

**Vendor risk management.** Single-source procurement is a risk management failure.
Approved vendor lists, dual-source requirements, and contractual switching clauses
exist because concentration creates leverage asymmetry. Runtime sovereignty is the
AI equivalent of a qualified second source.

[VISUAL: "One YAML file. One line change. Full provider swap."]

All provider coupling in CEXAI lives in one config file. The knowledge base --
300+ artifact types, quality gates, 8F pipeline -- is provider-agnostic by design.

## [3:00-5:00] DEMO

[Tone: concrete. Show the business scenario, not the internals.]
[VISUAL: YAML file left, terminal right.]

**Scenario: pricing email received Friday 17:00.**

Step 1. Edit `nucleus_models.yaml`. Change primary provider for affected nuclei.
[VISUAL: Three lines change. 90 seconds elapsed.]

Step 2. Run `cex_doctor.py`. Quality gates re-execute against the new backend.
[VISUAL: Green. All gates pass. Same artifact scores.]

Step 3. Existing artifacts -- knowledge cards, evaluation rubrics, agent specs --
unchanged. Every deliverable produced over 18 months: still in git. Still valid.

[VISUAL: "Zero artifacts lost. Zero rebuilds. One config change."]

Board update Monday: provider migration complete, zero service disruption, $X saved.

The vendor pricing email reads differently when you have a tested fallback ready.

## [5:00-7:00] DEEP DIVE

[Tone: procurement-strategic.]

### Negotiation Leverage

| Capability | Without sovereignty | With sovereignty |
|---|---|---|
| Price negotiation | Accept or rebuild | Switch in 48h |
| SLA demands | Limited leverage | Backed by tested fallback |
| Data governance | Vendor-defined | Negotiable |
| Contract term | Long (trapped) | Short (risk reduced) |

"We prefer you, for now" -- that shift is worth documenting in every AI
procurement review. Credible alternatives change term sheets.

### Compliance Posture

GDPR, LGPD, HIPAA, FedRAMP converge on: where is the data, who controls it,
can you audit it independently?

CEXAI answer: every artifact is a `.md` file in your git repo. Audit trail is
`git log`. Access control is your IAM. Data residency is wherever you host --
on-premises, sovereign cloud, or air-gapped. Ollama closes the final gap: models
run locally, no API call crosses the network boundary.

### Sovereignty Stack

| Layer | Sovereign form | Risk if absent |
|---|---|---|
| Knowledge assets | Git repo you control | Vendor data loss |
| Pipeline | 8F (provider-agnostic) | API deprecation |
| Config surface | nucleus_models.yaml | Hardcoded coupling |
| Fallback execution | Local Ollama | Total outage |
| Audit trail | Git history | Compliance gap |

## [7:00-8:30] EXERCISE

[Tone: executive. Rubric as decision tool.]
[VISUAL: Audit grid as dimensions are named.]

**Sovereignty Audit. Score 0-3 per dimension.**

**1. Knowledge portability.** Artifacts in version control you own?
Re-runnable without vendor console?

**2. Provider dependency surface.** Integration points documented? Bounded?

**3. Offline / alternative execution.** Fallback tested in production?
Can any workload run without a live cloud API?

**4. Compliance residency.** Per jurisdiction: can you prove AI-processed data
stayed within the regulated boundary without relying on a vendor portal?

[VISUAL: 0-4 = Exposed. 5-8 = Partial. 9-12 = Sovereign.]

**Assignment:** Complete this before your next vendor contract review.
Scores below 8 belong in your risk register.

## [8:30-9:30] RECAP

[VISUAL: Three executive bullets.]

**1. Sovereignty is a procurement posture.**
When switching cost is near zero, you negotiate from strength. One config file,
48-hour switch window, zero artifact loss -- that is the leverage position.

**2. AI and data sovereignty converge.**
GDPR-era questions apply directly: who controls the knowledge? If the answer is
"our git repo," you can answer any auditor. If it is "our vendor's console,"
you have a compliance gap that belongs on the risk register.

**3. Run the four-dimension audit before the next renewal.**
Knowledge portability. Provider dependency surface. Offline execution. Compliance
residency. Below 8: risk item. Above 8: negotiation asset.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Sovereignty is demonstrated with a working fallback, a clean audit trail, and a
contract you can walk away from.

Run the audit. Add the fallback. Star the repo.

Episode 10: 8F + seven nuclei + multi-runtime = your JARVIS in ten minutes.
github.com/GatoaoCubo/cex -- link in description.

## Accessibility Notes

- 4.5:1 contrast minimum (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only signals in audit rubric (WCAG 1.4.1)
- Table headers use scope for screen reader navigation
- Speaker notes: production-only, never displayed

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|---|---|---|
| L1 Reaction | 3-question in-player survey (relevance, clarity, applicability) | End of video |
| L2 Learning | Items a01-a03 (Analyze + Evaluate) | Immediately after |
| L3 Behavior | "Sovereignty audit completed and added to risk register?" | 30 days |
| L4 Results | Vendor contract terms delta at next renewal | Renewal cycle |

## Related Artifacts

| Artifact | Relationship | Score |
|---|---|---|
| [[ep02_architect_8f_pipeline]] | upstream (prerequisite) | 0.72 |
| [[ep09_driver_multi_runtime]] | sibling (driver tier) | 0.68 |
| [[ep09_mechanic_multi_runtime]] | sibling (mechanic tier) | 0.65 |
| [[p01_kc_8f_pipeline]] | related | 0.50 |
| [[p05_cm_ep10_build_your_jarvis]] | downstream | 0.55 |
| [[n00_course_module_manifest]] | related | 0.31 |
