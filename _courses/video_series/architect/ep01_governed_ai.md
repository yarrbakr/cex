---
id: ep01_architect_governed_ai
kind: course_module
pillar: P05
nucleus: n04
title: "Infrastructure for Governed AI"
version: 1.0.0
quality: null
tier: architect
language: en
module_number: 1
course: cexai_video_series
domain: enterprise_ai_governance
difficulty: advanced
duration_minutes: 10
format: video_10min
content_format: [video, text, interactive]
bloom_levels: [Analyze, Evaluate, Create]
episode: 1
series: architect
concept: what_is_cexai
analogy_set: [enterprise_architecture, governance_framework, investment_thesis]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
kirkpatrick_level: 3
prerequisites: []
tldr: "CEXAI = governed AI infrastructure: typed, auditable, sovereign. Ep01: architecture diagram, 56:1 TCO model, compliance audit exercise for CTOs."
learning_outcomes:
  - id: lo01
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze five enterprise risk vectors of untyped AI and map each to a CEXAI control."
  - id: lo02
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate build-vs-buy for an AI knowledge layer using the CEXAI TCO model."
  - id: lo03
    verb: Create
    bloom_level: Create
    statement: "Create a one-page audit brief estimating AI knowledge loss for the previous quarter."
assessment_items:
  - id: a01
    type: analysis
    bloom_level: Analyze
    outcome_ref: lo01
    prompt: "Map five risk vectors to CEXAI controls. Which two share a primary control?"
  - id: a02
    type: evaluation
    bloom_level: Evaluate
    outcome_ref: lo02
    prompt: "50-engineer org: 8h/wk re-prompting at $120/hr. Annual loss? Does $22K integration justify?"
  - id: a03
    type: create
    bloom_level: Create
    outcome_ref: lo03
    prompt: "Draft a CFO-ready AI knowledge audit: sessions/wk, captured, lost, recovery cost."
tags: [course_module, architect, governance, roi, cexai, cto]
related:
  - "[[ep01_driver_what_is_cexai]]"
  - "[[ep01_mechanic_typed_knowledge_layer]]"
  - "[[kc_intelligence_as_digital_asset]]"
  - "[[pitch_deck_intelligence_as_asset]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Architect Ep01. Bloom floor: Analyze. Driver = value prop. Mechanic =
typed layer. This = enterprise governance: controls, TCO, compliance,
asset thesis. No prior CEXAI knowledge assumed.

## [0:00-0:30] HOOK

