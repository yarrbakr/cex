---
id: ep09_mechanic_multi_runtime
kind: course_module
pillar: P05
nucleus: n04
title: "Claude/GPT/Gemini/Ollama -- Multi-Runtime Sovereignty"
version: 1.0.0
quality: null
tier: mechanic
language: en
module_number: 9
course: cexai_video_series
domain: multi_runtime
difficulty: intermediate
duration_minutes: 10
format: video_10min
episode: 9
series: mechanic
concept: multi_runtime
analogy_set: [db_abstraction, container_orchestration, cloud_agnostic]
bloom_levels: [Apply, Analyze]
content_format: [video, code, terminal]
cohort_mode: self_paced
instructor_led: false
kirkpatrick_level: 2
scorm_version: "none"
xapi_enabled: false
wcag_level: AA
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
prerequisites: [ep02_mechanic_8f_pipeline]
tldr: "nucleus_models.yaml + router tier detection + Mode A vs B: provider independence in YAML."
learning_outcomes:
  - id: lo01
    verb: Configure
    bloom_level: Apply
    statement: "Configure nucleus_models.yaml with a multi-provider fallback chain."
  - id: lo02
    verb: Differentiate
    bloom_level: Analyze
    statement: "Differentiate Mode A (full_8f) and Mode B (f6_generation) by tier and cost."
  - id: lo03
    verb: Trace
    bloom_level: Analyze
    statement: "Trace get_tier() -> get_mode() -> prompt_package dispatch."
assessment_items:
  - id: a01
    type: code_task
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Add ollama fallback to N03. Run router probe. Confirm backend."
  - id: a02
    type: multiple_choice
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "gemini-2.5-flash-lite dispatched. Which stages run?"
    options: ["F1-F8", "F6 only", "F7-F8 only", "None"]
    correct: [1]
  - id: a03
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo03
    prompt: "What does get_mode('claude-haiku-4-5') return? Show the YAML path."
tags: [course_module, mechanic, multi_runtime, nucleus_models, router, mode_b]
related:
  - "[[ep02_mechanic_8f_pipeline]]"
  - "[[ep09_driver_multi_runtime]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[p05_cm_ep10_build_your_jarvis]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Ep 9 of 10. Mechanic tier. Prereq: Ep02. Bloom: Apply -> Analyze. Target: developer
adding provider independence. All configuration lives in `nucleus_models.yaml`.
Switching providers is a YAML edit, not a code change.

## [0:00-0:30] HOOK

[VISUAL: Two router calls, same kind, different backends.]

```
$ python _tools/cex_router_v2.py --kind knowledge_card
backend: claude-opus-4-6   # change tier in YAML ->
backend: gemini-2.5-flash-lite
```

Same knowledge. Any brain. Your YAML.

## [0:30-1:30] PROBLEM

Build on OpenAI function calling -- migrating to Gemini costs days.
Build on Claude system prompts -- Ollama needs a full rewrite.
Lock-in vector: API surface, not pricing.

CEXAI: nucleus never calls the provider directly. It calls `cex_8f_runner.py`.
Runner reads `nucleus_models.yaml`, picks backend, adapts. Provider-specific
code: one file. Not spread across 300 artifacts.

ORM analogy: SQL does not change when you swap Postgres for MySQL.
8F does not change when you swap Claude for Gemini.

## [1:30-3:00] CONCEPT

**Three-layer abstraction (ORM analogy).**

```
Nucleus (8F reasoning)           <- provider-agnostic
cex_router_v2.py                 <- provider selection
nucleus_models.yaml              <- configuration surface
Claude | Gemini | Codex | Ollama <- runtime adapters
```

SQL queries do not change when you swap Postgres for MySQL.
8F pipeline does not change when you swap Claude for Gemini.

**Tier table** (`nucleus_models.yaml tiers:`):

| Tier | Mode | Models |
|------|------|--------|
| full_8f | A | Opus, Sonnet, Haiku |
| f6_generation | B | Gemini Flash, GPT |
| preflight_aux | B read-only | Codex |
| unsupported | blocked | raw Ollama |

**Mode A:** one model, all 8 stages.
**Mode B:** Opus (F1-F4) writes prompt_package -> cheap model (F6) generates
-> tools (F7-F8) validate. Worker needs no reasoning.

## [3:00-5:00] DEMO

**Step 1. Read the config.**

```yaml
# nucleus_models.yaml -- N03
n03:
  cli: claude
  model: opus
  tier: full_8f
  fallback_chain:
    - {cli: codex,  model: gpt-5,                tier: preflight_aux}
    - {cli: gemini, model: gemini-2.5-flash-lite, tier: f6_generation}
    - {cli: ollama, model: gemma4:26b,            tier: unsupported}
```

