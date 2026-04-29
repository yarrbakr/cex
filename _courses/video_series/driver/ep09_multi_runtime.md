---
id: ep09_driver_multi_runtime
kind: course_module
pillar: P05
nucleus: n04
title: "Works Everywhere -- Multi-Runtime Sovereignty"
version: 1.0.0
quality: null
tier: driver
language: en
module_number: 9
course: cexai_video_series
domain: multi_runtime
difficulty: intermediate
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text]
bloom_levels: [Apply, Evaluate]
episode: 9
series: driver
concept: multi_runtime
analogy_set: [car, bible, game]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 2
instructor_led: false
prerequisites: [ep02_driver_8f_pipeline]
tldr: "Ep09: CEXAI runs on Claude, GPT, Gemini, Ollama -- same artifacts, same pipeline, zero lock-in. Mode B splits thinking/generating to cut cost 10x."
learning_outcomes:
  - id: lo01
    verb: List
    bloom_level: Apply
    statement: "List the 4 CEXAI runtimes and select the right one given cost, privacy, or availability constraints."
  - id: lo02
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate local Ollama vs cloud providers on data residency, cost, and migration risk."
  - id: lo03
    verb: Explain
    bloom_level: Apply
    statement: "Explain Mode B: cheap model does F6 generation, expensive model does F1-F4 reasoning, tools do F7-F8."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Client needs strict privacy and zero API budget. Which runtime?"
    options: ["Claude", "GPT/Codex", "Gemini Flash", "Ollama (local)"]
    correct: [3]
  - id: a02
    type: short_answer
    bloom_level: Evaluate
    outcome_ref: lo02
    prompt: "If OpenAI raised prices 10x, what would a CEXAI user lose vs a ChatGPT-only user? 2-3 sentences."
  - id: a03
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo03
    prompt: "In Mode B, which model handles F6 PRODUCE?"
    options: ["Opus (reasoning)", "Haiku or Gemini Flash", "cex_doctor.py", "git repository"]
    correct: [1]
tags: [course_module, video, driver, multi_runtime, sovereignty, ollama, mode_b]
related:
  - "[[ep02_driver_8f_pipeline]]"
  - "[[ep01_driver_what_is_cexai]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[p05_cm_ep10_build_your_jarvis]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Ep 9 of 10. Target: entrepreneur or developer locked into one AI provider. Prereq:
Ep 02 (8F Pipeline). Bloom floor: Apply. Ceiling: Evaluate. Analogy density: 50%.

## [0:00-0:30] HOOK

