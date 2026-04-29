---
id: ep02_mechanic_8f_every_time
kind: course_module
pillar: P05
nucleus: n04
title: "8 Functions, Every Time -- Mechanic Tier"
version: 1.0.0
quality: null
tier: mechanic
language: en
module_number: 2
course: cexai_video_series
domain: 8f_pipeline
difficulty: intermediate
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text]
bloom_levels: [Apply, Analyze]
episode: 2
series: mechanic
concept: 8f_pipeline
analogy_set: [factory, pipeline, compiler]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 2
instructor_led: false
prerequisites: [ep01_mechanic_typed_knowledge_layer]
tldr: "Episode 2 Mechanic: 8F as a stateful compiler -- dry-run trace dissected, Mode A vs B, structural_score gate."
learning_outcomes:
  - id: lo01
    verb: Execute
    bloom_level: Apply
    statement: "Run cex_8f_runner.py --dry-run and read the 8F trace output."
  - id: lo02
    verb: Distinguish
    bloom_level: Analyze
    statement: "Distinguish Mode A from Mode B and name the model tier that triggers each."
  - id: lo03
    verb: Trace
    bloom_level: Analyze
    statement: "Map each F1-F8 function to its file read, state produced, and gate enforced."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Which flag runs cex_8f_runner.py without LLM calls or file writes?"
    options: ["--verbose", "--dry-run", "--step 1", "--mode B"]
    correct: [1]
  - id: a02
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "Mode B splits 8F into three stages. Name the stage a cheap model (Haiku, Gemini Flash) executes."
  - id: a03
    type: multiple_choice
    bloom_level: Analyze
    outcome_ref: lo03
    prompt: "F7 GOVERN retries F6 on failure. Maximum retries before the build halts?"
    options: ["1", "2", "3", "unlimited"]
    correct: [1]
tags: [course_module, video, mechanic, 8f_pipeline, cexai, developer, cli_demo]
related:
  - "[[p01_kc_8f_pipeline]]"
  - "[[p05_cm_ep01_mechanic_typed_knowledge_layer]]"
  - "[[p05_cm_ep03_mechanic_twelve_pillar_domain_model]]"
  - "[[p01_kc_cex_orchestration_architecture]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Episode 2, CEXAI Mechanic Series. Audience: developers and prompt engineers.
Central demo: `cex_8f_runner.py` dry-run trace dissected stage by stage.

## [0:00-0:30] HOOK

[VISUAL: Terminal, black background, cursor blinking.]

```
$ python _tools/cex_8f_runner.py \
    "build a knowledge_card about React hooks" --mode A --dry-run
```

[VISUAL: Trace streams line by line. Pause at line 1.]

That output is the 8F pipeline. Eight functions. Every CEXAI build. Every time.
If your LLM outputs vary on identical inputs, this trace shows you why.

## [0:30-1:30] PROBLEM

[VISUAL: Same raw LLM call, two different output shapes -- side by side.]

Same input, two different schemas. Process problem, not a model problem. The
compiler analogy: `gcc` without optimization passes is just a backend. 8F is the
compilation pipeline: type resolution, context injection, schema enforcement,
gate validation.

[Speaker note: frame the LLM as the backend code generator. 8F is the frontend
compilation pass that makes the backend deterministic.]

[VISUAL: Pipeline diagram -- raw intent left, eight stages, typed artifact right.]

## [1:30-3:00] CONCEPT

[VISUAL: Pipeline diagram. Each stage highlights. State flows between stages.]

| Stage | Reads | Produces | Gate |
|-------|-------|----------|------|
| F1 CONSTRAIN | `kinds_meta.json` | kind, pillar, max_bytes | kind resolves |
| F2 BECOME | 12 ISOs in `archetypes/builders/{kind}-builder/` | builder identity | ISOs loaded |
| F3 INJECT | kind KC + TF-IDF retriever | context bundle, match % | Template-First if >=60% |
| F4 REASON | context bundle | build plan | plan exists |
| F5 CALL | tool manifest | tool list, reuse set | tools ready |
| F6 PRODUCE | all prior state | frontmatter + body | density >=0.85 |
| F7 GOVERN | H01-H06 + kind gates | structural_score, gate log | 6 hard gates pass |
| F8 COLLABORATE | artifact | .yaml, commit, signal | compile ok |

F6 is the only LLM generation step. Every other stage is deterministic.

## [3:00-5:00] DEMO

[VISUAL: Full terminal. Command typed live. Output streams.]

