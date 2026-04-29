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
cohort_mode: self_paced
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
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 3
instructor_led: false
prerequisites: []
tldr: "CEXAI frames AI output as a governed intangible asset: typed, auditable, sovereign. Ep01 gives CTOs the architecture diagram, a TCO model, and a compliance audit exercise."
learning_outcomes:
  - id: lo01
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze five enterprise risk vectors of untyped AI output and map each to a CEXAI governance control."
  - id: lo02
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate the build-vs-buy decision for an AI knowledge layer using CEXAI's TCO model against internal tooling cost."
  - id: lo03
    verb: Create
    bloom_level: Create
    statement: "Create a one-page audit brief estimating organizational AI knowledge loss from the previous quarter."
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
tags: [course_module, video, architect, enterprise, governance, roi, cexai, cto]
related:
  - "[[ep01_driver_what_is_cexai]]"
  - "[[ep01_mechanic_typed_knowledge_layer]]"
  - "[[kc_intelligence_as_digital_asset]]"
  - "[[pitch_deck_intelligence_as_asset]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Architect Ep01. Audience: CTOs, VP Eng, AI leads. Bloom floor: Analyze.
Driver Ep01 = value prop. Mechanic Ep01 = typed layer. This episode =
enterprise governance: controls, TCO, compliance, asset thesis.

## [0:00-0:30] HOOK