[VISUAL: Text fades in: "What if your AI brain worked on Claude, GPT, Gemini, AND
a local model -- and switching cost you NOTHING?"]
[Tone: direct. No music.]

Every AI company says their model is the best. Pick one. Commit. Build your workflows.

[VISUAL: Chain wrapping around a laptop. Lock clicks shut.]

What they do not say: you are renting, not owning. This episode is about owning.

## [0:30-1:30] PROBLEM

[Tone: measured. Each failure mode lands concretely.]
[VISUAL: Three scenarios appear as spoken.]

**Scenario one.** OpenAI raises prices 3x. Options: pay or rebuild from scratch.

**Scenario two.** A better model launches. Switching means rewriting every prompt and
workflow. You are locked.

**Scenario three.** Your client's data cannot leave the country. No cloud. No API.
Work stops.

[VISUAL: "Your knowledge is trapped in someone else's system."]
[Speaker note: two-second pause before continuing.]

Every time you build inside one provider, you hand them the keys to your AI brain.
CEXAI takes those keys back.

## [1:30-3:00] CONCEPT

[Tone: calm. Slow on the analogies.]
[VISUAL: "4 runtimes. Zero lock-in. Same artifacts."]

**Car.** Same car, same dashboard -- choose fuel by price. Gasoline, electric,
hydrogen. CEXAI: Claude, Gemini, GPT, Ollama. You choose the runtime.

**Bible.** 3,000+ translations. Content unchanged. Runtime changes. Artifacts are
the content; providers are the languages.

**Cross-Platform Saves.** PS5 save works on PC, Xbox, Nintendo. Not locked to one
console. CEXAI is cross-platform saves for your AI brain -- in YOUR git repo.

[Speaker note: business owners: car. Educators: bible. Developers: game.]

## [3:00-5:00] DEMO

[Tone: practical. Terminal speaks. Resist filling silence.]
[VISUAL: Editor on .cex/config/nucleus_models.yaml]

```yaml
n03:
  model: claude-opus-4-6
  fallback_chain: [claude, gemini, codex, ollama]
```

[Speaker note: "That is all of it."]

Switch N03 to Gemini: one line. ISOs, quality gates, 8F pipeline: identical.
Artifacts: still there. The brain was never on Claude's server. It is in your
git repo. [VISUAL: Switch model line. cex_doctor runs. Green.]

Mode B. [VISUAL: Split -- Opus left, Haiku right.]

Opus: F1-F4 (reasoning). Writes a prompt_package. Haiku: F6 (generation only).
Ten times cheaper. Tools: F7-F8 (validate, compile, commit). Zero tokens.

Same quality gates. Same artifacts. Ten times cheaper.

## [5:00-7:00] DEEP DIVE

[Tone: structured. Driver: reinforce. Mechanic/Architect: extend.]

Four runtimes, four use cases:

| Runtime | Mode | Use when |
|---------|------|---------|
| Claude | A (F1-F8) | Full builds, council review |
| GPT/Codex | B (F6 only) | Code tasks, Claude quota full |
| Gemini Flash | B (F6 only) | High-volume generation, low cost |
| Ollama | B + pre-compiled | Zero cost, offline, data sovereignty |

[VISUAL: "Sovereignty = your git repo, not their server."]

Your brain is a git repository. Every artifact, quality score, improvement:
version-controlled, owned by you. The provider processes text. Intelligence stays
local. Provider down? One YAML line. Price spikes? One YAML line. Better model?
One YAML line.

[VISUAL: "Zero migration cost because the artifacts are the brain."]

## [7:00-8:30] EXERCISE

[Tone: direct. Camera forward. Silence after each question.]
[VISUAL: White slide. Text appears as spoken.]

Check your AI dependency. Three questions.

**One.** If OpenAI shut down tomorrow, what would you lose?
[VISUAL: Pause. Two seconds.]

**Two.** What would it cost to rebuild on a new provider?
[VISUAL: Pause. Two seconds.]

**Three.** Can you run your AI work offline, at zero cost?
[VISUAL: Pause. Three seconds. Speaker note: do not fill the silence.]

With CEXAI: nothing lost. Zero rebuild cost. Yes, offline. Brain is in your repo.

Assignment: open `.cex/config/nucleus_models.yaml`. Find your nucleus. Add ollama
at the end of the fallback chain. Commit it. You now have a fallback that never
fails.

## [8:30-9:30] RECAP

[VISUAL: Three bullets, one at a time.]

**1.** Four runtimes, zero lock-in. Claude: depth. GPT: code. Gemini Flash: free
generation. Ollama: full sovereignty. One YAML line to switch.

**2.** Mode B: Opus (F1-F4, thinking) -> Haiku/Flash (F6, generating) -> tools
(F7-F8, validating). Ten times cheaper. Same quality gates.

**3.** Brain in YOUR git repo, not a provider's server. Episode 10: wire it all.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Own your AI brain, don't rent it. Subscribe + bell.

Episode 10: 8F + 7 nuclei + multi-runtime = your JARVIS, built in ten minutes.
github.com/GatoaoCubo/cex -- description. See you in the finale.

## Accessibility Notes

- 4.5:1 contrast (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only signals (WCAG 1.4.1)
- Terminal font min 14px; highlighting not relied upon for meaning
- Speaker notes: production-only, never displayed

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Items a01-a03 | Immediately after |
| L3 Behavior | "Did you add Ollama to fallback chain?" | 14 days post-watch |
| L4 Results | Cohort provider-switch events | 90-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ep02_driver_8f_pipeline]] | upstream (prerequisite) | 0.71 |
| [[ep01_driver_what_is_cexai]] | upstream | 0.58 |
| [[p01_kc_8f_pipeline]] | related | 0.50 |
| [[p05_cm_ep10_build_your_jarvis]] | downstream | 0.55 |
| [[n00_course_module_manifest]] | related | 0.31 |
