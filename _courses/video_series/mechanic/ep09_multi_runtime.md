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
tldr: "Configure nucleus_models.yaml, understand router tier detection, run Mode A vs Mode B -- provider independence in YAML."
learning_outcomes:
  - id: lo01
    verb: Configure
    bloom_level: Apply
    statement: "Configure nucleus_models.yaml to route a nucleus through a multi-provider fallback chain."
  - id: lo02
    verb: Differentiate
    bloom_level: Analyze
    statement: "Differentiate Mode A (full_8f) and Mode B (f6_generation) by model tier and cost tradeoffs."
  - id: lo03
    verb: Trace
    bloom_level: Analyze
    statement: "Trace the router path: get_tier() -> get_mode() -> prompt_package dispatch."
assessment_items:
  - id: a01
    type: code_task
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Add ollama/gemma4:26b to N03 fallback_chain. Run cex_router_v2.py --kind knowledge_card. Confirm backend output."
  - id: a02
    type: multiple_choice
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "gemini-2.5-flash-lite dispatched. Which stages run?"
    options: ["F1-F8", "F6 only", "F7-F8 only", "None (blocked)"]
    correct: [1]
  - id: a03
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo03
    prompt: "What does get_mode('claude-haiku-4-5') return and why? Show the YAML path."
tags: [course_module, video, mechanic, multi_runtime, nucleus_models, router, mode_b, fallback_chain]
related:
  - "[[ep02_mechanic_8f_pipeline]]"
  - "[[ep09_driver_multi_runtime]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[p05_cm_ep10_build_your_jarvis]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Ep 9 of 10. Mechanic tier. Prerequisite: Ep 02 (8F Pipeline -- Mechanic). Bloom range:
Apply -> Analyze. Target: developer adding provider independence to a CEXAI deployment.

All configuration lives in `.cex/config/nucleus_models.yaml`. The router reads it at
runtime. Switching providers is a YAML edit, not a code change. This episode shows
exactly how.

## [0:00-0:30] HOOK

[VISUAL: Terminal. Two commands, two different backends -- identical artifact.]

```
$ python _tools/cex_router_v2.py --kind knowledge_card
backend: claude-opus-4-6  reason: production_kc

# change 2 chars in nucleus_models.yaml -> tier: f6_generation
$ python _tools/cex_router_v2.py --kind knowledge_card
backend: gemini-2.5-flash-lite  reason: f6_generation tier; F6 only
```

Same knowledge. Any brain. Your YAML.

## [0:30-1:30] PROBLEM

[Tone: direct. State the engineering problem.]

Every cloud AI SDK exposes a provider-specific interface. Build on OpenAI function
calling -- migrating to Gemini costs days. Build on Claude system prompts -- Ollama
needs a full rewrite. Lock-in vector: API surface, not pricing.

CEXAI's answer: the nucleus never calls the provider directly. It calls
`cex_8f_runner.py`. The runner reads `nucleus_models.yaml`, picks the backend,
adapts the call. Provider-specific code lives in one file, not spread across
300 artifacts.

Database abstraction layer analogy (industry: ORM): your SQL queries do not
change when you swap Postgres for MySQL. CEXAI: your 8F pipeline does not change
when you swap Claude for Gemini.

## [1:30-3:00] CONCEPT

[Tone: architectural. One concept per visual.]

**The abstraction model.** Three layers:

```
Nucleus (8F reasoning)          <-- provider-agnostic
        |
cex_router_v2.py                <-- provider selection
        |
nucleus_models.yaml             <-- configuration surface
        |
Claude | Gemini | Codex | Ollama <-- runtime adapters
```

[VISUAL: Replace the bottom row with "Postgres | MySQL | SQLite | SQLite-mem" to
show the ORM analogy. Then restore provider names.]

**Tiers.** The router does not pick providers randomly. It reads a tier table:

| Tier | Mode | Models |
|------|------|--------|
| full_8f | A | Opus, Sonnet, Haiku |
| f6_generation | B | Gemini Flash, GPT |
| preflight_aux | B (read-only) | Codex |
| unsupported | blocked | raw Ollama |

Tier determines mode. Mode determines which 8F stages the model executes.

**Mode A:** one model, all eight stages. Autonomous.
**Mode B:** Stage 1 (Opus: F1-F4) writes a prompt_package. Stage 2 (cheap model:
F6 only) reads it and generates. Stage 3 (tools: F7-F8) validates and commits.

This is container orchestration: the orchestrator (Opus) writes the work spec;
the worker container (Haiku/Flash) executes only the assigned stage.

## [3:00-5:00] DEMO

[VISUAL: Split -- editor left, terminal right. No voiceover during typing.]

**Step 1. Read the config (N03 entry).**

```yaml
# .cex/config/nucleus_models.yaml
n03:
  cli: claude
  model: opus
  tier: full_8f
  fallback_chain:
    - {cli: codex,  model: gpt-5,                tier: preflight_aux}
    - {cli: gemini, model: gemini-2.5-flash-lite, tier: f6_generation}
    - {cli: ollama, model: gemma4:26b,            tier: unsupported}
```

Primary=Claude Opus (Mode A). Codex quota exhausted -> Gemini Flash (Mode B).
All cloud down -> Ollama (blocked: zero deliverables per STRESS_TEST).

**Step 2. Probe.**

```
$ python _tools/cex_router_v2.py --kind knowledge_card --signature production_kc
{"backend": "claude-opus-4-6", "reason": "production_kc: no fabrication", ...}
```

