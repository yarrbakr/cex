---
id: p05_cm_ep06_architect_tool_composition
kind: course_module
pillar: P05
nucleus: n04
title: "Tool Composition Pipeline -- AI Ops as Infrastructure"
version: "1.0.0"
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
domain: cli_tools
tier: architect
language: en
module_number: 6
course: cexai_video_series
format: video_10min
episode: 6
series: architect
concept: cli_tools
analogy_set: [unix_philosophy, cicd_pipeline, iac]
difficulty: advanced
duration_minutes: 10
content_format: [video, text]
bloom_levels: [Analyze, Evaluate]
cohort_mode: self_paced
instructor_led: false
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 3
prerequisites: [ep02_architect_8f_pipeline, ep05_architect_multi_agent]
tldr: "Unix philosophy for AI ops: 156 single-responsibility tools, &&-chainable, -70% tokens at scale."
quality: null
tags: [course_module, architect, cli_tools, unix_philosophy, cicd_pipeline, ai_ops, cexai]
learning_outcomes:
  - {id: lo01, verb: Map, bloom_level: Analyze, statement: "Map each 8F stage to its zero-token tool; calculate token delta for 30 artifacts vs raw-LLM baseline."}
  - {id: lo02, verb: Evaluate, bloom_level: Evaluate, statement: "Evaluate a candidate AI workflow against Unix single-responsibility: tool-layer vs LLM-layer."}
  - {id: lo03, verb: Justify, bloom_level: Evaluate, statement: "Justify tool adoption to a CFO using pipeline ROI: token %, velocity multiplier, ops automation."}
assessment_items:
  - {id: a01, type: structured_analysis, bloom_level: Analyze, outcome_ref: lo01, prompt: "Classify F1-F8 as tool-native or LLM-required. Calculate tokens: raw/Mode A/Mode B for 30 artifacts."}
  - {id: a02, type: case_analysis, bloom_level: Evaluate, outcome_ref: lo02, prompt: "LLM-called ops: (a) YAML validation (b) similarity search (c) generation (d) format. Which violate single-responsibility? Defend."}
  - {id: a03, type: executive_brief, bloom_level: Evaluate, outcome_ref: lo03, prompt: "3-bullet CFO brief: each bullet must cite a quantified metric from course content."}
related:
  - "[[p01_kc_8f_pipeline]]"
  - "[[p05_cm_ep02_architect_8f_pipeline]]"
  - "[[p05_cm_ep05_architect_multi_agent]]"
  - "[[p05_cm_ep07_architect_git_intelligence]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

CTOs evaluating AI ops tooling. 156 CLI tools as a composable pipeline --
Unix philosophy applied to AI ops. Single-responsibility tools chained via
shell: -70% tokens, manual ops eliminated, velocity multiplied.
Bloom: Analyze + Evaluate.

---

## [0:00-0:30] HOOK

[VISUAL: Org chart -- 6 boxes: Validate. Search. Compile. Quality. Format.
Deploy. Each box: manual. Tokens. A gap between each.]

Your AI team runs 10 different tools. None of them talk to each other.

[VISUAL: Red X each box. "Hours per sprint."]

Every infrastructure step is a manual decision. Every validation burns LLM
budget. Every handoff is a gap.

---

## [0:30-1:30] PROBLEM

[VISUAL: Token invoice per artifact.]

| Operation | Tokens |
|-----------|--------|
| Validate YAML | 800 |
| Similarity search | 600 |
| Compile to YAML | 500 |
| Total x 30 artifacts | 57,000 |

Teams buy reasoning capacity and spend it on deterministic, repeatable work --
exactly what LLMs are worst at and most expensive for.

[VISUAL: CI/CD pipeline routing every commit through a senior engineer for
file formatting. Label: "This is your AI pipeline."]

No engineering org does this. The AI equivalent is the same mistake.

---

## [1:30-3:00] CONCEPT

Three principles that scale.

**1. Single Responsibility (Unix)**
`cex_doctor.py` validates. `cex_compile.py` compiles. `cex_retriever.py`
searches. `cex_score.py` scores. No tool does two jobs. Unix contract.

**2. Composable via Shell (CI/CD)**
Every tool: reads argv, writes stdout, exits POSIX. `&&` halts on first
failure. `cex_compile.py && cex_doctor.py && cex_score.py` -- three stages,
two seconds, zero tokens. GitHub Actions contract.

**3. Declarative and Idempotent (IaC)**
`cex_doctor.py` declares what a valid artifact looks like (H01-H10 gates).
Same output for same input, always. Auditability monolithic chains cannot offer.

---

## [3:00-5:00] DEMO

