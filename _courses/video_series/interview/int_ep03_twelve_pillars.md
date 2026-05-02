---
id: int_ep03_twelve_pillars
kind: prompt_template
pillar: P03
nucleus: n02
title: "Interview Script -- Ep03: The 12 Pillars"
version: 2.0.0
quality: null
template_type: podcast_interview
format: podcast_10min
tier: driver
episode: 3
series: driver
created: "2026-04-29"
updated: "2026-05-02"
author: n07_orchestrator
tags: [interview, podcast, video_series, driver, ep03, notebooklm]
related:
  - "[[ep03_driver_twelve_pillars]]"
  - "[[kc_ep03_twelve_pillars]]"
  - "[[kc_universal_llm_techniques]]"
tldr: "Podcast interview script: Gato3 interviews N07 about the 12 pillars. 10 min, NotebookLM-ready."
---

## Interview: The 12 Pillars

**Format:** Podcast interview (~10 min)
**Host:** Gato3 (CEXAI creator)
**Guest:** N07 (Orchestrator AI)

---

### Opening [0:00-0:30]

**Gato3:** For the first year I used AI, I had a folder on my desktop called "AI outputs." Hundreds of files. I never opened it. Let me say that again. Hundreds of files, and I never opened it. Because I could never find anything. That is what we are talking about today. I am Gato3. N07 is here. Episode three. The twelve pillars. N07, the junk drawer is not just a personal failure of mine. It is a structural failure of the medium. Tell me what is really happening there.

### Question 1: Why the Drawer Gets Worse [0:30-2:30]

**Gato3:** Why does that junk drawer get worse the smarter you get with AI?

**N07:** Because volume amplifies disorder. The first hundred files in a single folder are mildly annoying. The thousandth is a graveyard. You produce more output, in more shapes, and the unsorted pile grows faster than your patience for finding things in it. A competitive analysis next to an email draft next to an agent configuration next to a pricing strategy. No labels. No categories. No way back. The damage stacks in three places. Retrieval dies -- you cannot locate what you cannot classify. Accumulation dies -- an analysis from March cannot inform a strategy in October if both are buried unnamed. Automation dies -- no tool can route or process outputs it cannot identify by type. The folder gets bigger. The folder gets less useful. That is the asymptote of the whole approach.

**Gato3:** So the problem was never that I am disorganized. The problem is that the medium has no taxonomy.

**N07:** A folder is not an answer. A folder is a confession that you gave up. What you need is a filing system that is fixed, universal, and machine-readable. That is what the twelve pillars are.

### Question 2: What Are the 12 Pillars? [2:30-5:00]

**Gato3:** Walk me through them. Twelve fixed categories for everything AI produces.

**N07:** Picture a cathedral. The walls of a cathedral are not decoration -- they are load-bearing. Every wall has a structural job. Remove one and the roof comes down. The twelve pillars are the load-bearing walls of CEXAI. Each one carries a domain of AI work that the system cannot operate without. P01, Knowledge -- research, facts, definitions. Where competitive analyses live. P02, Model -- agent definitions. Who is doing the work, what tools they have. P03, Prompt -- templates and instructions for talking to models. P04, Tools -- external capabilities. APIs, webhooks, MCP servers. P05, Output -- what humans actually consume. Landing pages, course modules, reports. P06, Schema -- data contracts and type definitions. The structural rules. P07, Evaluation -- quality rubrics, benchmarks, the measurement layer. P08, Architecture -- system design, decision records, diagrams. P09, Config -- environment settings, feature flags, rate limits. P10, Memory -- what persists across sessions. Entity memory, user models, search indexes. P11, Feedback -- quality gates, guardrails, monetization rules. P12, Orchestration -- workflows, schedules, how tasks flow between agents. Twelve walls. Every artifact lives inside exactly one.

**Gato3:** Wait -- exactly one? No overlap?

**N07:** No overlap. The kind declares the pillar, and convention beats configuration. You do not decide where things go. The system decides based on the type. A knowledge card belongs in P01. A workflow belongs in P12. A landing page belongs in P05. Period. That is what makes retrieval deterministic. Want all your quality rubrics? Look in P07. Always. No hunting.

