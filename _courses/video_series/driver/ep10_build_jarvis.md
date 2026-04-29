---
id: ep10_driver_build_jarvis
kind: course_module
pillar: P05
nucleus: n04
title: "Your AI, Your Rules -- Build Your JARVIS"
version: 1.0.0
quality: null
tier: driver
language: en
module_number: 10
course: cexai_video_series
domain: build_jarvis
difficulty: intermediate
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text, code]
bloom_levels: [Analyze, Create, Evaluate]
episode: 10
series: driver
concept: build_jarvis
analogy_set: [car, bible, game]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 3
instructor_led: false
prerequisites:
  - ep01_driver_what_is_cexai
  - ep02_driver_8f_pipeline
  - ep03_driver_twelve_pillars
  - ep04_driver_kinds
  - ep05_driver_nuclei
  - ep06_driver_cli_tools
  - ep07_driver_git_intelligence
  - ep08_driver_exchange
  - ep09_driver_multi_runtime
tldr: "Capstone Ep10: all 9 CEXAI building blocks assemble into JARVIS -- clone the repo, create your first typed artifact, and start the 90-day compounding curve that no disposable AI conversation can match."
learning_outcomes:
  - id: lo01
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze how the 9 CEXAI building blocks (8F, 12P, 300+ kinds, 7 nuclei, 150+ CLI tools, git, the Exchange, 4 runtimes, quality gates) compose into a complete AI brain."
  - id: lo02
    verb: Create
    bloom_level: Create
    statement: "Clone the CEXAI repo and create your first typed artifact using a single /mission command, producing a committed knowledge_card with frontmatter and quality score."
  - id: lo03
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate the compounding value of 500 commits over 90 days versus 90 days of disposable AI conversations using the N+1 context inheritance model."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Analyze
    outcome_ref: lo01
    prompt: "Which statement best describes what changes when you wire 8F + 12P + 300 kinds together?"
    options:
      - "You get a faster ChatGPT"
      - "Each new artifact inherits context from all prior artifacts, compounding intelligence"
      - "You need a different AI model for each pillar"
      - "The 8F pipeline runs once per session, not per artifact"
    correct: [1]
  - id: a02
    type: application_task
    bloom_level: Create
    outcome_ref: lo02
    prompt: "Clone the CEXAI repo. Run: /mission 'build a competitive analysis for my market'. Paste the git log --oneline output showing your first commit."
  - id: a03
    type: short_answer
    bloom_level: Evaluate
    outcome_ref: lo03
    prompt: "A colleague says: 'I can get the same result from ChatGPT for free.' Using the N+1 inheritance argument, write a 2-sentence rebuttal explaining why artifact 500 is worth more than conversation 500."
tags: [course_module, video, driver, capstone, jarvis, build, cexai, ai-brain, compounding]
related:
  - "[[p05_cm_ep01_what_is_cexai]]"
  - "[[p05_cm_ep02_8f_pipeline]]"
  - "[[p05_cm_ep03_twelve_pillars]]"
  - "[[p05_cm_ep04_kinds]]"
  - "[[p05_cm_ep05_nuclei]]"
  - "[[p05_cm_ep06_cli_tools]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[p01_kc_cex_orchestration_architecture]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Capstone episode of the 10-episode CEXAI Driver Series. All 9 prior concepts are
active prerequisites: there is no new theory here. The payload is assembly. Target
learner has watched Ep01-Ep09 and understands the parts; this episode teaches them
to start the engine and drive. Analogy density is at its lowest (30%) per the
curriculum annealing schedule -- the learner is ready to handle the full system.

Kirkpatrick target is L3 (Behavior): the measure of success is not quiz recall but
whether the learner clones the repo and makes their first commit within 48 hours.

## [0:00-0:30] HOOK

