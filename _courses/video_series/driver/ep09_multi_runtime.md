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
tldr: "Episode 9: CEXAI runs on Claude, GPT, Gemini, and Ollama with zero lock-in -- same artifacts, same pipeline, same quality gates. Mode B splits thinking vs generating to cut cost 10x."
learning_outcomes:
  - id: lo01
    verb: List
    bloom_level: Apply
    statement: "List the 4 CEXAI runtimes and select the appropriate one given a cost, privacy, or availability constraint."
  - id: lo02
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate the sovereignty benefit of local Ollama versus cloud providers by assessing data residency, cost, and migration risk."
  - id: lo03
    verb: Explain
    bloom_level: Apply
    statement: "Explain Mode B decomposition -- how a cheap model handles F6 generation while an expensive model handles F1-F4 reasoning -- and calculate the cost implication."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Your client has strict data privacy requirements and no API budget. Which CEXAI runtime fits?"
    options: ["Claude (Anthropic)", "GPT/Codex (OpenAI)", "Gemini Flash (Google)", "Ollama (local)"]
    correct: [3]
  - id: a02
    type: short_answer
    bloom_level: Evaluate
    outcome_ref: lo02
    prompt: "If OpenAI raised prices 10x tomorrow, what would a CEXAI user lose? What would a ChatGPT-only user lose? State your evaluation in 2-3 sentences."
  - id: a03
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo03
    prompt: "In Mode B decomposition, which model handles F6 PRODUCE (generation)?"
    options: ["The expensive Opus model doing reasoning", "The cheap Haiku or Gemini Flash model", "The CLI tools (cex_doctor.py)", "The git repository"]
    correct: [1]
tags: [course_module, video, driver, multi_runtime, sovereignty, ollama, mode_b, cexai]
related:
  - "[[ep02_driver_8f_pipeline]]"
  - "[[ep01_driver_what_is_cexai]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[p05_cm_ep10_build_your_jarvis]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Episode 9 of 10. Target: entrepreneur or developer locked into one AI provider. Prereq:
Ep 02 (8F Pipeline). Bloom floor: Apply. Bloom ceiling: Evaluate. Analogy density: 50%.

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

[Tone: calm. Slow down on the analogies.]
[VISUAL: Title card: "4 runtimes. Zero lock-in. Same artifacts."]

Three analogies. Pick the one that clicks for your audience.

[VISUAL: Car.] **The Car.** Same car, same dashboard, same destination -- you choose
fuel by price and availability. Gasoline, electric, hydrogen. CEXAI works the same:
Claude, Gemini, GPT, Ollama -- you choose the runtime. The brain comes with you.

[VISUAL: Bible.] **The Bible.** Translated into 3,000+ languages. Content unchanged.
Runtime changes. CEXAI artifacts are the content; providers are the languages.

[VISUAL: Game controller.] **Cross-Platform Saves.** PS5 save works on PC, Xbox,
Nintendo. Character. Inventory. Progress. Not locked to one console. CEXAI is
cross-platform saves for your AI brain -- every insight in YOUR git repo.

[Speaker note: business owners: car. Educators: bible. Developers: game.]

## [3:00-5:00] DEMO

[Tone: practical. Terminal is the star. Resist filling silence.]
[VISUAL: Real editor open on nucleus_models.yaml]

One config file controls everything.

[VISUAL: Show .cex/config/nucleus_models.yaml]

```yaml
n03:
  model: claude-opus-4-6
  fallback_chain: [claude, gemini, codex, ollama]
```

[Speaker note: read it aloud. Then say: "That is all of it."]

To move N03 from Claude to Gemini: change one line. The builder ISOs, the quality
gates, the 8F pipeline -- identical. The artifacts your brain has accumulated: still
there. Nothing migrates because nothing was ever in Claude's server. It is in your
git repo.

[VISUAL: Switch line to gemini. Show cex_doctor running. Green output.]

Now Mode B. [VISUAL: Split screen: LEFT Opus thinking, RIGHT Haiku generating.]

Opus runs F1 through F4. Reasoning, planning, context. Costs tokens. Then it writes
a prompt_package -- a structured brief -- and hands it to Haiku. Haiku runs F6.
Generation only. Haiku is ten times cheaper. Then tools run F7 and F8: validation,
compile, commit. Zero tokens for those.

[VISUAL: Show prompt_package .md file appearing in .cex/runtime/packages/]

Same quality gates. Same artifact structure. Ten times cheaper generation.

