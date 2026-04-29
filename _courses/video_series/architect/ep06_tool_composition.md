---
id: ep06_architect_tool_composition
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
tldr: "156 zero-token tools compose into an AI ops pipeline. Unix philosophy for AI operations: single-responsibility tools, &&-chainable, 70% token reduction at scale."
quality: null
tags: [course_module, video, roteiro, architect, cli_tools, unix_philosophy, cicd_pipeline, composable, ai_ops, cexai]
learning_outcomes:
  - id: lo01
    verb: Map
    bloom_level: Analyze
    statement: "Map each 8F stage to its zero-token tool and calculate token cost delta for a 30-artifact corpus vs raw-LLM baseline."
  - id: lo02
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate whether a candidate AI workflow meets the Unix single-responsibility criterion, separating tool-layer from LLM-layer operations."
  - id: lo03
    verb: Justify
    bloom_level: Evaluate
    statement: "Justify a tool-adoption decision to a CFO using pipeline composability ROI: token reduction %, velocity multiplier, ops automation."
assessment_items:
  - id: a01
    type: structured_analysis
    bloom_level: Analyze
    outcome_ref: lo01
    prompt: "Classify F1-F8: tool-native or LLM-required. Calculate tokens for 30 artifacts: raw, Mode A, Mode B."
  - id: a02
    type: case_analysis
    bloom_level: Evaluate
    outcome_ref: lo02
    prompt: "Pipeline LLM-calls: (a) YAML validation (b) similarity search (c) generation (d) format conversion. Which violate single-responsibility? Defend."
  - id: a03
    type: executive_brief
    bloom_level: Evaluate
    outcome_ref: lo03
    prompt: "3-bullet CFO brief for CEXAI tool adoption. Each bullet must cite a quantified metric from course content."
related:
  - "[[p01_kc_8f_pipeline]]"
  - "[[p05_cm_ep02_architect_8f_pipeline]]"
  - "[[p05_cm_ep05_architect_multi_agent]]"
  - "[[p05_cm_ep07_architect_git_intelligence]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Episode 6, CEXAI Architect Series. Audience: CTOs evaluating AI ops tooling
strategy. 156 CLI tools reframed as a composable pipeline: Unix philosophy
applied to AI operations. Strategic argument: single-responsibility tools
chained via shell reduce token spend 70%, eliminate manual ops, multiply team
velocity without proportional headcount. Bloom: Analyze + Evaluate.

---

## [0:00-0:30] HOOK

[VISUAL: Org chart -- 6 boxes. Validate. Search. Compile. Quality check.
Format. Deploy. Each box: manual. Each box: tokens. Each box: a gap.]

Your AI team runs 10 different tools. None of them talk to each other.

[VISUAL: Red X on each box. "Hours per sprint."]

This is AI ops without a pipeline. Every infrastructure step is a manual
decision. Every validation burns LLM budget. Every handoff is a gap.

---

## [0:30-1:30] PROBLEM

[VISUAL: Token invoice per artifact.]

| Operation | Raw LLM Cost |
|-----------|-------------|
| Validate YAML | 800 tokens |
| Similarity search | 600 tokens |
| Size check | 400 tokens |
| Compile to YAML | 500 tokens |
| Subtotal x 30 artifacts | 69,000 tokens |

[VISUAL: "69,000 tokens of clerical work. Zero tokens of intelligence."]

Teams buy reasoning capacity and spend it on clerical operations. Deterministic,
repeatable, inspectable work -- exactly what LLMs are worst at.

[VISUAL: CI/CD pipeline where every commit routes through a senior engineer for
file formatting review. Label: "This is your AI pipeline."]

No engineering org routes file format checks through a senior engineer. The AI
equivalent is the same architectural mistake: wrong tool for the job.

---

## [1:30-3:00] CONCEPT

[VISUAL: "Tool Composition Pipeline -- Unix Philosophy for AI Ops"]

Three principles that scale.

**1. Single Responsibility (Unix)**
`cex_doctor.py` validates. `cex_compile.py` compiles. `cex_retriever.py`
searches. `cex_score.py` scores. No tool does two jobs. Unix survived 55 years
on this contract.

**2. Composable via Shell (CI/CD)**
Every tool reads argv, writes stdout, exits POSIX. `&&` halts on first non-zero
exit. `cex_compile.py && cex_doctor.py && cex_score.py` -- three-stage
pipeline, two seconds, zero tokens. Same contract as GitHub Actions.

**3. Declarative and Idempotent (IaC)**
`cex_doctor.py` declares what a valid artifact looks like (H01-H10 gates) and
reports deviation. Run once or a thousand times -- same output for same input.
Auditability that monolithic prompt chains cannot offer.

---

## [3:00-5:00] DEMO

[VISUAL: 8F pipeline horizontal. Tool or LLM. Token cost annotated.]

```
F1 CONSTRAIN  -> cex_intent_resolver.py      0 tokens
F2 BECOME     -> ISO loader (file read)       0 tokens
F3 INJECT     -> cex_retriever.py             0 tokens
F4 REASON     -> LLM                      ~1,000 tokens
F5 CALL       -> cex_capability_index.py      0 tokens
F6 PRODUCE    -> LLM                      ~3,000 tokens
F7 GOVERN     -> cex_doctor.py + cex_score.py 0 tokens
F8 COLLABORATE-> cex_compile.py               0 tokens
```