[VISUAL: Black screen. Text fades in: "What if you could build your OWN AI -- not
rent someone else's -- and it knew everything about YOUR business?"]
[Tone: quiet, direct. No music. One breath of silence after the question.]

You've watched 9 episodes. You know how an AI brain thinks (8F). You know where
it stores knowledge (12P). You know what it creates (300+ kinds). You know who
does the work (7 nuclei). You know how to check it (150+ CLI tools). You know
how it remembers (git). You know how it shares (the Exchange). You know where
it runs (4 runtimes).

[VISUAL: 9 icons appear one per beat, then converge into a single shape.]

Today you assemble them. Your JARVIS. Just A Rather Very Intelligent System.
Not rented. Yours.

## [0:30-1:30] PROBLEM

[Tone: honest acknowledgment. No manufactured drama.]
[VISUAL: A wide canyon. Left edge: "Using ChatGPT". Right edge: "Having your own AI system".]

The gap between "using ChatGPT" and "having your own AI system" looks like a canyon.
Developers spend months building custom agents. Non-technical people feel locked out.

[VISUAL: Canyon narrows. Nine bridges appear -- one labeled per episode.]

You watched 9 episodes. You just built 9 bridges. The canyon is already closed.
You did not know it yet because you were learning each bridge separately.

[Speaker note: pause here. Let the reframe land. Do not rush to the concept.]

JARVIS is not invention. JARVIS is assembly. You have all the parts. This episode
is the ten-minute drive across all nine bridges at once.

## [1:30-3:00] CONCEPT

[Tone: calm, energizing. This is the payoff of nine episodes.]

Three ways to see what you're building.

[VISUAL: Car.] **The Car.** Nine episodes, nine systems: engine (8F), transmission
(12P), steering (kinds), crew (nuclei), instrument panel (CLI tools), navigation
(git), road network (the Exchange), fuel type (4 runtimes), and quality gauge
(quality gates). You've learned each system in isolation. Now you drive. Your first
trip does not need to be perfect. It needs to be YOURS.

[VISUAL: Bible.] **The Bible.** Nine episodes built the structure: Genesis (Ep01,
what it is), through Revelation (Ep09, any runtime, anywhere). Now LIVE the
principles. The Bible does not sit on a shelf -- it shapes decisions. Your AI brain
does not sit in a repo -- it shapes how your business thinks. One typed artifact per
week means 52 decisions your brain remembers that ChatGPT forgets.

[VISUAL: Game controller.] **The Game.** You leveled up 9 times. You have every
skill, every item, every party member. The final boss is not a monster. The final
boss is starting. Clone the repo. Run one command. Make one commit. Boss defeated.
Every session after this is new content -- your content.

[Speaker note: business owners respond to car. Educators respond to bible. Developers
respond to game. Read the room. Use one analogy deeply rather than all three lightly.]

## [3:00-5:00] DEMO

[Tone: terminal as proof. Real tools, real output, no polish theater.]
[VISUAL: Full-screen terminal.]

Step 1. Clone.

```
git clone https://github.com/GatoaoCubo/cex.git
cd cex
```

[VISUAL: Directory tree expands: N01_intelligence/, N02_marketing/, ... N07_admin/
Each with P01_knowledge/ through P12_orchestration/ inside.]

You are looking at your AI brain's skeleton. Seven nuclei. Twelve pillars each.
This is 8F + 12P + 7 nuclei made visible in a file system.

[VISUAL: Cursor blinks in Claude Code.]

Step 2. Mission.

```
/mission "build a competitive analysis for my market"
```

[VISUAL: 8F trace appears line by line.]
F1 CONSTRAIN: kind=knowledge_card, pillar=P01
F2 BECOME: intelligence-builder loaded
F3 INJECT: 4 context sources
F4 REASON: 6 competitors, 3 dimensions
F5 CALL: tools ready
F6 PRODUCE: 2847 bytes, density 0.91
F7 GOVERN: 9.2/10. Gates: 6/6.
F8 COLLABORATE: committed.

[Speaker note: do not explain every line -- just let the trace breathe. Real
infrastructure does not need narration.]

[VISUAL: `cat N01_intelligence/P01_knowledge/p01_kc_competitive_analysis.md`]
[Output shows: id, kind, pillar, quality: null, tags. Clean frontmatter.]

Step 3. Verify.

```
git log --oneline
```

[VISUAL: One line. `a1b2c3d [N01] knowledge_card: competitive analysis -- 9.2`]

[Tone: deliberate pause.]

That is your first brain moment. One commit. Typed. Governed. Permanent. Context
that artifact 2 will inherit. That artifact 3 will inherit. That artifact 500 will
stand on top of.

## [5:00-7:00] DEEP DIVE

[Tone: the investor case. Numbers speak.]
[VISUAL: Compounding curve builds on screen as each milestone is stated.]

Day 1: 1 artifact. You made it 3 minutes ago.

Week 1: 20 artifacts. One /mission per day. The brain starts to know your market,
your tone, your competitors. Context accumulates.

Month 1: 100 artifacts. Every new artifact inherits the context of the 99 before it.
Your competitive analysis in Month 2 is better than Month 1's because the brain
already knows your market. The AI did not get smarter. Your context did.

Month 3: 500 artifacts. 500 commits. 500 quality gates passed. Each artifact typed,
validated, sovereign. Each one making the next one cheaper and better to produce.

[VISUAL: Two lines on the same graph. Line A flat: "ChatGPT conversations (Day 501
starts at zero, same as Day 1)". Line B exponential: "CEXAI commits (Day 501
inherits 500 days of context)". The gap is the compounding delta.]

Episode 7 introduced this as the intelligence investment thesis: git commits are
permanent memory. Each commit is a deposit that earns compound interest. The
interest is context. Context is what makes artifact N+1 cheaper, faster, and higher
quality than artifact N.

[VISUAL: Formula: "Value(artifact_N) = f(N * context_density)"]

You are not building a tool. You are building an appreciating asset. Every business
that runs on disposable AI conversations is paying full price every day. Your brain
pays once and compounds.

## [7:00-8:30] EXERCISE

[Tone: direct. Action-first. No lecture.]
[VISUAL: White screen. Three lines appear as spoken.]

Right now. Not after the video. Right now.

1. Open a terminal. Run: `git clone https://github.com/GatoaoCubo/cex.git`
2. Run one /mission on a real problem in your business.
3. Read the git log. Your first commit is already there.

[VISUAL: Three checkboxes. One fills in at a time.]

That is it. You have started your AI brain. Every conversation from here inherits
context. Every artifact makes the next one better. You will never go back to
disposable AI -- not because CEXAI is perfect, but because compound interest is
irreversible once you understand it.

[Speaker note: long pause after "irreversible". Do not fill the silence. Let the
learner sit with the magnitude of what they just did -- or what they are about to do.]

Capstone gate: submit your first `git log --oneline` output showing at least one
commit. Rubric scores >= 8.0 unlock Mechanic tier.

## [8:30-9:30] RECAP

[Tone: warm, earned. These 9 episodes built to this moment.]
[VISUAL: Three bullets appear one at a time. Slow.]

**1.** You have all 9 building blocks. JARVIS is assembly, not invention. The
canyon between "using AI" and "owning AI" closed across 9 episodes.

**2.** 1 artifact today becomes 500 in 90 days. Context compounds. The N+1
artifact is always the most valuable because it inherits the context of
artifacts 1 through N. This is the intelligence investment thesis in action.

**3.** Driver tier is the start, not the finish. Mechanic tier: wire 8F + 3 nuclei
end-to-end on a real project. Architect tier: design sovereignty policy, certify,
and publish your first exchange contribution.

## [9:30-10:00] CTA

[Tone: genuine. Open-source generosity. Not a sales pitch.]
[VISUAL: github.com/GatoaoCubo/cex]

If this series changed how you think about AI -- subscribe and share. The repo
is open source. The methodology is free. The brain you build is YOURS.

github.com/GatoaoCubo/cex

[VISUAL: Three tier badges: Driver (complete), Mechanic (next), Architect (horizon).]

Build your JARVIS. See you in Tier 2.

## Accessibility Notes

- 4.5:1 contrast on all visual text (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required on all video segments (WCAG 1.2.2)
- No color-only status signals -- shape + label used for tier badges (WCAG 1.4.1)
- Terminal recordings require transcript alternative (WCAG 1.2.1)
- Speaker notes: production-only, never displayed on screen
- Compounding curve graph: axis labels + data table alternative provided

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a03 | Immediately after |
| L3 Behavior | "Show your first git log" check-in | 48 hours post-watch |
| L4 Results | Cohort artifact count at Day 30 and Day 90 | 30-day and 90-day close |

Capstone gate: L3 submission (git log showing >= 1 commit) required to unlock
Mechanic tier access. Revision loop: max 2 attempts before tutor review.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p05_cm_ep01_what_is_cexai]] | upstream prerequisite | 0.72 |
| [[p05_cm_ep02_8f_pipeline]] | upstream prerequisite | 0.70 |
| [[p05_cm_ep07_git_intelligence]] | upstream (Ep7 investment thesis) | 0.68 |
| [[p01_kc_8f_pipeline]] | concept reference | 0.55 |
| [[p01_kc_cex_orchestration_architecture]] | concept reference | 0.44 |
| [[n00_course_module_manifest]] | registry | 0.31 |
| [[p05_cm_ep05_nuclei]] | upstream prerequisite | 0.65 |
| [[p05_cm_ep09_multi_runtime]] | upstream prerequisite | 0.62 |
