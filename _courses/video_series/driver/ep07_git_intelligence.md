---
id: p05_cm_ep07_git_intelligence
kind: course_module
pillar: P05
nucleus: n04
title: "Every Save Makes You Smarter -- Git = Intelligence"
version: 1.0.0
quality: null
tier: driver
language: en
module_number: 7
course: cexai_video_series
domain: git_intelligence
difficulty: beginner
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text]
bloom_levels: [Understand, Analyze]
episode: 7
series: driver
concept: git_intelligence
analogy_set: [car, bible, game]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 2
instructor_led: false
prerequisites: [p05_cm_ep04_driver_kinds]
tldr: "Episode 7: git primitives are intelligence operations -- every commit is a brain snapshot that compounds into a sovereign, appreciating digital asset."
learning_outcomes:
  - id: lo01
    verb: Explain
    bloom_level: Understand
    statement: "Explain how git primitives (commit, push, pull, log, diff) map to intelligence operations in a CEXAI repository."
  - id: lo02
    verb: Compare
    bloom_level: Analyze
    statement: "Compare 50 commits vs 500 commits as a growing intelligence asset using the appreciation curve."
  - id: lo03
    verb: Explain
    bloom_level: Understand
    statement: "Explain the difference between AI as a recurring expense vs an appreciating investment asset."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Understand
    outcome_ref: lo01
    prompt: "In CEXAI, what does `git commit` represent as an intelligence operation?"
    options: ["Deleting old AI conversations", "Persisting a brain snapshot as a permanent versioned artifact", "Uploading files to the cloud", "Running quality checks on prompts"]
    correct: [1]
  - id: a02
    type: multiple_choice
    bloom_level: Understand
    outcome_ref: lo03
    prompt: "Which statement best describes the CEXAI investment thesis?"
    options: ["AI tools are a monthly subscription cost on the P&L", "Every git commit is a deposit; every artifact is equity on the balance sheet", "AI intelligence is vendor-owned and resets when you cancel", "Open-source AI has no business value"]
    correct: [1]
  - id: a03
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "A competitor uses ChatGPT Teams with no external repo. You have a CEXAI repo with 500 typed commits. Identify two dimensions where your AI brain outvalues theirs and explain why each compounds."
tags: [course_module, video, driver, git, intelligence, digital-asset, compounding]
related:
  - "[[p05_cm_ep04_driver_kinds]]"
  - "[[p05_cm_ep08_driver_exchange]]"
  - "[[kc_intelligence_as_digital_asset]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Episode 7, CEXAI Driver Series. Target: entrepreneur using ChatGPT/Claude daily
with no output system. Prerequisite: Ep04 (Kinds). Bloom ceiling: Analyze.
Core frame: git primitives as intelligence operations; appreciation thesis.

## [0:00-0:30] HOOK

[VISUAL: Black. Text: "What if every save made your AI permanently smarter?"]
[Tone: quiet, direct. No music.]

[VISUAL: Terminal. `git log --oneline`. 500 commits scroll -- real decisions.]

That is a brain. Every line is permanent memory.

## [0:30-1:30] PROBLEM

You finish a brilliant AI session. Close the tab. [VISUAL: Black.]

**Evaporation.** Intelligence exists nowhere -- no schema, no retrieval surface.

**Isolation.** 400 Google Docs with no types, no relationships. Finding the right
one requires luck.

**No audit trail.** When did you decide that? Which version shipped?

[VISUAL: "Organizations capture less than 20% of LLM value produced."]
[Speaker note: two-second pause.]

## [1:30-3:00] CONCEPT

[VISUAL: "Git is not a developer tool in CEXAI. It is an intelligence operation."]

| Git primitive | Intelligence operation |
|---|---|
| `git commit` | PERSIST -- brain snapshot, immutable, date+reason stamped |
| `git push` | SHARE -- publish intelligence to your team |
| `git pull` | ABSORB -- learn from teammates or open-source |
| `git log` | RECALL -- memory timeline, searchable |
| `git diff` | COMPARE -- what changed between artifact versions |

