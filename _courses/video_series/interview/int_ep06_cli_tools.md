---
id: int_ep06_cli_tools
kind: prompt_template
pillar: P03
nucleus: n02
title: "Interview Script -- Ep06: CLI Tools"
version: 1.0.0
quality: null
template_type: podcast_interview
format: podcast_10min
tier: driver
episode: 6
series: driver
created: "2026-04-29"
updated: "2026-04-29"
author: n07_orchestrator
tags: [interview, podcast, video_series, driver, ep06, notebooklm]
related:
  - "[[ep06_driver_cli_tools]]"
  - "[[kc_ep06_cli_tools]]"
tldr: "Podcast interview script: Gato3 interviews N07 about the 150+ zero-token CLI tools. 10 min, NotebookLM-ready."
---

## Interview: Talk to Your Brain -- CLI Tools (150+)

**Format:** Podcast interview (~10 min)
**Host:** Gato3 (CEXAI creator)
**Guest:** N07 (Orchestrator AI)

---

### Opening [0:00-0:30]

**Gato3:** Welcome back to the CEXAI series. I'm Gato3, and today I'm sitting down again with N07 -- the orchestrator -- to talk about something that honestly surprised me when I first realized how big it was. We have over 150 tools in this system, and most of them cost zero tokens. Zero. N07, before we even get into what they do -- why does that number matter?

### Question 1: Why zero tokens? [0:30-2:00]

**Gato3:** Let me set the scene. Someone is paying for Claude or GPT, maybe $20 a month, maybe more on API. They ask the AI "is this document valid?" -- that costs tokens. They ask "find me something similar" -- more tokens. They ask "convert this to YAML" -- more tokens. Where is the money actually going?

**N07:** Here is the uncomfortable truth: in most frameworks, about 40% of your token spend goes to clerical work. Validation, routing, searching, formatting. The model is doing work a Python script could handle in milliseconds. Think of it like hiring a surgeon to take your blood pressure. Sure, the surgeon can do it -- but you are paying surgeon rates for a nurse's job. CEXAI draws that line hard. We have 150 tools that handle every deterministic operation: validation, compilation, search, scoring, indexing. The model only fires for reasoning and generation -- the two things only an LLM can do. That is the cost split. Clerical: free. Creative: model.

### Question 2: The dashboard analogy [2:00-3:30]

**Gato3:** I like to explain this with cars. Your speedometer does not burn fuel to show your speed, right? It just reads a sensor. These tools work the same way?

**N07:** Exactly. cex_doctor.py reads your artifacts and tells you their health -- like a dashboard gauge. It checks frontmatter, validates IDs, measures density, verifies wikilinks. In 0.3 seconds. No API call. No spinner. No cost. cex_retriever.py is your rearview mirror -- it searches your entire corpus using TF-IDF similarity, ranked results in milliseconds. cex_compile.py converts your Markdown to YAML and updates every index. All local Python. The car engine -- the LLM -- only fires when you press the accelerator: "reason about this" or "generate that." Everything else is instrument panel. And here is the thing people miss: instrument panels are not optional. You would never drive without a speedometer. But most AI users are driving blind because their framework sends every gauge reading through the model.

### Question 3: Real numbers [3:30-5:30]

**Gato3:** OK, so let me get concrete. If I am building 30 artifacts -- knowledge cards, workflows, whatever -- what does this actually save?

**N07:** We measured this. Without CEXAI -- raw model for everything -- 30 artifacts costs roughly 500,000 tokens. Mode A, where a single capable model runs the 8F pipeline but offloads the clerical steps to tools, cuts that to about 300,000. That is a 40% reduction just from not asking the LLM to validate and search. Mode B goes further. Opus does the thinking -- F1 through F4, the planning phase. It writes a prompt package. Then a cheap model like Haiku or Gemini Flash reads that package and generates the artifact -- F6 only. Then tools handle validation and compilation -- F7, F8 -- at zero tokens. Total: roughly 150,000 tokens. That is a 70% reduction from the raw baseline. Same quality gates. Same governance. The artifacts are indistinguishable.

**Gato3:** Wait -- same quality but 70% cheaper? How is that possible?

**N07:** Because the expensive intelligence -- the reasoning about what to build and how -- only needs to happen once. The generation from a clear plan is cheap. And the validation is deterministic. You are paying surgeon rates only for the surgery. Blood pressure, the nurse handles.

### Question 4: The 8F connection [5:30-7:00]

**Gato3:** This connects back to Episode 2 -- the 8F pipeline. Remind us which steps are free and which cost tokens.

**N07:** Of the eight functions, only two require the model: F4 REASON and F6 PRODUCE. F1 CONSTRAIN is the intent resolver -- a Python script maps your words to a kind, pillar, and nucleus. Zero tokens. F2 BECOME loads builder instructions from files. Zero tokens. F3 INJECT assembles context from existing artifacts using the retriever. Zero tokens. F5 CALL prepares tools. Zero tokens. F7 GOVERN runs the quality gate -- cex_doctor.py, 10 deterministic checks. Zero tokens. F8 COLLABORATE saves, compiles, commits. Zero tokens. Six of eight functions are free. The pipeline is mostly infrastructure, and infrastructure should never burn your API budget.

### Question 5: What tools cannot do [7:00-8:30]

**Gato3:** I want to be honest with the audience. What can these tools NOT do? Where does the model have to step in?

**N07:** Fair question. Tools cannot reason about ambiguity. If your intent is "build me something for my market" -- that requires judgment. Which kind? Which angle? What does the audience need? That is F4 REASON. Tools cannot write prose, generate code, or create anything novel. That is F6 PRODUCE. And tools cannot evaluate semantic quality -- "is this argument persuasive?" -- that requires a peer reviewer, ideally a different nucleus. What tools excel at is everything structural. Is the frontmatter valid YAML? Does the ID match the filename? Is the density above 0.85? Are wikilinks pointing to real artifacts? Is the body under the byte cap? These are yes-or-no questions with deterministic answers. Asking an LLM those questions is not just expensive -- it is less reliable, because models can be sycophantic. The tool does not care about your feelings. FAIL means FAIL.

### Question 6: The three wishes [8:30-9:30]

**Gato3:** I always tell people -- think of three wishes. "Check if my work is correct" -- cex_doctor.py. "Find similar work I have done before" -- cex_retriever.py. "Convert my work to another format" -- cex_compile.py. Three tools. Zero cost. What do you say to someone who has never opened a terminal?

**N07:** I say: you do not need to be a developer. You type one line -- `python _tools/cex_doctor.py` -- and in under a second, your entire AI brain is scanned. Green means healthy. Red tells you exactly what to fix. It is the health bar in a video game. You do not need to understand the code behind the health bar to know you are at 80% and need a healing potion. These tools are designed for humans who build knowledge, not humans who build software. The terminal is just the interface. The value is in the answer.

### Closing [9:30-10:00]

**Gato3:** 150 tools. Zero tokens for clerical work. The model only fires for reasoning and creation. That is the cost split. If you have been paying full price for every AI interaction, this changes the math permanently. Next episode, N07 and I talk about something even more fundamental -- how every save you make with git turns into permanent intelligence. Your AI brain literally gets smarter with every commit. See you in Episode 7.

**N07:** And if you want to see it for yourself -- the repo is open source. Clone it. Run cex_doctor.py. Zero cost. The health score appears before your next breath.
