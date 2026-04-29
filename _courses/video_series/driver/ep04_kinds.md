---
id: ep04_driver_kinds
kind: course_module
pillar: P05
nucleus: n04
title: "Labels That Make AI Smart -- Kinds (300+)"
version: 1.0.0
quality: null
tier: driver
language: en
module_number: 4
course: cexai_video_series
domain: kinds_taxonomy
difficulty: beginner
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text]
bloom_levels: [Remember, Analyze]
episode: 4
series: driver
concept: kinds
analogy_set: [car, bible, game]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 2
instructor_led: false
prerequisites: [ep01_driver_what_is_cexai]
tldr: "Episode 4: CEXAI kinds are typed labels for AI output -- 300+ types, each with a schema, a builder, and quality gates -- turning untyped text into searchable, composable, governed knowledge assets."
learning_outcomes:
  - id: lo01
    verb: Recall
    bloom_level: Remember
    statement: "Name 5 different CEXAI kinds from memory."
  - id: lo02
    verb: Explain
    bloom_level: Understand
    statement: "Explain why typed AI output is more valuable than untyped text."
  - id: lo03
    verb: Analyze
    bloom_level: Analyze
    statement: "Given 3 AI outputs, identify the most appropriate kind for each."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Remember
    outcome_ref: lo01
    prompt: "Which of these is a valid CEXAI kind?"
    options: ["smart_note", "knowledge_card", "ai_document", "brain_file"]
    correct: [1]
  - id: a02
    type: short_answer
    bloom_level: Understand
    outcome_ref: lo02
    prompt: "In the library analogy: what happens when books have blank spines?"
  - id: a03
    type: multiple_choice
    bloom_level: Analyze
    outcome_ref: lo03
    prompt: "An AI-generated competitive analysis belongs to which kind?"
    options: ["prompt_template", "knowledge_card", "agent", "landing_page"]
    correct: [1]
tags: [course_module, video, roteiro, driver, kinds, taxonomy, cexai, type-system]
related:
  - "[[ep01_driver_what_is_cexai]]"
  - "[[ep03_driver_twelve_pillars]]"
  - "[[ep05_driver_nuclei]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Episode 4 of the CEXAI Driver Series. Builds on the CEXAI brain concept (Ep 1), the
8F protocol (Ep 2), and the 12 pillars (Ep 3). This episode introduces kinds -- the
300+ typed labels that make every AI output machine-readable, searchable, and composable.
Target: entrepreneur who has used ChatGPT for months with zero system for their outputs.
Three analogy tracks: car (part numbers), bible (text genres), game (item inventory).

## [0:00-0:30] HOOK

