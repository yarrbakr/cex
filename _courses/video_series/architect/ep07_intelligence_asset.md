---
id: p05_cm_ep07_architect_intelligence_asset
kind: course_module
pillar: P05
nucleus: n04
title: "Intelligence-as-Asset Thesis -- Why Your AI Knowledge Belongs on the Balance Sheet"
version: 1.0.0
quality: null
tier: architect
language: en
module_number: 7
course: cexai_video_series
domain: git_intelligence
difficulty: advanced
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text, interactive]
bloom_levels: [Evaluate, Create]
episode: 7
series: architect
concept: git_intelligence
analogy_set: [ip_valuation, rd_capitalization, digital_asset_accounting]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 4
instructor_led: false
prerequisites: [p05_cm_ep04_architect_kinds]
tldr: "Architect flagship: typed, versioned, governed AI knowledge is a capitalizable R&D asset -- measurable via six financial signals, moat-building by compound accumulation, and transferable in M&A. Zero competition in AI-knowledge-as-balance-sheet-asset."
tags: [course_module, video, architect, intelligence-as-asset, balance-sheet, ip-valuation, rd-capitalization, moat, m-and-a, cto, cfo, investor]
learning_outcomes:
  - id: lo01
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate a typed AI repo against cost, income, and market approaches to produce a defensible valuation range under ASC 350 / IAS 38."
  - id: lo02
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate competitive moat durability by quantifying replication cost across taxonomy depth, pipeline discipline, and governance coverage."
  - id: lo03
    verb: Create
    bloom_level: Create
    statement: "Create an AI Knowledge Asset Score using the six-dimension framework and produce a one-page CFO brief positioning the gap as a capitalizable investment."
assessment_items:
  - id: a01
    type: case_analysis
    bloom_level: Evaluate
    outcome_ref: lo01
    prompt: "CFO asks: can our 1,200-artifact repo at quality 8.9 appear on the balance sheet? Apply cost, income, and market approaches. Blended range + primary audit risk per approach under ASC 350 / IAS 38."
    rubric: "Full: 3 approaches with ranges + audit risk each. Partial: 2 approaches. Zero: no accounting framework."
  - id: a02
    type: competitive_analysis
    bloom_level: Evaluate
    outcome_ref: lo02
    prompt: "Investor asks: what stops a funded competitor copying your taxonomy in 6 months? Three structural barriers, replication time each, one artifact or mechanism per barrier."
    rubric: "Full: 3 barriers + time + mechanism each. Partial: 2 barriers. Zero: generic claims."
  - id: a03
    type: deliverable
    bloom_level: Create
    outcome_ref: lo03
    prompt: "Score your org's AI knowledge posture (0-10 per dimension, with evidence). Draft one-page CFO brief positioning the two lowest dimensions as investment opportunity."
    rubric: "Full: 6 dimensions scored + CFO brief. Partial: scoring or brief only. Zero: no framework."
related:
  - "[[p05_cm_ep07_git_intelligence]]"
  - "[[p05_cm_ep07_commit_persist]]"
  - "[[p05_cm_ep08_architect_exchange]]"
  - "[[kc_intelligence_as_digital_asset]]"
  - "[[pitch_deck_intelligence_as_asset]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Ep07 Architect. FLAGSHIP. CTOs, CFOs, investors. Bloom ceiling: Create (LO03 = board
deliverable). Prereq: Ep04 Architect. Analogy set: IP valuation, R&D cap, digital asset accounting.

## [0:00-0:30] HOOK

[VISUAL: Balance sheet -- "AI tools: $240K/yr -- P&L expense" vs "Typed AI repo: Intangible asset: $??"]

Competitor's ChatGPT session evaporates at tab close. Your typed, committed artifacts compound.
This episode quantifies the difference.

## [0:30-1:30] PROBLEM

| Failure mode | Financial consequence |
|---|---|
| Amnesia (session resets) | Same context reprompted 1,000x/yr |
| Untyped output | No retrievability; no audit; not valuable |
| Vendor lock-in | Zero M&A transfer; competence resets at seat change |

"Organizations capture less than 20% of LLM value generated." That gap is the thesis.

## [1:30-3:00] CONCEPT -- Capitalizable R&D

| Property | Chat tool | CEXAI repo |
|---|---|---|
| Schema | No | 301 kinds |
| Audit trail | No | git blame |
| LLM-agnostic | No | 4 runtimes |
| Quality gate | No | H01-H10 |
| M&A transfer | No | git clone |

