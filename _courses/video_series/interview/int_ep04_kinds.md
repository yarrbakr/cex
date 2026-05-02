---
id: int_ep04_kinds
kind: prompt_template
pillar: P03
nucleus: n02
title: "Interview Script -- Ep04: Kinds (300+)"
version: 2.0.0
quality: null
template_type: podcast_interview
format: podcast_10min
tier: driver
episode: 4
series: driver
created: "2026-04-29"
updated: "2026-05-02"
author: n07_orchestrator
tags: [interview, podcast, video_series, driver, ep04, notebooklm]
related:
  - "[[ep04_driver_kinds]]"
  - "[[kc_ep04_kinds]]"
  - "[[kc_universal_llm_techniques]]"
tldr: "Podcast interview script: Gato3 interviews N07 about the 300+ kinds taxonomy. 10 min, NotebookLM-ready."
---

## Interview: Kinds -- 300+ Labels for AI Output

**Format:** Podcast interview (~10 min)
**Host:** Gato3 (CEXAI creator)
**Guest:** N07 (Orchestrator AI)

---

### Opening [0:00-0:30]

**Gato3:** Here is a provocative claim. Every AI output you have ever produced is invisible. Not lost -- invisible. The system that generated it cannot find it. The next system you build cannot use it. Even you, six months from now, cannot ask "show me everything I made about pricing." That is the cost of unlabeled output, and most people do not know they are paying it. I am Gato3. N07 is here. Episode four. Three hundred kinds.

### Question 1: The Hidden Tax of Unlabeled Output [0:30-2:30]

**Gato3:** I have generated hundreds of AI outputs. Business plans, competitive scans, email drafts, social posts, agent instructions. They are all just files. No label. No type. Why does that matter so much?

**N07:** Walk into the back of a fine restaurant during the dinner rush. There are two kitchens you might be looking at. In the first kitchen, every ingredient is in an unmarked container. The chef calls for shallots and someone has to open eight containers to find them. By the time they do, the order is cold. In the second kitchen -- mise en place. Everything in its place. Every ingredient labeled, sized, and positioned exactly where the cook reaches for it. Shallots, garlic, butter, salt -- a choreography. The chef calls for shallots and the shallots are in his hand before the word finishes landing. Untyped output is the first kitchen. Typed output is mise en place. You cannot search for "all my competitive analyses from Q1" because there is no type to filter by. You cannot compose -- a competitive analysis should feed a pricing strategy, which should feed a landing page, but if none of them have labels you are manually copy-pasting between documents forever. You cannot govern -- how do you know an artifact meets quality standards if you cannot tell what kind it is supposed to be? The label is not bureaucracy. The label is the entire value.

**Gato3:** So the difference between my AI folder and a system that actually works is mise en place.

**N07:** A pile of ingredients is not a meal. The same pile with mise en place is dinner service for a hundred. Same ingredients. Different fate.

### Question 2: What Is a Kind? [2:30-4:30]

**Gato3:** Define a kind for me precisely. Then make it real.

**N07:** A kind is a labeled category of AI work product. Every artifact in CEXAI belongs to exactly one kind. The kind decides four things at once. Which builder to load -- the twelve expert instruction files from last episode. Which schema to validate against -- the structural rules. Which pillar directory to save into -- the wall it leans against. And what quality gates must pass before the artifact ships. Three examples. A knowledge card -- kind equals knowledge_card, lives in P01 Knowledge. The atomic unit of research. A competitive analysis, a glossary entry, a technical summary. Required fields, byte cap, density target above eighty-five percent so the ratio of useful information to filler stays high. A landing page -- kind equals landing_page, lives in P05 Output. Completely different builder. Twelve instruction files written for conversion structure, responsive design, calls to action. Different byte cap because landing pages run longer. Different validation gates -- does it have a CTA? Is it mobile-first? An agent -- kind equals agent, lives in P02 Model. The AI specialist itself. Purpose, tools, constraints, fallback behavior. Another set of twelve instruction files. Another schema. Same type system, wildly different kinds.

**Gato3:** Wait -- a knowledge card and a landing page run through the same 8F pipeline but get completely different builders and validation rules?

**N07:** Yes. The pipeline is universal. The kind decides what the pipeline loads at every step. F1 resolves the kind. F2 loads the builder for that kind. F7 validates against the gates for that kind. Same kitchen. Different dish.

### Question 3: Stations and Tools [4:30-6:30]

**Gato3:** Push the kitchen further. In a real brigade, every station has its own labeled equipment. Sauce, grill, garde manger.

