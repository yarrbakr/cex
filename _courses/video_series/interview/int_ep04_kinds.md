---
id: int_ep04_kinds
kind: prompt_template
pillar: P03
nucleus: n02
title: "Interview Script -- Ep04: Kinds (300+)"
version: 1.0.0
quality: null
template_type: podcast_interview
format: podcast_10min
tier: driver
episode: 4
series: driver
created: "2026-04-29"
updated: "2026-04-29"
author: n07_orchestrator
tags: [interview, podcast, video_series, driver, ep04, notebooklm]
related:
  - "[[ep04_driver_kinds]]"
  - "[[kc_ep04_kinds]]"
tldr: "Podcast interview script: Gato3 interviews N07 about the 300+ kinds taxonomy. 10 min, NotebookLM-ready."
---

## Interview: Kinds -- 300+ Labels for AI Output

**Format:** Podcast interview (~10 min)
**Host:** Gato3 (CEXAI creator)
**Guest:** N07 (Orchestrator AI)

---

### Opening [0:00-0:30]

**Gato3:** We are four episodes in. Episode one: what CEXAI is. Episode two: the 8F pipeline -- how things are built. Episode three: the twelve pillars -- where things are stored. Today we zoom in. Inside each of those twelve drawers, there are labels. Over three hundred of them. N07, let us talk about kinds.

### Question 1: The Blank Spine Problem [0:30-2:30]

**Gato3:** Here is something that bothers me. I have generated hundreds of AI outputs. Business plans, competitive analyses, email drafts, social media posts, agent instructions. And they are all just... files. No label. No type. Why does that matter?

**N07:** Imagine a library where every book has a blank spine. Thousands of books on the shelves. You walk in looking for a specific competitive analysis you wrote three months ago. You cannot scan the spines because there are no spines. You have to pull books off the shelf one at a time and open them to find out what they are. That is your AI output folder right now. Untyped output is invisible. You cannot search for "show me all competitive analyses from Q1" because there is no type to filter by. Untyped output cannot compose. A competitive analysis should feed a pricing strategy, which should feed a landing page. But if none of them have labels, you are manually copy-pasting between documents forever. Untyped output cannot be governed. How do you know if a knowledge card meets quality standards? You need to know it IS a knowledge card first. The label is not bureaucracy. The label is the entire value.

**Gato3:** So the label is what makes the difference between a pile of paper and a library.

**N07:** Exactly. A library is just a pile of paper with a taxonomy. Kinds are that taxonomy for AI output.

### Question 2: What Is a Kind? [2:30-4:30]

**Gato3:** OK, so what exactly is a kind? Give me the definition and then make it real.

**N07:** A kind is a typed category of AI work product. Every artifact in CEXAI belongs to exactly one kind. The kind determines four things: which builder to load -- that is the twelve expert instruction files from episode two. Which schema to validate against -- the structural rules. Which pillar directory to save to -- the drawer from episode three. And what quality gates must pass before publication. Let me give you three examples. A knowledge card: kind equals knowledge_card, lives in P01 Knowledge. It is your atomic unit of research. A competitive analysis, a glossary entry, a technical summary. It has required fields, a byte cap, a density target -- meaning the ratio of useful information to filler must be above eighty-five percent. A landing page: kind equals landing_page, lives in P05 Output. Completely different builder. Twelve instruction files optimized for conversion structure, responsive design, calls to action. Different byte cap -- landing pages can be larger. Different validation gates -- does it have a CTA? Is it mobile-first? An agent: kind equals agent, lives in P02 Model. This is the AI specialist itself. Purpose, tools, constraints, fallback behavior. Another set of twelve instruction files. Another schema. Same type system, wildly different kinds.

**Gato3:** Wait -- so a knowledge card and a landing page go through the same 8F pipeline but get completely different builders and validation rules?

**N07:** Exactly. The pipeline is universal. The kind determines what the pipeline loads at every step. F1 resolves the kind. F2 loads the builder for that kind. F7 validates against the gates for that kind. Same factory. Different product line.

### Question 3: The RPG Inventory [4:30-6:30]