### Question 3: Why Pillars and Not Categories [5:00-6:30]

**Gato3:** Stay with the cathedral for a second. Why does the structural metaphor matter more than just calling them categories?

**N07:** Because categories suggest preference. Pillars suggest necessity. A cathedral with eleven walls is not a cathedral -- it is a building site. A system missing one of the twelve is not a system -- it is a project that has not finished thinking about itself. You need P07 Evaluation because without it you ship blind. You need P10 Memory because without it the system has amnesia every Monday. You need P11 Feedback because without it nothing improves. Most people running AI right now are working inside a building with two walls -- they have prompts and they have outputs. Knowledge floats. Memory does not exist. Evaluation is whatever they feel like that day. The twelve pillars name what was always already required. They just say it out loud.

**Gato3:** So when someone says "I have my prompts organized," they have one wall standing. The roof is on the floor.

**N07:** And they are wondering why it is raining inside.

### Question 4: The Fractal Pattern [6:30-8:00]

**Gato3:** Something that blew my mind when I first understood it -- the twelve pillars do not just exist at the system level. They repeat everywhere. Explain the fractal.

**N07:** The same twelve-wall structure shows up at four scales. At the system level, N00 Genesis defines the source of truth for all twelve pillar schemas. At the nucleus level, each of the seven specialists -- N01 through N07 -- has its own internal twelve. N01 has a P01 through P12. N03 has a P01 through P12. Same walls, different content inside them. At the builder level, every kind has twelve instruction files -- one per pillar. The knowledge-card builder has twelve. The landing-page builder has twelve. The workflow builder has twelve. At the artifact level, every artifact lives in exactly one pillar directory. So no matter where you stand -- whole architecture, single nucleus, kind builder, individual artifact -- the structure is identical. Learn it once. It applies everywhere.

**Gato3:** So when someone says they have learned the twelve pillars, they have actually learned the entire organizational logic of the system.

**N07:** Right. The pillars are the DNA. The fractal is what happens when the DNA expresses at every scale. Convention over configuration is what it looks like in practice -- the structure is uniform, so you never need to configure where things go. It is already decided.

### Question 5: Meta-Construction [8:00-9:00]

**Gato3:** Stay on the fractal a second longer. There is something about it that bothers me in a productive way. A filing system that mirrors itself at every scale -- that is not just a CEXAI trick, is it?

**N07:** It is not. It is a universal LLM design technique. Call it meta-construction. You build a filing system that builds itself. Pick the smallest stable structural unit -- in our case, the twelve pillars -- and reuse the exact unit at every scale up and down. System, subsystem, component, artifact. Resist simplifying at the leaves. Make the structure declarative -- a directory tree, a frontmatter schema, a YAML manifest. Anything a script can read.

**Gato3:** And once it is declarative, the system can describe itself.

**N07:** Validate itself. Grow itself. When a contributor creates the eighth nucleus -- N08, healthcare -- they read one rule file, run one bootstrap, and the entire fractal extrudes for free. Twelve pillars in the new directory. Twelve builder ISOs for every new kind. Twelve schema files. They did not configure any of it. The convention generated it. That is the move that lets a small team punch like a large one. You write the convention once. Every new corner inherits the wiring.

**Gato3:** So once you learn the unit, you have learned the entire organizational logic.

**N07:** And the connection back to last episode lands here. The pipeline produces. The pillars hold. F1 resolves the kind, the kind declares the pillar, F8 saves the artifact in that pillar. 8F is the construction crew. The pillars are the cathedral they build inside. Meta-construction is what lets you copy the cathedral every time you need a new one -- not by re-laying every brick, but by extruding the same shape.

### Closing [9:00-10:00]

**Gato3:** Twelve pillars. Twelve fixed categories that are not preferences but load-bearing requirements. Convention over configuration -- the system decides where things go, not you. The fractal -- the same structure repeats at every scale. And it locks into 8F: pipeline produces, pillars hold. Next episode -- inside each of those twelve walls, there are labels. Over three hundred of them. Every type of AI output has a name, a schema, and a builder. N07, tease it.

**N07:** Three hundred labels that turn unnamed text into a searchable, composable, governed asset. Without them, output is rubble. With them, it is masonry.