**IP Valuation / R&D Cap (ASC 350-40 / IAS 38).** Patents and R&D capitalization both require:
typed + versioned + governed + measurable expenditure. Typed AI repo: all criteria met. Chat: none.

**Digital Asset Accounting.** `git blame` = provenance. `cex_doctor.py` = quality. `cex_retriever.py`
= retrieval surface.

## [3:00-5:00] DEMO -- Valuation Model

2,041 artifacts, quality 9.1, 34 KC domains, 3.4 wikilinks/artifact, 142 lineage records.
Tools: `cex_index.py --stats` + `cex_doctor.py --summary`.

KAS dimensions (volume 20%, quality 25%, coverage 15%, density 15%, maturity 15%, governance 10%):
scores 9, 9, 8, 8, 7, 7 = **8.5 / 10**

| Approach | Range |
|---|---|
| Cost ($150-$300 x 2,041) | $306K-$612K |
| Income (10K decisions/yr NPV) | $500K-$3.6M |
| Market (10x-30x cost) | $3M-$18M |
| **Blended** | **$1M-$5M** |

## [5:00-7:00] DEEP DIVE -- Competitive Moat

| Barrier | Replication cost |
|---|---|
| Taxonomy (301 kinds x 12 ISOs) | 18-24 months minimum |
| Pipeline discipline (8F, F7 gates) | 2,847 validated passes; zero corpus = no body of law |
| Governance (lineage + decision_record) | Institutional memory surviving turnover |

**M&A.** `git clone` transfers the AI brain. ChatGPT-Teams: competence resets at seat change.

**Depreciation immunity.** Model upgrade: prompts inject unchanged. Provider switch: one YAML.
Turnover: `decision_record` survives the person.

## [7:00-8:30] EXERCISE

Score your org (0-10 per dimension, with evidence):

| Dimension | Signal | Score |
|---|---|---|
| Volume | artifact count | ___ |
| Quality | % reviewed + retained | ___ |
| Domain coverage | distinct typed areas | ___ |
| Cross-ref density | avg links/artifact | ___ |
| Operational maturity | live workflows | ___ |
| Governance | audit trail + decisions | ___ |

Weighted sum = KAS. Most CTOs score 2-4. Each zero = capitalizable opportunity.
CFO brief: KAS + benchmark vs 8.5 + cost to close + M&A implications (one page).

## [8:30-9:30] RECAP

**1.** Typed + versioned + governed = ASC 350 / IAS 38 capitalizable. Blended range: $1M-$5M.

**2.** Moat = accumulated corpus. Taxonomy depth, pipeline discipline, governance coverage:
structural -- not copyable overnight.

**3.** KAS bridges AI spend to capital allocation. The conversation that moves AI from
cost center to balance sheet.

## [9:30-10:00] CTA

Valuation framework, six-dimension tooling, CFO brief template: MIT, github.com/GatoaoCubo/cex.
Architect cert + design partner program (3 slots): links in description.
Ep08: the Exchange -- exponential valuation through shared typed repos.

## Accessibility Notes

WCAG 2.2 AA: 4.5:1 contrast; captions (1.2.2); no color-only signals; ASCII-only `[OK]`/
`[FAIL]`/`[WARN]`; terminal font minimum 18px.

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|---|---|---|
| L1 | In-player survey: share with CFO? confidence? clarity? | End |
| L2 | Assessment items a01-a03 | Immediately after |
| L3 | Six-dimension audit done? CFO brief presented? | 21 days |
| L4 | Commit velocity + doctor score delta + % with board AI asset narrative | 90 days |

## Related Artifacts

| Artifact | Relationship | Score |
|---|---|---|
| [[kc_intelligence_as_digital_asset]] | upstream (investment thesis) | 0.92 |
| [[pitch_deck_intelligence_as_asset]] | upstream (investor talk tracks) | 0.88 |
| [[p05_cm_ep07_git_intelligence]] | sibling (driver version) | 0.75 |
| [[p05_cm_ep07_commit_persist]] | sibling (mechanic version) | 0.72 |
| [[p05_cm_ep08_architect_exchange]] | downstream (next episode) | 0.68 |
| [[p05_cm_ep04_architect_kinds]] | upstream (prerequisite) | 0.60 |
| [[p01_kc_8f_pipeline]] | related | 0.44 |
| [[n00_course_module_manifest]] | related | 0.31 |