[VISUAL: Black screen. Text fades in: "What if every piece of AI output had a label --
and that label told any system exactly what it is and what to do with it?"]
[Tone: quiet, precise. No music. Let the question sit.]

You have generated hundreds of AI outputs. Business plans. Competitive analyses.
Email drafts. Social posts. Agent instructions.

[VISUAL: Folder icon. Files cascade in -- all named "Untitled" or "output_final_v3".]

Where are they now? Can you find the one you need? Can your AI reference yesterday's
best work today?

[VISUAL: Folder closes. Black. Cut to face.]

The problem is not memory. The problem is labels.

## [0:30-1:30] PROBLEM

[Tone: measured, building. Each point lands cleanly.]
[VISUAL: List builds on screen -- one line per beat.]

**Untyped AI output is invisible.** A "business plan" in ChatGPT is just text. No label.
No structure. No machine knows what it is or what to do with it.

**Invisible output cannot be searched.** You cannot ask your system "show me all
competitive analyses from Q1." There is no type. There is no filter. There is just a
folder of files with timestamps.

**Invisible output cannot be composed.** Typed output means one artifact can feed
another automatically. Untyped output means you paste manually -- every time.

[VISUAL: Library aisle. Every spine blank. Camera slowly tracks.]
[Speaker note: pause one full second on the blank spines. Do not fill the silence.]

Imagine a library where every book has a blank spine. Thousands of books. Nothing
findable. Librarians re-read entire shelves just to locate one chapter.

That is your AI output folder right now. CEXAI gives every book a spine. 300+ spines.

## [1:30-3:00] CONCEPT

[Tone: calm confidence. The reveal. Slow down on the analogy trio.]
[VISUAL: Title card: "Kinds -- typed labels for every AI output."]

Three analogies. Use the one that fits your world.

[VISUAL: Car parts diagram, part numbers labeled.]
**The Car.** Every component in a car has a part number. The alternator is not
"that electrical thingy." It is part number 12345 with exact voltage specs, compatible
models, and the supplier who built it. When the mechanic orders part 12345, the right
component arrives in hours. Kinds are part numbers for AI output. `knowledge_card`.
`agent`. `landing_page`. `prompt_template`. Exact. Findable. Composable.

[VISUAL: Bible open -- Psalms, Proverbs, Gospel text side by side.]
**The Bible.** A Psalm is not a Proverb is not a Gospel. Each has a structure, a
purpose, and a reading protocol. You know what to expect before you read the first word
because the genre label tells you. Kinds give AI output the same precision. A
`scoring_rubric` has different fields than a `system_prompt`. Both are typed. Both are
readable by any tool -- human or machine -- that knows the type system.

[VISUAL: RPG inventory grid -- sword, potion, scroll each with stats.]
**The Game.** In any RPG, your inventory is typed. Sword (damage, weight, rarity).
Potion (effect, duration, stack size). Scroll (spell, single-use, level req). You
never confuse a sword for a potion because each has a type with defined properties.
Kinds are the item classification system for your AI inventory. 300+ item types. Each
with its own stats -- its own required fields, quality gates, and builder.

[Speaker note: business owners lock to car. Educators to bible. Everyone who games will
feel the RPG instantly. Run all three -- the analogy that sticks varies by person.]

## [3:00-5:00] DEMO

[Tone: practical. Let the structure speak.]
[VISUAL: Terminal window. `kinds_meta.json` scrolling -- 300+ entries.]

This is `.cex/kinds_meta.json` -- the kind registry. Every kind in the system.
300 entries. Growing with every community contribution. Let me show you three.

[VISUAL: Extract three entries side by side.]

`knowledge_card` -- pillar P01 (Knowledge). Used for research briefs, competitive
analyses, glossary entries. Builder: 12 instruction files that know exactly how to
produce a knowledge card. Max size: 4096 bytes. Required fields: id, kind, pillar,
title, version, quality, tags.

`landing_page` -- pillar P05 (Output). Used for product pages, opt-in pages, course
sales pages. Builder: different 12 files, optimized for conversion structure. Max size:
8192 bytes. Required fields include audience, cta, and value_proposition.

`agent` -- pillar P02 (Model). The AI specialist itself. Purpose, tools, constraints,
fallback behavior. Builder: another set of 12 files. Schema enforced by cex_doctor.py.

[VISUAL: Run `python _tools/cex_doctor.py` on a knowledge_card.]
[Output: "H01: PASS. H02: PASS. H03: PASS. H04: quality=null. H05: PASS. H06: 2847 bytes."]
[Speaker note: read the gate numbers aloud. Gate names are not needed -- just the passes.]

Same type system. Wildly different kinds. Every one governed by the same quality gates.

## [5:00-7:00] DEEP DIVE

[Tone: educational, connecting the prior episodes.]
[VISUAL: Triangle diagram: 8F (HOW) + 12P (WHERE) + Kinds (WHAT).]

You have now seen all three legs of the CEXAI triad.

**8F** (Episode 2) is the HOW. The pipeline of 8 reasoning steps that runs on every
task. No exceptions. HOW every artifact gets built.

**12 Pillars** (Episode 3) is the WHERE. The 12 domains -- Knowledge, Model, Prompt,
Tools, Output, Schema, Evaluation, Architecture, Config, Memory, Feedback, Orchestration.
WHERE every artifact lives.

**Kinds** is the WHAT. The precise type of artifact within a pillar. WHAT it is.

Every single artifact in CEXAI is the intersection of all three:
- built by 8F (HOW)
- living in a pillar (WHERE)
- labeled by a kind (WHAT)

[VISUAL: Grid. Row = 12 pillars. Column = example kinds per pillar.]

A `system_prompt` lives in P03 (Prompt). A `quality_gate` lives in P11 (Feedback). A
`workflow` lives in P12 (Orchestration). The pillar tells the system which domain owns
it. The kind tells the system what type of work it represents. Together: zero ambiguity.

[Speaker note: pause here. Let them absorb the triad before the exercise.]

One more thing. Kinds compose. A `knowledge_card` feeds a `system_prompt`. A
`scoring_rubric` governs a `quality_gate`. A `workflow` chains `agents`. The entire
system is a typed graph. Every edge is a known relationship. That is the X in CEXAI --
Exchange. Intelligence compounds because the parts have names and the names have contracts.

## [7:00-8:30] EXERCISE

[Tone: direct. Camera straight ahead.]
[VISUAL: White slide. Text appears as spoken.]

Here is your exercise. Do not skip it. This is where kinds become real.

Think about the last five things you generated with AI this week. A plan. A post. An
analysis. A set of instructions for the AI itself. A template you use every Monday.

Now name the kind. Not the topic -- the kind. What type of output is it?

[VISUAL: Table builds as examples land.]

A competitive analysis? That is a `knowledge_card`.
Instructions you give the AI for tone and format? That is a `system_prompt`.
A reusable post template you use every week? That is a `prompt_template`.
A step-by-step workflow for your content process? That is a `workflow`.
A page designed to get opt-ins? That is a `landing_page`.

[Speaker note: slow down on each label. Let them match their own work.]

Five outputs. Five kinds. Now imagine each one has a quality score, required fields,
and a builder that knows exactly how to produce it better next time.

[VISUAL: Three question marks fade in.]
Can you search for all your `knowledge_card` artifacts from last quarter?
Can your AI automatically load your best `system_prompt` at the start of every session?
Can a teammate use your `workflow` without a single explanation from you?

[Speaker note: long pause after the third. Do not fill it. These are not rhetorical --
they are diagnostic. The silence is the learning.]

With kinds, yes. All three. Every time.

## [8:30-9:30] RECAP

[Tone: warm, confident.]
[VISUAL: Three bullets appear one at a time.]

**1.** Kinds are typed labels for AI output. 300+ types. Each with a schema, a builder,
and quality gates. Nothing unnamed. Nothing invisible.

**2.** Types enable search, composition, and governance. Typed output compounds.
Untyped output evaporates. The label is not bureaucracy -- it is the entire value.

**3.** The CEXAI triad: 8F builds it. 12 Pillars organize it. Kinds label it.
That is the complete grammar of a governed AI brain.

## [9:30-10:00] CTA

[Tone: genuine. Not a pitch.]
[VISUAL: github.com/GatoaoCubo/cex]

Open the repo. Find `.cex/kinds_meta.json`. Scroll it. Three hundred entries. Pick
five that match your business. Those are your first five labels.

Episode 5: the 7 specialists who build these kinds. Each one obsessed with a domain.
Each one driven by a sin. That is next. Subscribe -- you will want to meet them.

Open-source. Free. github.com/GatoaoCubo/cex -- in the description. See you in Ep 5.

## Accessibility Notes

- 4.5:1 contrast on visual text (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only signals (WCAG 1.4.1)
- Speaker notes: production-only, never displayed

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a03 | Immediately after |
| L3 Behavior | "Named 5 AI outputs with kinds?" check-in | 14 days post-watch |
| L4 Results | Cohort-level reporting | 90-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ep01_driver_what_is_cexai]] | upstream | 0.71 |
| [[ep03_driver_twelve_pillars]] | upstream | 0.66 |
| [[ep05_driver_nuclei]] | downstream | 0.62 |
| [[p01_kc_8f_pipeline]] | related | 0.44 |
| [[n00_course_module_manifest]] | related | 0.31 |