[VISUAL: Black screen. Text fades: "Your AI spend is a liability. Here is
how to make it an asset."]

Your team runs dozens -- maybe hundreds -- of AI sessions a week. Every
analysis. Every decision draft. Every competitive brief.

[VISUAL: Session counter ticks up. Then blank.]

Where does it go?

[VISUAL: Stat card -- "Organizations capture less than 20% of LLM value."]

[Speaker note: hold the stat two full seconds. This is a board-level number.
Do not soften it. Let the CTO calculate their own 80% gap.]

That is not a tooling problem. That is an infrastructure gap.

## [0:30-1:30] PROBLEM

[VISUAL: Table builds row by row.]

Five governance failures in enterprise AI deployments:

| Risk Vector | Manifestation | Audit Exposure |
|-------------|--------------|----------------|
| Shadow AI | Ungoverned LLM use | GDPR/HIPAA trail absent |
| Knowledge silos | Insights in chat threads | Non-transferable on attrition |
| Compliance gap | No audit trail for AI decisions | SOC 2 / ISO 27001 fail |
| Vendor lock-in | Competence tied to one provider | Negotiating leverage: zero |
| Attrition loss | Senior context leaves with person | Onboarding cost: 6-12 months |

[VISUAL: Highlight Audit Exposure column -- red.]

These are not AI risks. They are infrastructure risks you already manage
in every other domain. AI is the last one without a governance layer.

## [1:30-3:00] CONCEPT

[VISUAL: Three-layer stack diagram -- animated build.]

```
+------------------------------------------+
|  AI CONSUMERS  (apps, agents, decisions) |
+------------------------------------------+
|  CEXAI GOVERNED KNOWLEDGE LAYER          |
+------------------------------------------+
|  LLM PROVIDERS  (Claude/GPT/Gemini)      |
+------------------------------------------+
```

[Speaker note: "The middle layer is the gap in every enterprise AI stack.
Policy cannot fill it. Only infrastructure can."]

| Property | Governance value |
|----------|-----------------|
| Typed (301 kinds) | Query, compose, validate -- no blobs |
| Versioned (git-native) | Author + timestamp + diff = audit trail |
| Auditable (quality_gate) | SOC 2 evidence at write time |
| Sovereign (4 runtimes) | Repo is yours; provider switch = config |

Sovereign cannot be undone later. Organizations that build on a single
provider's API do not own their intelligence layer.

## [3:00-5:00] DEMO

[VISUAL: Left: ungoverned stack. Right: CEXAI governed stack.]

**Ungoverned:** Team -> ChatGPT -> text file -> Slack -> forgotten.
No type. No audit surface. Not transferable.

**CEXAI governed:**
```
Intent -> 8F Pipeline -> typed artifact -> git commit
              |               |                 |
         F1 CONSTRAIN    F7 GOVERN         lineage_record
```

[VISUAL: Frontmatter block. Governance fields highlighted.]

```yaml
kind:    knowledge_card
pillar:  P01
quality: null        # peer gate -- never self-scored
created: "2026-04-29"
```

[VISUAL: cex_doctor.py -- "Gates: 10/10 PASS."]

Governance is mechanical, not policy-dependent. Pre-commit hook blocks
non-compliant output. Doctor rejects malformed artifacts. Infrastructure
does not require humans to remember the rules.

## [5:00-7:00] DEEP DIVE

[VISUAL: ROI model table. Dark background.]

**Annual knowledge-loss (50-engineer org):**

| Loss | Annual |
|------|--------|
| Re-prompting (200 sessions/wk x 40% x 2h x $120 x 52) | $998K |
| Attrition rebuild (7.5 eng x $25K) | $188K |
| Compliance remediation (1 audit gap x $50K) | $50K |
| **Total** | **~$1.24M** |

**CEXAI Year 1 cost:** $0 license + $9,600 integration + $12,480 maintenance
= **$22,080 total.**

[VISUAL: Bar chart -- red $1.24M vs green $22K. Hold 3 seconds.]

[Speaker note: do not read the numbers. Let the chart work. 56:1 ratio.
If the audience is doing the math -- good. Let them finish.]

ROI: 56:1 year one. Break-even: week 3.

**Asset thesis.** A CEXAI repo is an intangible asset (ASC 350 / IAS 38).
Software depreciates. A typed knowledge repo appreciates per commit.
An acquirer inherits decision logic, not just headcount.

## [7:00-8:30] EXERCISE

[VISUAL: "Audit: What Did Your Org Lose This Quarter?"]

Open your last 90 days. Four questions:

**1. Volume:** (sessions/day) x (engineers) x 65 working days.
**2. Capture rate:** % of sessions that produced a typed, versioned artifact.
**3. Loss estimate:** (1 - capture rate) x volume x avg session value.
**4. Compliance surface:** How many sessions involved customer data, competitive
intelligence, or financial projections? Those are your unaudited AI decisions.

[VISUAL: Four-row table with blank cells. Holds 12 seconds.]

[Speaker note: question four triggers immediate action. Data-in-AI is a
regulatory surface in every major jurisdiction. If the CTO has not mapped
this, the CISO already has -- and they will disagree on the answer.]

Fill this in before Episode 2. If any number surprises you, that is the
business case.

## [8:30-9:30] RECAP

[VISUAL: Three bullets. Dark background. One at a time.]

**1.** Untyped AI output is an infrastructure liability. Five vectors.
Measurable. Remediable with a governed knowledge layer.

**2.** CEXAI is the middle layer: typed artifacts, git audit trail,
mechanical governance, provider-sovereign. 301 kinds. MIT license.

**3.** TCO model: 56:1 ROI at 50-engineer scale. The cost of not building
the layer is already on your P&L -- you have not counted it yet.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Architecture diagram and TCO model are in the repo. Fork it.
Run cex_doctor.py on your own artifacts. The audit numbers will be real.

[VISUAL: "CEXAI Architect Certification -- Preview"]

Certification track: governed stack design, compliance mapping, ROI
modelling, capstone board proposal. Details in Episode 2.

github.com/GatoaoCubo/cex -- description. MIT. No account required.
See you in Episode 2.

## Accessibility Notes

- 4.5:1 contrast on all overlays and table cells (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2); speaker notes excluded
- No color-only signals -- compliance states use label + color (WCAG 1.4.1)
- Table headers: scope attribute for screen reader navigation (WCAG 1.3.1)
- ROI chart: bar values labeled numerically, not height-only

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 | 3-question survey: "Did the TCO model match your reality?" | End of video |
| L2 | Assessment items a01-a03 | Immediately after |
| L3 | "Did you complete the quarterly audit?" + "Did you share the TCO?" | 30 days |
| L4 | Typed artifact count delta + compliance surface identified | 90-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ep01_driver_what_is_cexai]] | sibling | 0.85 |
| [[ep01_mechanic_typed_knowledge_layer]] | sibling | 0.82 |
| [[kc_intelligence_as_digital_asset]] | upstream | 0.75 |
| [[pitch_deck_intelligence_as_asset]] | upstream | 0.68 |
| [[p01_kc_8f_pipeline]] | downstream | 0.62 |
| [[p01_kc_cex_orchestration_architecture]] | related | 0.44 |
| [[n00_course_module_manifest]] | related | 0.31 |