[VISUAL: Black screen. Text: "Your AI spend is a liability. Here is how
to make it an asset."]

Your team runs hundreds of AI sessions a week. Every analysis. Every
decision draft. Every competitive brief.

[VISUAL: Session counter ticks up. Then blank.]

Where does it go?

[VISUAL: Stat card -- "Organizations capture less than 20% of LLM value."]

[Speaker note: hold two seconds. Board-level number. Let the CTO feel it.]

That is not a tooling problem. That is an infrastructure gap.

## [0:30-1:30] PROBLEM

[VISUAL: Table builds row by row. Audit Exposure column highlights red.]

| Risk Vector | Audit Exposure |
|-------------|---------------|
| Shadow AI | GDPR/HIPAA trail absent |
| Knowledge silos | Non-transferable on attrition |
| Compliance gap | SOC 2 / ISO 27001 fail |
| Vendor lock-in | Negotiating leverage: zero |
| Attrition loss | Onboarding cost: 6-12 months |

These are infrastructure risks you already manage in every other domain.
AI is the last one without a governance layer.

## [1:30-3:00] CONCEPT

[VISUAL: Three-layer stack -- animated build.]

```
+----------------------------------+
|  AI CONSUMERS (apps, decisions) |
+----------------------------------+
|  CEXAI GOVERNED KNOWLEDGE LAYER  |
+----------------------------------+
|  LLM PROVIDERS (any runtime)    |
+----------------------------------+
```

[Speaker note: "The middle layer is the gap in every enterprise stack.
Policy cannot fill it. Only infrastructure can."]

| Property | Governance value |
|----------|-----------------|
| Typed (301 kinds) | Query, compose, validate |
| Versioned (git) | Author + timestamp = audit trail |
| Auditable | SOC 2 evidence at write time |
| Sovereign | Provider switch = config change |

Sovereign is the decision that cannot be undone. A single-provider API
strategy does not own its intelligence layer.

## [3:00-5:00] DEMO

[VISUAL: Left: ungoverned. Right: CEXAI governed.]

**Ungoverned:** Team -> ChatGPT -> text file -> Slack -> forgotten.

**CEXAI governed:**
```
Intent -> 8F Pipeline -> typed artifact -> git commit
              |               |                 |
         F1 CONSTRAIN    F7 GOVERN         lineage_record
```

[VISUAL: Frontmatter block -- governance fields highlighted.]

```yaml
kind: knowledge_card  pillar: P01
quality: null         # peer gate -- never self-scored
```

[VISUAL: cex_doctor.py -- "Gates: 10/10 PASS."]

Governance is mechanical, not policy-dependent. Pre-commit hook blocks
non-compliant output. Infrastructure does not require humans to remember.

## [5:00-7:00] DEEP DIVE

[VISUAL: ROI model. Dark background.]

**Annual knowledge-loss (50-engineer org):**

| Loss | Annual |
|------|--------|
| Re-prompting overhead | $998K |
| Attrition rebuild | $188K |
| Compliance remediation | $50K |
| **Total** | **~$1.24M** |

**CEXAI Year 1:** $22,080 total ($0 license + integration + maintenance).

[VISUAL: Bar chart -- red $1.24M vs green $22K. Hold 3 seconds.]

[Speaker note: do not read the numbers. 56:1 ratio. Let the audience
calculate. Silence is the proof.]

ROI: 56:1 year one. Break-even: week 3.

**Asset thesis.** CEXAI repo = intangible asset (ASC 350 / IAS 38).
Software depreciates. Typed knowledge appreciates per commit.
Acquirer inherits decision logic, not just headcount.

## [7:00-8:30] EXERCISE

[VISUAL: "Audit: What Did Your Org Lose This Quarter?"]

Open your last 90 days. Four questions:

**1. Volume:** (sessions/day) x (engineers) x 65 days.
**2. Capture rate:** % of sessions producing a typed, versioned artifact.
**3. Loss:** (1 - capture rate) x volume x avg session value.
**4. Compliance surface:** How many sessions touched customer data,
competitive intel, or financials? Those are unaudited AI decisions.

[VISUAL: Four-row table. Blank cells. Holds 10 seconds.]

[Speaker note: question four triggers immediate action. Data-in-AI is a
regulatory surface in every jurisdiction. The CTO and CISO will disagree
on the answer. That disagreement is the infrastructure gap.]

Fill this in before Episode 2. Any surprising number is the business case.

## [8:30-9:30] RECAP

[VISUAL: Three bullets. Dark background. One at a time.]

**1.** Untyped AI = infrastructure liability. Five vectors. Measurable.

**2.** CEXAI = middle layer: typed, git audit trail, mechanical governance,
provider-sovereign. 301 kinds. MIT.

**3.** 56:1 ROI at 50-engineer scale. The cost is already on your P&L.
You have not counted it yet.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Architecture diagram and TCO model in the repo. Fork it. Run
cex_doctor.py. The audit numbers will be real.

[VISUAL: "CEXAI Architect Certification -- Episode 4."]

Certification: governed stack design, compliance mapping, ROI modelling,
capstone board proposal. github.com/GatoaoCubo/cex -- MIT. Ep 2 next.

## Accessibility Notes

- 4.5:1 contrast (WCAG 2.2 AA, SC 1.4.3); captions required (WCAG 1.2.2)
- No color-only signals; compliance states use label + color (WCAG 1.4.1)
- ROI chart: values labeled numerically, not height-only

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 | Survey: "Did the TCO model match your reality?" | End |
| L2 | Assessment items a01-a03 | Immediately after |
| L3 | "Did you complete the quarterly audit?" | 30 days |
| L4 | Typed artifact count delta + compliance surface | 90 days |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ep01_driver_what_is_cexai]] | sibling | 0.85 |
| [[ep01_mechanic_typed_knowledge_layer]] | sibling | 0.82 |
| [[kc_intelligence_as_digital_asset]] | upstream | 0.75 |
| [[pitch_deck_intelligence_as_asset]] | upstream | 0.68 |
| [[p01_kc_8f_pipeline]] | downstream | 0.62 |
| [[n00_course_module_manifest]] | related | 0.31 |