## [5:00-7:00] DEEP DIVE

[Tone: educational density. Driver tier: reinforce; Mechanic/Architect: extend.]

Four runtimes. Know when to use each.

[VISUAL: Table appears line by line.]

**Claude** (Anthropic) -- primary tier. Deepest tool integration. Mode A: runs F1-F8
autonomously. Use for full builds, complex reasoning, council review.

**GPT/Codex** (OpenAI) -- strong fallback. Code-heavy tasks. Mode B: F6 generation
from prompt_package. Use when Claude quota is exhausted or for code-specific nuclei.

**Gemini Flash** (Google) -- free tier gateway. Fast, cheap. Mode B only. Use for
high-volume F6 generation where cost matters more than reasoning depth.

**Ollama** (local) -- full sovereignty. Zero API cost. Private. Offline. Use when
data cannot leave the machine, budget is zero, or internet is unavailable. Requires
Mode B with pre-compiled prompt_packages (raw Ollama blocked from Mode A).

[VISUAL: Sovereignty = your git repo, not their server.]

Here is what sovereignty means in practice: your brain is a git repository. Commit
history is your intelligence audit trail. Every artifact, every quality score, every
improvement -- version-controlled and owned by you. The provider processes text and
returns text. The intelligence stays local.

Provider goes down? Switch. Price spikes? Switch. New model beats all benchmarks?
Switch. Migration cost: one line in a YAML file.

[VISUAL: "Zero migration cost because the artifacts are the brain."]

## [7:00-8:30] EXERCISE

[Tone: direct. Camera forward. This lands best with silence after each question.]
[VISUAL: White slide. Text appears as spoken.]

Check your AI dependency right now. Three questions.

**One.** If OpenAI shut down tomorrow, what would you lose? Your prompts? Your
workflows? Your entire trained context?

[VISUAL: Pause. Two seconds.]

**Two.** What would it cost -- in time and money -- to rebuild those on a new
provider?

[VISUAL: Pause. Two seconds.]

**Three.** Can you run your AI work offline, on your laptop, for zero cost?

[VISUAL: Pause. Three seconds.]

[Speaker note: do not rush to the solution. Let the silence work.]

With CEXAI: nothing lost. No rebuild cost. Yes, offline. Your brain is in your repo.
Clone it. Point it at Ollama. Keep working.

Your assignment: open `.cex/config/nucleus_models.yaml` in the starter repo. Find
your nucleus. Change the fallback chain to include ollama as last resort. Commit it.
You now have a fallback that never fails.

## [8:30-9:30] RECAP

[Tone: warm, confident. Three bullets, no rushing.]
[VISUAL: Three bullets appear one at a time.]

**1.** Four runtimes, zero lock-in. Claude for depth, GPT for code, Gemini for free
tier generation, Ollama for sovereignty. One config file, one line to switch.

**2.** Mode B splits expensive thinking (Opus, F1-F4) from cheap generation (Haiku
or Flash, F6). Tools handle validation. Ten times cheaper, same quality gates.

**3.** Your brain is in YOUR git repo -- not on any provider's server. That is
sovereignty. Episode 10: assemble everything -- 8F, 7 nuclei, multi-runtime -- into
your personal JARVIS.

## [9:30-10:00] CTA

[Tone: genuine, forward-looking.]
[VISUAL: github.com/GatoaoCubo/cex]

If the idea of owning your AI brain -- not renting it -- resonates: subscribe and
hit the bell.

Episode 10 is the capstone. We wire 8F plus all 7 nuclei plus multi-runtime into
one working system. Your JARVIS. Built in ten minutes. Open-source.
github.com/GatoaoCubo/cex -- in the description.

See you in the finale.

## Accessibility Notes

- 4.5:1 contrast on visual text (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only signals (WCAG 1.4.1)
- Terminal font minimum 14px; syntax highlighting not relied upon for meaning
- Speaker notes: production-only, never displayed to learners

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a03 | Immediately after |
| L3 Behavior | "Did you add Ollama to your fallback chain?" check-in | 14 days post-watch |
| L4 Results | Cohort-level provider-switch events | 90-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ep02_driver_8f_pipeline]] | upstream (prerequisite) | 0.71 |
| [[ep01_driver_what_is_cexai]] | upstream | 0.58 |
| [[p01_kc_8f_pipeline]] | related | 0.50 |
| [[p05_cm_ep10_build_your_jarvis]] | downstream | 0.55 |
| [[n00_course_module_manifest]] | related | 0.31 |