**Car.** Odometer + service history. 100K miles of data outvalues a new car with zero.

**Bible.** Dead Sea Scrolls survived 2,000 years because someone wrote them down.
No commit: digital dust in 30 days.

**Game.** Save files stack -- L1, L10, L50. Delete saves: back to Level 1.

## [3:00-5:00] DEMO

[VISUAL: Full-screen terminal.]

```
$ git log --oneline | head -4
a3f91c2 kc_competitor_pricing: Q2 SaaS landscape (4 sources)
b82e001 workflow: sales_outreach_v3 -- objection handling added
c14d7f8 decision_record: postgres_vs_mongodb -- rationale locked
e00f112 knowledge_card: react_patterns -- density 0.91
```

Day 1: 5 artifacts. Day 30: 200. Day 90: 500.
[Speaker note: pause on Day 90 -- the compounding thesis visible.]

```
$ python _tools/cex_retriever.py --query "competitor pricing"
3 artifacts found. Similarity: 0.94, 0.89, 0.81.
```

No commits: nothing returned. Every session starts at zero.

## [5:00-7:00] DEEP DIVE

Most organizations put AI on the P&L: $30/seat/month, expense, depreciates
immediately. CEXAI puts AI on the balance sheet.

Whitepaper §7.7: "every commit is a deposit, every artifact is equity, the
repository is the balance sheet."

Six measurable valuation dimensions:

| Dimension | Tool |
|-----------|------|
| Volume -- artifact count by pillar | `cex_index.py` |
| Quality -- mean score, % above 9.0 | `cex_doctor.py` |
| Domain coverage -- distinct KC domains | `cex_retriever.py` |
| Cross-reference density -- avg wikilinks | `cex_index.py` |
| Operational maturity -- crews + workflows | `cex_doctor.py` |
| Governance -- audit logs, RBAC | lineage_record |

2,000 artifacts at 9.1 quality + 3.4 wikilinks outvalues 200 artifacts at 7.8
before revenue. When the business sells, the AI brain transfers. A ChatGPT-Teams
competitor delivers nothing -- competence resets at seat reassignment.

## [7:00-8:30] EXERCISE

[VISUAL: White slide.]

Open terminal or GitHub profile. How many AI-related commits do you have?

[VISUAL: "Zero commits = zero persistent intelligence."]
[Speaker note: two-second pause.]

Task: `git log --oneline | wc -l` in the CEXAI open-source repo. Read five
commit messages. Each is a brain moment that survived.

How many AI conversations in your last 90 days? Every one evaporated.
What would they look like if each had committed?

## [8:30-9:30] RECAP

**1.** Git primitives are intelligence operations: commit=persist, push=share,
pull=absorb, log=recall, diff=compare.

**2.** AI brain appreciates with every commit -- measurable: volume, quality,
coverage, density, maturity, governance.

**3.** AI as expense depreciates immediately. AI as investment compounds.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

If you want AI output to still exist in six months -- subscribe.

Episode 8: the X in CEXAI -- Exchange. Intelligence compounding across people.
The network effect that makes every brain more valuable.

Open-source. Free. github.com/GatoaoCubo/cex -- link in description.

## Accessibility Notes

- 4.5:1 contrast (WCAG AA); captions required (WCAG 1.2.2); no color-only signals
- Terminal text minimum 18px; speaker notes: production-only

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a03 | Immediately after |
| L3 Behavior | "First CEXAI commit made?" check-in | 14 days post-watch |
| L4 Results | Cohort commit volume + artifact quality delta | 90-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p05_cm_ep04_driver_kinds]] | upstream (prerequisite) | 0.72 |
| [[p05_cm_ep08_driver_exchange]] | downstream (next episode) | 0.68 |
| [[kc_intelligence_as_digital_asset]] | upstream (investment thesis) | 0.65 |
| [[p01_kc_8f_pipeline]] | related | 0.44 |
| [[n00_course_module_manifest]] | related | 0.31 |