[VISUAL: 8F pipeline. Each stage: tool or LLM + token cost.]

| Stage | Tool | Tokens |
|-------|------|--------|
| F1 CONSTRAIN | cex_intent_resolver.py | 0 |
| F2 BECOME | ISO loader | 0 |
| F3 INJECT | cex_retriever.py | 0 |
| F4 REASON | LLM | ~1,000 |
| F5 CALL | cex_capability_index.py | 0 |
| F6 PRODUCE | LLM | ~3,000 |
| F7 GOVERN | cex_doctor.py + cex_score.py | 0 |
| F8 COLLABORATE | cex_compile.py | 0 |

Six of eight stages: zero tokens. LLM spend concentrates on F4 and F6.

[VISUAL: Pipeline composition command running live.]

```bash
python _tools/cex_compile.py kc_arch.md \
  && python _tools/cex_doctor.py kc_arch.md \
  && python _tools/cex_score.py kc_arch.md
```

```
[OK] Compiled -> compiled/kc_arch.yaml
Score: 9.2  Gates: 7/7  [PUBLISHABLE]
L1 STRUCTURAL 9.0 (free)  L2 RUBRIC 9.2 (free)
L3 SEMANTIC   9.3 (LLM, triggered: L1+L2 >= 8.5)
```

[Speaker note: L3 fires only after L1+L2 pass -- cost circuit-breaker.]

---

## [5:00-7:00] DEEP DIVE

| Scenario | Tokens | Delta |
|----------|--------|-------|
| Raw LLM | 500,000 | baseline |
| Mode A (tools: F1-F3, F5, F7-F8) | 300,000 | -40% |
| Mode B (LLM: F4+F6 only) | 150,000 | -70% |

At $15/M tokens: 30 artifacts/month = $7.50 vs $2.25. At 10K artifacts:
$2,500 vs $750. Compounding savings per run, per team member.

**Velocity.** Without pipeline: validate -> LLM -> wait -> fix. 4-6 min per
artifact. With pipeline: `cex_doctor.py` on 30 artifacts in 0.8 sec.
Infrastructure off the critical path. Categorical shift.

**Architecture.** Monolithic wrappers (validate + search + generate in one
prompt) are fragile and untestable. Composable: each tool has spec, test,
boundary. Failure surfaces at the tool, not inside a 10K-token prompt.
Declare the pipeline in code, version it, audit it.

---

## [7:00-8:30] EXERCISE

[VISUAL: "Map Your AI Workflow"]

**Pipeline Audit.** For each workflow step, answer:

1. **Deterministic?** Same output for same input? Tool candidate.
2. **Observable?** Inspect i/o without LLM context? Tool candidate.
3. **Repeatable?** Runs >1x per artifact? Cost per run matters. Tool.

D+O+R steps = immediate automation targets. Gap between "should automate"
and "currently automated" = tool-layer debt.

[Speaker note: pause. Most CTOs count 6-12 manual steps here.]

Reference: mature CEXAI = 2 LLM stages (F4, F6) out of 8. More than 4
LLM-required infrastructure stages = measurable tool-layer debt.

---

## [8:30-9:30] RECAP

**1.** 75% of the 8F pipeline runs at zero token cost. F4 and F6 are the only
LLM stages.

**2.** Tool composition via `&&` converts 4-6 min manual ops into sub-second
pipelines. Categorical velocity gain.

**3.** -70% token reduction compounds at scale. 10K artifacts/month: $1,750
saved. Fixed-cost infrastructure, per-run dividends.

---

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

156 tools, open source. `ls _tools/cex_*.py | wc -l`. Every tool has `--help`.
Architecture certification in progress. Ep 7: git as AI memory layer.

---

## Accessibility Notes

- 4.5:1 contrast (WCAG 2.2 AA, SC 1.4.3) -- captions required (WCAG 1.2.2)
- PASS/FAIL as text, not color-only (WCAG 1.4.1)
- Pipeline table = text-equivalent for diagram (WCAG 1.1.1)

---

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | a01-a03: analysis + case + exec brief | Immediately after |
| L3 Behavior | "Did you run a pipeline audit?" check-in | 14 days post |
| L4 Results | Token cost delta vs baseline; ops steps automated | 90-day close |

---

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_8f_pipeline]] | upstream context | 0.72 |
| [[p05_cm_ep02_architect_8f_pipeline]] | prerequisite | 0.68 |
| [[p05_cm_ep05_architect_multi_agent]] | prerequisite | 0.61 |
| [[p05_cm_ep07_architect_git_intelligence]] | downstream | 0.58 |
| [[n00_course_module_manifest]] | related | 0.31 |