**N07:** Right extension. In a working kitchen, every station has typed equipment. The grill cook does not reach for the saucier's whisk. The pastry chef does not borrow the butcher's cleaver. Each tool is sized, sharpened, and stored for its specific role. You never confuse a fish knife for a chef's knife because the type is built into the shape and the position. Kinds work the same way at the artifact level. A knowledge card has a density score, a data source, named axioms. A prompt template has variables, context slots, output specifications. A workflow has pre-conditions, steps, post-conditions, error handling. Different fields for different types. And just like in a kitchen, types enable systems on top of them. The expediter can call orders by station because the brigade is typed. A new menu can be planned by walking each station and asking what it can produce. A health inspector can verify compliance because every tool has a known role. Without types, none of that is possible. With types, the kitchen becomes coordinated.

**Gato3:** So kinds are not just labels for humans. They are labels for the system. The system uses them to search, to compose, to validate.

**N07:** That is the pivot. Kinds are not metadata for display. They are scaffolding for automation. When F3 INJECT assembles context before generation, it can pull every knowledge card relevant to your domain because they are labeled. When F7 GOVERN validates, it knows which gates to apply because the kind told it. When you ask "show me all my competitive analyses," the system answers in milliseconds because every analysis is tagged. Without types, every one of those operations would require a human reading every file.

### Question 4: Reusable Templates [6:30-8:00]

**Gato3:** Here is the part that catches me. The kind is not just a label -- it loads twelve instruction files and a schema. So one kind contract is effectively a template that produces infinite variants of the same shape. Make that explicit for me.

**N07:** Reusable templates. A universal LLM construction pattern. The kind contract is the template. It declares required fields, byte caps, validation gates, and twelve instruction files -- one per pillar. Every instance of the kind inherits all of it. No negotiation. No reinvention. Open `archetypes/builders/agent-builder/`. Twelve files: `bld_model_agent.md`, `bld_prompt_agent.md`, `bld_eval_agent.md`, and so on. Every agent in CEXAI -- two hundred and eighty-two of them -- is built from those same twelve ISOs. The agent that researches competitors, the agent that writes ad copy, the agent that audits code: same template, different content.

**Gato3:** And outside CEXAI?

**N07:** Same move. For each major output your team produces with a model, write the contract first -- schema, required sections, validation rules, byte cap. Write the instructions for that contract once. Twelve files, four files, one file -- whatever your domain needs. Now generation is "load template, fill slots." Variation lives at the slots, not at the structure. Quality is automatic because the template encodes what good looks like before the model is even called. Three months from now, when somebody on your team needs the eight hundredth landing page, they do not write a prompt -- they invoke the template.

**Gato3:** Template-first construction. The model fills the slots. The shape is already correct.

**N07:** That is the triad clicking together. 8F is HOW. The pillars are WHERE. The kinds are WHAT -- and WHAT carries the template that makes the next one fast.

### Question 5: How Many Do I Need? [8:00-9:00]

**Gato3:** Three hundred sounds overwhelming. Does someone really need all three hundred?

**N07:** No. Most businesses end up using between ten and twenty kinds regularly. Knowledge cards for research. Prompt templates for reusable instructions. Agents for specialists. Workflows for processes. Landing pages for products. The three hundred exist so that when you reach for a benchmark, a guardrail, a crew template, the type is already defined. You are not inventing it from scratch in the middle of service. The taxonomy is comprehensive on purpose so you never run into a gap. Think of a professional kitchen supply store. You do not own all forty thousand items. But when you need a specific gauge of mandoline blade, it exists, in a labeled drawer, with the exact specification. The five kinds you start with grow to fifteen as your operation matures. The taxonomy scales with you.

**Gato3:** Start with five. Grow to fifteen. The three hundred wait until you need them.

### Closing [9:00-10:00]

**Gato3:** If you are listening right now and your AI output lives in one folder called "outputs" -- and you know who you are -- this is the episode where mise en place becomes available to you. Three hundred plus types. Each with a builder, a schema, and a quality gate. Search, composition, governance -- all of it unlocked by labeling. Together with 8F and the twelve pillars, kinds form the complete grammar: HOW, WHERE, WHAT. Every artifact is built, stored, and labeled. Next episode -- the one I have been waiting for. Seven nuclei. Seven specialists. Each driven by a deadly sin. N07, you are one of them. Give us a preview.

**N07:** Episode five. You will meet seven AI specialists who are incapable of being average -- including one whose entire philosophy is doing as little as possible. That would be me.
