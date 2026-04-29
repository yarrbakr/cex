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
    prompt: "A competitor migrated OpenAI to Gemini in 48 hours. Identify 3 architectural decisions that enabled this and 2 lock-in vectors they must have eliminated."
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

Ep 9/10. Architect tier. Target: CTO managing AI vendor risk. Runtime
portability reframed as board-level procurement posture.

## [0:00-0:30] HOOK

[VISUAL: Vendor email. Subject: "Pricing update effective next quarter."]

Your AI provider raises prices 40%. Can you switch by Friday?

[VISUAL: "Vendor-locked" vs "Sovereign."]

This episode ensures you can -- and leverages that before the email arrives.

## [0:30-1:30] PROBLEM

[VISUAL: Four lock-in vectors.]

**Prompt dependency.** Prompts tuned to one API surface -- migration means
unpredictable regressions across every chain.

**Data residency.** Embeddings on vendor servers. GDPR Art. 46, LGPD restrict
cross-border transfer. Single provider = compliance hostage.

**Workflow coupling.** Orchestration wired to provider SDKs. Switching cost
is 18 months of integrations, not one API call.

**Negotiation asymmetry.** Vendor who knows you cannot leave has no incentive
to compete on price, SLA, or governance.

[VISUAL: "Lock-in is a procurement problem, not a technical one."]

## [1:30-3:00] CONCEPT

**Multi-cloud posture.** Same Terraform, different provider. Runtime sovereignty
applies this to AI. The brain lives in git; the provider processes tokens.

**Data sovereignty parallel.** GDPR forced audits of where data lives. Apply
the same to AI: where do prompts live, who controls embeddings, can artifacts
be audited without a vendor portal?

**Vendor risk management.** Single-source = leverage asymmetry. Runtime
sovereignty = maintain a viable qualified second source.

[VISUAL: "One YAML file. One line change. Full provider swap."]

All coupling in one config. 300+ artifact types, quality gates, 8F pipeline
-- provider-agnostic by design.

## [3:00-5:00] DEMO

[VISUAL: YAML file left, terminal right.]

**Scenario: pricing email received Friday 17:00.**

Step 1. Edit `nucleus_models.yaml`. Change provider. [VISUAL: 90 seconds.]

Step 2. `cex_doctor.py`. Gates re-execute. [VISUAL: Green. Same scores.]

Step 3. All artifacts unchanged. 18 months of work: still in git. Still valid.

[VISUAL: "Zero artifacts lost. Zero rebuilds. One config change."]

Board update Monday: migration complete, zero disruption, $X saved.

## [5:00-7:00] DEEP DIVE

| Capability | Without sovereignty | With sovereignty |
|---|---|---|
| Price negotiation | Accept or rebuild | Switch in 48h |
| SLA demands | Limited leverage | Tested fallback |
| Data governance | Vendor-defined | Negotiable |
| Contract term | Long (trapped) | Short (risk reduced) |

**Compliance.** GDPR, LGPD, HIPAA, FedRAMP converge: where is data, who
controls it? CEXAI: `.md` in git. Audit = `git log`. Residency = your host.
Ollama closes the gap: models run locally, no API crosses the boundary.

| Layer | Sovereign form | Risk if absent |
|---|---|---|
| Knowledge | Git repo you control | Vendor data loss |
| Pipeline | 8F (provider-agnostic) | API deprecation |
| Config | nucleus_models.yaml | Hardcoded coupling |
| Fallback | Local Ollama | Total outage |
| Audit | Git history | Compliance gap |

## [7:00-8:30] EXERCISE

[VISUAL: Audit grid.]

**Sovereignty Audit. Score 0-3 per dimension.**

**1. Knowledge portability.** Artifacts in version control you own?

**2. Provider dependency surface.** Integration points documented? Bounded?

**3. Offline execution.** Fallback tested in production?

**4. Compliance residency.** Can you prove data stayed within regulated
boundary without a vendor portal?

[VISUAL: 0-4 = Exposed. 5-8 = Partial. 9-12 = Sovereign.]

Complete before next vendor review. Below 8: risk register.

## [8:30-9:30] RECAP

[VISUAL: Three bullets.]

**1.** Switching cost near zero = negotiating from strength. One config,
48-hour window, zero artifact loss.

**2.** AI and data sovereignty converge. "Our git repo" = auditor-ready.
"Vendor console" = compliance gap.

**3.** Run the audit before renewal. Below 8: risk item. Above 8: asset.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Run the audit. Add the fallback. Star the repo. Episode 10: build JARVIS.

## Accessibility Notes

- 4.5:1 contrast (WCAG 2.2 AA). Captions required (WCAG 1.2.2).
- No color-only signals (WCAG 1.4.1). Tables scoped for screen readers.

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|---|---|---|
| L1 | 3-question survey | End of video |
| L2 | Items a01-a03 | After video |
| L3 | "Audit in risk register?" | 30 days |
| L4 | Vendor contract terms delta | Next renewal |

## Related Artifacts

| Artifact | Relationship | Score |
|---|---|---|
| [[ep02_architect_8f_pipeline]] | prerequisite | 0.72 |
| [[ep09_driver_multi_runtime]] | sibling | 0.68 |
| [[ep09_mechanic_multi_runtime]] | sibling | 0.65 |
| [[p05_cm_ep10_build_your_jarvis]] | downstream | 0.55 |
| [[p01_kc_8f_pipeline]] | related | 0.50 |
| [[n00_course_module_manifest]] | related | 0.31 |