Six of eight stages: zero tokens. LLM spend concentrates on F4 and F6.

[VISUAL: Composition pipeline running live.]

```bash
python _tools/cex_compile.py kc_architecture_patterns.md \
  && python _tools/cex_doctor.py kc_architecture_patterns.md \
  && python _tools/cex_score.py kc_architecture_patterns.md
```

```
[OK] Compiled -> compiled/kc_architecture_patterns.yaml
H01 PASS  frontmatter parses
H04 PASS  quality=null
H06 PASS  body=5,102 <= 8,192 bytes
Score: 9.2  Gates: 7/7  [PUBLISHABLE]
L1 STRUCTURAL 9.0 (free)  L2 RUBRIC 9.2 (free)
L3 SEMANTIC   9.3 (LLM -- triggered: L1+L2 >= 8.5)
```

[Speaker note: L3 fires only after L1+L2 pass. Cost circuit-breaker pattern.
Each stage is independently observable. Debug cex_doctor without touching LLM.]

---

## [5:00-7:00] DEEP DIVE

**Token Math: 30 Artifacts**

| Scenario | Tokens | vs Baseline |
|----------|--------|-------------|
| Raw LLM | 500,000 | baseline |
| Mode A (tools for F1-F3, F5, F7-F8) | 300,000 | -40% |
| Mode B (F4 + F6 only) | 150,000 | -70% |

At $15/M tokens (Opus): 30 artifacts/month = $7.50 vs $2.25.
At 10,000 artifacts/month (enterprise): $2,500 vs $750. Fixed-cost
infrastructure, compounding savings per run.

**Team Velocity Multiplier**

Without pipeline: validate -> LLM call -> wait -> interpret -> fix -> repeat.
4-6 minutes per artifact, infrastructure ops on the critical path.

With pipeline: `cex_doctor.py` on 30 artifacts in 0.8 seconds. Validation
batch-runs while engineers write. Infrastructure leaves the critical path.

The gain is not 2x -- it is categorical. When infrastructure is instant and
free, team attention shifts to reasoning and architecture.

**Architectural Implication**

Monolithic AI wrappers (single prompt: validate + search + generate) are
fragile, untestable, expensive to debug. Composable model: each tool has a
spec, a test, a clear boundary. New tools add capability without touching
existing ones. System grows like a Unix toolchain, not a monolith.

IaC principle applied: declare the pipeline in code, version it, audit it.
Failure surfaces at the tool boundary, not inside a 10,000-token prompt.

---

## [7:00-8:30] EXERCISE

[VISUAL: "Map Your AI Workflow"]

**Pipeline Audit.** For each step in your current AI workflow, answer:

1. **Deterministic?** Same output for same input every time? Tool candidate.
2. **Observable?** Inspect input/output independently of LLM context? Tool candidate.
3. **Repeatable?** Runs more than once per artifact? Cost per run matters. Tool.

Steps scoring D+O+R are immediate automation targets. The gap between "should
be automated" and "currently automated" is your tool-layer debt.

[Speaker note: pause. Most CTOs count 6-12 manual steps here.]

Reference target: mature CEXAI deployment = 2 LLM stages (F4, F6) out of 8.
More than 3-4 LLM-required infrastructure stages = measurable tool-layer debt.

---

## [8:30-9:30] RECAP

**1. The 8F pipeline is 75% free.** Six stages run at zero token cost.
LLM spend concentrates on F4 (reasoning) and F6 (generation).

**2. Composition is the force multiplier.** Tool chaining via `&&` converts
4-6 minute manual ops into sub-second automated pipelines. Categorical gain.

**3. ROI compounds at scale.** -70% token reduction. 10K artifacts/month
saves $1,750. Fixed-cost infrastructure, per-run dividends.

---

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

156 tools, open source. Clone, run `ls _tools/cex_*.py | wc -l`. Every tool
has `--help`. Architecture certification in progress -- link in description.

Episode 7: every `git commit` is an intelligence write. Version control as
AI memory layer. See you there.

---

## Accessibility Notes

- 4.5:1 contrast on all overlaid text (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- PASS/FAIL as text labels, not color-only (WCAG 1.4.1)
- Pipeline diagram: text-equivalent table in transcript (WCAG 1.1.1)
- Speaker notes: production-only, never displayed

---

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | a01-a03 (analysis + case + exec brief) | Immediately after |
| L3 Behavior | "Did you run a pipeline audit?" check-in | 14 days post |
| L4 Results | Token cost delta vs pre-course baseline; ops steps automated | 90-day close |

---

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_8f_pipeline]] | upstream context | 0.72 |
| [[p05_cm_ep02_architect_8f_pipeline]] | prerequisite | 0.68 |
| [[p05_cm_ep05_architect_multi_agent]] | prerequisite | 0.61 |
| [[p05_cm_ep07_architect_git_intelligence]] | downstream | 0.58 |
| [[n00_course_module_manifest]] | related | 0.31 |