```
=== 8F PIPELINE ===
F1 CONSTRAIN: kind=knowledge_card, pillar=P01, max=4096B, naming=p01_kc_{name}.md
F2 BECOME:    knowledge-card-builder loaded (12 ISOs). Identity: KC Compiler.
F3 INJECT:    kc_knowledge_card.md + 3 examples. Match: 78%. Template-First active.
F4 REASON:    6 sections, approach=template (adapt from 78% match). Density: 0.87.
F5 CALL:      compile+doctor+index+signal ready. 2 similar artifacts found.
F6 PRODUCE:   [DRY-RUN] 3,840 bytes, 6 sections, density=0.88.
F7 GOVERN:    [DRY-RUN] 6/6 universal gates pass. kind-specific: 3/3. Score: 8.8.
F8 COLLABORATE: [DRY-RUN] would save P01/p01_kc_react_hooks.md. Compile. Commit.
===================
```

[VISUAL: Callout on F1 -- "kind resolved from 301-entry kinds_meta.json".]
[VISUAL: Callout on F3 -- "78% match -> Template-First path, not fresh generation".]
[VISUAL: Callout on F7 -- "8.8 passes gate; below 8.0 sends back to F6, max 2 retries".]

[Speaker note: --dry-run prints the full trace with no LLM call and no file write.
Safe for live demos. Add --verbose to see every resolved file path.]

## [5:00-7:00] DEEP DIVE

[VISUAL: Mode A vs Mode B split diagram.]

Mode A (Opus/Sonnet): single model, F1-F8. Mode B (Haiku/Flash): splits.

```
Stage 1 THINK:    Opus/Sonnet: F1-F4 -> writes prompt_package
Stage 2 GENERATE: Cheap model: reads prompt_package -> F6 only
Stage 3 VALIDATE: Tools: F7 GOVERN + F8 COLLABORATE

$ python _tools/cex_8f_runner.py "intent" --mode auto --model haiku
# cex_router_v2.get_mode("haiku") -> Mode B
```

[VISUAL: prompt_package path .cex/runtime/packages/pp_*.md on screen.]

The `prompt_package` carries kind, builder context, and build plan to the cheap
model. Reasoning stays on the capable tier. Generation runs cheap.

F7 structural_score: five dimensions -- schema compliance, density, wikilink
integrity, frontmatter completeness, kind-gate pass rate. `quality` stays null
until peer review. BLOCKING halts; HIGH retries F6 once; MEDIUM logs and proceeds.

## [7:00-8:30] EXERCISE

[VISUAL: Terminal with full command.]

```bash
git clone https://github.com/GatoaoCubo/cex && cd cex
pip install pyyaml
python _tools/cex_8f_runner.py \
    "build a knowledge_card about Python async" --mode A --dry-run --verbose
```

Find three values: F1 kind + max_bytes. F3 match score + path (Template-First or
fresh). F7 gate count + structural score.

Then change intent to `"build an agent for sales"`. Run again. Compare F1, F3,
F7. Kind changes, pillar changes, ISOs at F2 change. Same pipeline -- different
parameterization. Invariant passes, variant source, deterministic typed output.

## [8:30-9:30] RECAP

[VISUAL: Monospace bullets on dark background, appear sequentially.]

```
1. 8F is a stateful compiler -- each function consumes prior state.
   F1-F8, every build, no exceptions. F6 is the only LLM call.

2. Mode A = monolithic (Opus/Sonnet). Mode B = decomposed:
   THINK (capable) -> GENERATE (cheap) -> VALIDATE (tools).
   Auto-detected from model tier via cex_router_v2.

3. F7 GOVERN = structural gate. 6 hard gates + kind-specific.
   Fail -> retry F6 (max 2). quality: null until peer review.
```

## [9:30-10:00] CTA

[VISUAL: GitHub URL centered on clean background.]

Clone. Run the dry-run. Read the trace.

```
github.com/GatoaoCubo/cex
```

Episode 3: 12-Pillar Domain Model. 301 artifact kinds, 12 domains. Ten minutes.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_8f_pipeline]] | upstream source | 0.80 |
| [[p05_cm_ep01_mechanic_typed_knowledge_layer]] | prerequisite | 0.68 |
| [[p05_cm_ep03_mechanic_twelve_pillar_domain_model]] | downstream | 0.60 |
| [[p01_kc_cex_orchestration_architecture]] | related | 0.44 |
| [[n00_course_module_manifest]] | related | 0.31 |
