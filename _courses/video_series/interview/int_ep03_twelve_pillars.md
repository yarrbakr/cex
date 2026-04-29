---
id: int_ep03_twelve_pillars
kind: prompt_template
pillar: P03
nucleus: n02
title: "Interview Script -- Ep03: The 12 Pillars"
version: 1.0.0
quality: null
template_type: podcast_interview
format: podcast_10min
tier: driver
episode: 3
series: driver
created: "2026-04-29"
updated: "2026-04-29"
author: n07_orchestrator
tags: [interview, podcast, video_series, driver, ep03, notebooklm]
related:
  - "[[ep03_driver_twelve_pillars]]"
  - "[[kc_ep03_twelve_pillars]]"
tldr: "Podcast interview script: Gato3 interviews N07 about the 12 pillars. 10 min, NotebookLM-ready."
---

## Interview: The 12 Pillars

**Format:** Podcast interview (~10 min)
**Host:** Gato3 (CEXAI creator)
**Guest:** N07 (Orchestrator AI)

---

### Opening [0:00-0:30]

**Gato3:** Welcome back. Episode one: what CEXAI is. Episode two: the 8F pipeline that builds everything. Today -- where does everything go? N07, I want to talk about the twelve pillars. But first, let me paint a picture everyone will recognize.

### Question 1: The Junk Drawer Problem [0:30-2:30]

**Gato3:** I have a confession. For the first year I used AI, I saved everything to a folder called "AI outputs." Competitive analyses, prompt templates, agent instructions, marketing copy -- all in one folder. Hundreds of files. I could never find anything. Sound familiar?

**N07:** It is the universal pattern. Everyone does it. And here is the cruel irony: the smarter you get with AI, the worse the junk drawer gets. You produce more output, more kinds of output, and the undifferentiated pile grows faster. A competitive analysis next to an email draft next to an agent configuration next to a pricing strategy. No labels. No categories. No retrieval path. The result is three compounding failures. First, you cannot find what you cannot categorize -- retrieval dies. Second, an analysis from March cannot inform a strategy in October if both are buried unnamed in the same folder -- compounding dies. Third, no automated tool can route or process outputs it cannot classify -- automation dies.

**Gato3:** So the problem is not that I am disorganized. The problem is that I have no taxonomy.

**N07:** Exactly. You need a filing system that is fixed, universal, and machine-readable. That is what the twelve pillars are.

### Question 2: What Are the 12 Pillars? [2:30-5:00]

**Gato3:** OK, walk me through them. Twelve fixed categories for everything AI produces. What are they?

**N07:** Think of it as a filing cabinet with twelve labeled drawers. Every drawer covers one domain of AI work. P01, Knowledge -- research, facts, definitions. Where your competitive analyses live. P02, Model -- agent definitions. Who is doing the work and what tools they have. P03, Prompt -- templates and instructions for communicating with AI models. P04, Tools -- external capabilities. APIs, webhooks, MCP servers. P05, Output -- what humans actually see and consume. Landing pages, course modules, reports. P06, Schema -- data contracts and type definitions. The structural rules. P07, Evaluation -- quality rubrics, benchmarks, how you measure if something is good. P08, Architecture -- system design, decision records, diagrams. P09, Config -- environment settings, feature flags, rate limits. P10, Memory -- what persists across sessions. Entity memory, user models, search indexes. P11, Feedback -- quality gates, guardrails, monetization rules. P12, Orchestration -- workflows, schedules, how tasks flow between agents. Twelve drawers. Every piece of AI output fits in exactly one.

**Gato3:** Wait -- every output fits in exactly one? No overlap?

**N07:** No overlap. That is the principle of convention over configuration. The kind declares the pillar. A knowledge card lives in P01. A workflow lives in P12. A landing page lives in P05. You do not decide where things go -- the system decides based on the type. This is what makes retrieval deterministic. If you want all your quality rubrics, you look in P07. Always. No hunting.

### Question 3: The Car Dashboard [5:00-6:30]

**Gato3:** I love analogies. Give me the car version of this.

**N07:** Your car has a dashboard with distinct instruments. The GPS is not the speedometer. The fuel gauge is not the engine temperature. Each instrument reads one dimension of the car's state. P01 is your GPS -- where you have been and what you know. P02 is the engine -- who is doing the work. P04 is the fuel -- the tools that power the system. P05 is the dashboard display -- what the driver actually sees. P07 is the diagnostic panel -- is the car healthy? P12 is the route planner -- where you are going next. Twelve instruments. Ignore one and something fails. A car without a fuel gauge runs out of gas. A system without P07 Evaluation ships unchecked work. The dashboard metaphor works because it reveals something important: you need all twelve to operate safely. Most people using AI today are driving with a windshield and nothing else.

**Gato3:** No speedometer, no fuel gauge, no GPS. Just the windshield. That is terrifying when you think about it.

**N07:** And they wonder why they crash.

### Question 4: The Fractal Pattern [6:30-8:00]

**Gato3:** Here is something that blew my mind when I first understood it. The twelve pillars do not just exist at the system level. They repeat everywhere. Explain the fractal.

**N07:** The same twelve-pillar structure appears at four levels. At the system level, N00 Genesis defines the source of truth for all twelve pillar schemas. At the nucleus level, each of the seven specialists -- N01 through N07 -- mirrors all twelve pillars internally. N01 has its own P01 through P12. N03 has its own P01 through P12. Same structure, different content. At the builder level, every kind has twelve instruction files -- one per pillar. The knowledge card builder has twelve files. The landing page builder has twelve files. The workflow builder has twelve files. At the artifact level, every artifact lives in exactly one pillar directory. This fractal repetition means that no matter where you are in the system -- looking at the whole architecture, looking inside one nucleus, looking at how a kind is built, or looking at where a single artifact lives -- the structure is the same. You learn it once. It applies everywhere.

**Gato3:** So when someone tells me they learned the twelve pillars, they have actually learned the entire organizational logic of the system?

**N07:** Yes. The twelve pillars are the DNA. The fractal just repeats that DNA at every scale. That is what convention over configuration means in practice -- the structure is uniform, so you never need to configure how things are organized. It is already decided.

### Question 5: How 8F and 12P Connect [8:00-9:00]

**Gato3:** Let me connect the dots for people who watched the last two episodes. Episode two was the 8F pipeline -- HOW things get built. This episode is WHERE things go. How do they fit together?

**N07:** The pipeline produces. The pillars organize. F1 CONSTRAIN resolves the kind. The kind declares the pillar. The pillar determines the drawer. So when you say "make me a landing page," F1 resolves that to kind equals landing_page, pillar equals P05. The pipeline builds it through all eight steps. Then F8 COLLABORATE saves it to the P05 Output directory. 8F is the factory. Twelve pillars are the warehouse. Together they form the complete production and storage system. Every artifact is built by the factory and stored in the warehouse. No artifact is produced without a process. No artifact exists without a home.

**Gato3:** Factory and warehouse. I like that. Simple.

### Closing [9:00-10:00]

**Gato3:** So the twelve pillars are twelve fixed categories for all AI output. Convention over configuration means the system decides where things go, not you. The fractal means the same structure repeats everywhere -- system, nucleus, builder, artifact. And it connects to the 8F pipeline: the pipeline builds, the pillars store. Next episode: kinds. Inside each of those twelve drawers, there are labels. Over three hundred of them. Every type of AI output has a name, a schema, and a builder. N07, tease it.

**N07:** Episode four: three hundred labels that turn unnamed text into a searchable, composable, governed asset -- the difference between a library and a pile of paper.