**Step 3. Mode B dry-run.**

```
$ python _tools/cex_8f_runner.py "build knowledge_card react_hooks" \
    --mode B --model gemini-2.5-flash-lite --dry-run
Stage 1 (THINK): claude-opus-4-6  F1-F4 -> pp_react_hooks_20260429.md
Stage 2 (GENERATE): gemini-2.5-flash-lite  F6 only <- reads prompt_package
Stage 3 (VALIDATE): cex_doctor.py + cex_compile.py  F7-F8
```

Opus thinks. Flash writes. Tools validate. ~10x cheaper than Mode A.

## [5:00-7:00] DEEP DIVE

[Tone: code-first. Show the actual function signatures.]

**Tier detection (`cex_router_v2.get_mode`, line 340).**

```python
def get_mode(model_name: str) -> str:
    for tier_name, tier_def in tiers.items():
        for m in tier_def.get("models", []):
            if m in model_name or model_name in m:
                return tier_def.get("mode", "A") or "A"
    return "A"  # safe default
```

`get_mode("gemini-2.5-flash-lite")` -> `f6_generation.models` -> `"B"`.
`get_mode("claude-haiku-4-5")` -> `full_8f.models` -> `"A"`.

Haiku: STRESS_TEST 9/9 Mode A. Full pipeline at Haiku price. Use it.

**Fallback chain resolution.** `cex_cli_resolver.py` iterates `fallback_chain`,
calls `provider_healthy(entry["cli"])`, returns first healthy entry.
Ollama is always available (zero cost) but tier=unsupported: use for preflight
context assembly only, not nucleus builds.

**prompt_package anatomy (Mode B).** Written by Stage 1 to
`.cex/runtime/packages/pp_{task}_{date}.md`. Contains: resolved kind/pillar,
distilled builder ISOs (F2), top-5 KCs + examples (F3), section plan (F4),
and a F6 directive: "Write the artifact. Use above context only." The cheap
model reads this, executes F6. Zero reasoning required -- Opus did it.

## [7:00-8:30] EXERCISE

[VISUAL: Editor open on nucleus_models.yaml. Terminal beside it.]

Three-step exercise. Each step is independent -- stop at any point.

**Step 1 (2 min): Add Ollama fallback.**

Open `.cex/config/nucleus_models.yaml`. Add to your main nucleus:

```yaml
  fallback_chain:
    - {cli: ollama, model: gemma4:26b, tier: unsupported}
```

Run: `python _tools/cex_router_v2.py --task .cex/runtime/handoffs/n03_task.md`
Backend shows Claude (primary healthy). Unset `ANTHROPIC_API_KEY`. Run again.
Confirm fallback fires.

**Step 2 (3 min): Trigger Mode B.**

```
$ python _tools/cex_8f_runner.py "build knowledge_card test_entry" \
    --mode B --model claude-haiku-4-5 --dry-run
```

Open the prompt_package in `.cex/runtime/packages/`. Verify F1-F4 compiled in
and F6 directive at bottom.

**Step 3 (optional): Force a tier override.**

Add `gemini-2.5-flash` to `tiers.full_8f.models` in nucleus_models.yaml. Run
`get_mode("gemini-2.5-flash")` -> returns `"A"`. Revert after verifying.

## [8:30-9:30] RECAP

[VISUAL: Three bullets, one at a time. Code-weight font.]

**1. nucleus_models.yaml is the provider surface.** One YAML file controls
which CLI, which model, which tier, and the full fallback chain per nucleus.
No code changes. `cex_router_v2.get_tier(model)` reads it at dispatch time.

**2. Mode A = full_8f (Claude/Haiku). Mode B = decomposed.**
Mode B: Opus compiles F1-F4 into a `prompt_package`; a cheap model executes F6;
tools run F7-F8. 10x cost reduction. Same quality gates. Auto-detected via tier.

**3. Fallback chains are ordered.** First healthy provider wins. Ollama is
always-available but tier=unsupported (zero artifact production). Use it for
preflight context assembly, not nucleus builds.

## [9:30-10:00] CTA

[VISUAL: terminal. `git log --oneline` shows a commit.]

```
$ git log --oneline -1
a3f2c1b [N03] knowledge_card_react_hooks: Mode B, gemini-flash, 8.9/10
```

Same artifact. Different provider. Same commit format. That is sovereignty.

github.com/GatoaoCubo/cex -- star it. Episode 10: wire 8F + 7 nuclei +
multi-runtime into one working JARVIS. Clone-to-deployed in ten minutes.

## Accessibility Notes

- 4.5:1 contrast minimum (WCAG 2.2 AA SC 1.4.3)
- Closed captions required for all terminal audio (WCAG 1.2.2)
- Code blocks: minimum 14px monospace, no color-only meaning (WCAG 1.4.1)
- YAML and Python snippets must be readable without syntax highlighting
- Speaker notes: production-only, not displayed

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Items a01-a03 | Immediately after |
| L3 Behavior | "Did you edit nucleus_models.yaml?" | 14 days post-watch |
| L4 Results | Provider-switch events in cohort repos | 90-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ep02_mechanic_8f_pipeline]] | upstream (prerequisite) | 0.72 |
| [[ep09_driver_multi_runtime]] | sibling (driver tier) | 0.68 |
| [[p01_kc_8f_pipeline]] | related | 0.51 |
| [[p05_cm_ep10_build_your_jarvis]] | downstream | 0.55 |
| [[n00_course_module_manifest]] | related | 0.31 |