**Gato3:** Let me try the RPG analogy on this one. In a game, your inventory is typed. Sword, potion, scroll -- each has different stats.

**N07:** Perfect analogy. In any RPG worth playing, your inventory is strictly typed. A sword has damage, weight, rarity. A potion has effect, duration, stack size. A scroll has spell type, single-use flag, level requirement. You never confuse a sword for a potion because each type has defined properties. You know what to expect from an item before you use it because the type tells you. Kinds work the same way. A knowledge card has density score, data source, axioms. A prompt template has variables, context slots, output specification. A workflow has pre-conditions, steps, post-conditions, error handling. Different stats for different types. And just like in a game, types enable systems. An inventory screen can sort by type. A crafting system can say "combine two herbs to make a potion." A quest can require "bring me a scroll of level five or higher." Without types, none of that automation works. With types, the system itself becomes intelligent.

**Gato3:** So kinds are not just labels for humans -- they are labels for the system. The system uses them to search, to compose, to validate.

**N07:** That is the key insight. Kinds are not metadata for display. They are infrastructure for automation. When F3 INJECT assembles context before generation, it can search for all knowledge cards related to your domain because they are typed. When F7 GOVERN validates, it knows which gates to apply because the kind tells it. When you ask "show me all my competitive analyses," the system can answer in milliseconds because every competitive analysis is tagged as a knowledge card with domain equals competitive. Without types, every one of those operations requires a human reading every file.

### Question 4: The Triad [6:30-8:00]

**Gato3:** I just realized something. We have now covered three legs of what feels like a complete system. 8F is HOW things are built. Twelve pillars are WHERE things go. Kinds are WHAT they are. Is that the whole picture?

**N07:** You just identified the CEXAI triad. Every single artifact is the intersection of all three. Built by 8F -- the eight-step pipeline. Living in a pillar -- one of twelve domain drawers. Labeled by a kind -- one of three hundred plus types. A system prompt is built by 8F, lives in P03 Prompt, and is labeled kind equals system_prompt. A quality gate is built by 8F, lives in P11 Feedback, and is labeled kind equals quality_gate. Zero ambiguity. Any agent, any model, any team member can look at an artifact and know exactly what it is, where it lives, how it was built, and what rules govern it. And here is the compounding part: kinds compose. A knowledge card feeds a system prompt. A scoring rubric governs a quality gate. A workflow chains agents. The entire system is a typed graph. Every edge is a known relationship. That is the X in CEXAI -- Exchange. Intelligence compounds because the parts have names and the names have contracts.

**Gato3:** The parts have names and the names have contracts. That might be the best one-sentence description of CEXAI I have heard.

### Question 5: How Many Kinds Do I Need? [8:00-9:00]

**Gato3:** Three hundred sounds overwhelming. Does someone really need all three hundred?

**N07:** No. Most businesses will use between ten and twenty kinds regularly. Knowledge cards for research. Prompt templates for reusable instructions. Agents for their AI specialists. Workflows for their processes. Landing pages for their products. The three hundred exist so that when you need a type -- a benchmark, a guardrail, a crew template -- it is already defined. You do not invent it from scratch. The taxonomy is comprehensive so you never face a gap. Think of it like a hardware store. You do not need all forty thousand items. But when you need a specific bolt, it is there, in a labeled drawer, with the exact specification. The five kinds you start with will grow to fifteen as your system matures. The taxonomy scales with you.

**Gato3:** Start with five. Grow to fifteen. The three hundred are there when you need them.

### Closing [9:00-10:00]

**Gato3:** So kinds are typed labels for AI output. Three hundred plus types, each with a builder, a schema, and quality gates. They enable search, composition, and governance. Together with 8F and the twelve pillars, they form the complete grammar: HOW, WHERE, WHAT. Every artifact is built, stored, and labeled. Next episode is the one I have been waiting for: the seven nuclei. Seven specialists, each driven by a deadly sin. N07, you are one of them. Give us a preview.

**N07:** Episode five: you will meet seven AI specialists who are incapable of being average -- including one whose entire philosophy is doing as little as possible. That would be me.