Opus Mode A -> Codex read-only -> Gemini Flash Mode B -> Ollama (blocked).

**Step 2. Probe.** `cex_router_v2.py --kind knowledge_card --signature production_kc`
-> `{"backend": "claude-opus-4-6", "reason": "production_kc: no fabrication"}`.

**Step 3. Mode B dry-run.**

```
$ python _tools/cex_8f_runner.py "build knowledge_card react_hooks" \
    --mode B --model gemini-2.5-flash-lite --dry-run
Stage 1: claude-opus-4-6  F1-F4 -> prompt_package
Stage 2: gemini-flash     F6 only
Stage 3: tools            F7-F8
```

Opus thinks. Flash writes. ~10x cheaper.

## [5:00-7:00] DEEP DIVE

**Tier detection (`cex_router_v2.get_mode`).**

```python
def get_mode(model_name: str) -> str:
    for tier_name, tier_def in tiers.items():
        for m in tier_def.get("models", []):
            if m in model_name or model_name in m:
                return tier_def.get("mode", "A") or "A"
    return "A"
```

`get_mode("gemini-2.5-flash-lite")` -> `"B"`. `get_mode("claude-haiku-4-5")` -> `"A"`.
Haiku: STRESS_TEST 9/9 Mode A. Full pipeline at Haiku price.

**Fallback chain.** `cex_cli_resolver.py` returns first healthy entry.
Ollama: always available, tier=unsupported (preflight only, no nucleus builds).

**prompt_package anatomy.** Written to `.cex/runtime/packages/pp_{task}_{date}.md`:
kind/pillar (F1) + ISOs (F2) + top-5 KCs (F3) + plan (F4) + F6 directive.
Cheap model reads it, executes F6. Reasoning pre-done by Opus.

## [7:00-8:30] EXERCISE

**Step 1 (2 min): Add Ollama fallback.**

Add to your nucleus in `nucleus_models.yaml`:
`- {cli: ollama, model: gemma4:26b, tier: unsupported}`

Run `cex_router_v2.py --task n03_task.md` -- confirm Claude primary.
Unset `ANTHROPIC_API_KEY`, run again -- confirm fallback fires.

**Step 2 (3 min): Trigger Mode B.**

```
$ python _tools/cex_8f_runner.py "build knowledge_card test" \
    --mode B --model claude-haiku-4-5 --dry-run
```

Open `.cex/runtime/packages/`. Verify F1-F4 compiled in, F6 directive at bottom.

**Step 3 (optional): Force a tier.**

Add `gemini-2.5-flash` to `tiers.full_8f.models`. Run `get_mode("gemini-2.5-flash")`
-> `"A"`. Revert.

## [8:30-9:30] RECAP

**1. nucleus_models.yaml is the only provider surface.** One file: CLI, model,
tier, fallback_chain per nucleus. No code changes. `get_tier(model)` reads it.

**2. Mode A = full_8f. Mode B = decomposed (10x cheaper).**
Opus writes prompt_package (F1-F4); cheap model executes F6; tools do F7-F8.
Auto-detected via tier. Haiku qualifies for Mode A -- use it for savings.

**3. Fallback chains are ordered.** First healthy provider wins.
Ollama: always-available, tier=unsupported (preflight only, no builds).

## [9:30-10:00] CTA

[VISUAL: `git log --oneline -1` -> same artifact, different backend, same commit.]

Same artifact. Different provider. Same commit format. That is sovereignty.

github.com/GatoaoCubo/cex -- star it. Episode 10: 8F + 7 nuclei +
multi-runtime = your JARVIS. Clone-to-deployed in ten minutes.

## Accessibility Notes

- 4.5:1 contrast (WCAG 2.2 AA SC 1.4.3). Closed captions required (WCAG 1.2.2).
- Code blocks: min 14px monospace, no color-only meaning (WCAG 1.4.1).
- Speaker notes: production-only.

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 | In-player survey (3 questions) | End of video |
| L2 | Items a01-a03 | Immediately after |
| L3 | "Did you edit nucleus_models.yaml?" | 14 days |
| L4 | Provider-switch events in cohort repos | 90 days |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ep02_mechanic_8f_pipeline]] | upstream | 0.72 |
| [[ep09_driver_multi_runtime]] | sibling | 0.68 |
| [[p05_cm_ep10_build_your_jarvis]] | downstream | 0.55 |
| [[p01_kc_8f_pipeline]] | related | 0.51 |
| [[n00_course_module_manifest]] | related | 0.31 |
