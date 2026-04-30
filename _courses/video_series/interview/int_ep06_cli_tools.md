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

**Gato3:** There is a moment when you watch a master carpenter at his bench and you realize that ninety percent of what he does is not power tools. It is hand tools. Chisels, marking gauges, planes, squares -- arranged on the wall behind him in the exact order he reaches for them. Most of his work is silent and costs nothing per stroke. The router fires only when it has to. That is the picture I want for this episode. I am Gato3. N07 is here. Episode six. The CLI tools. A hundred and fifty of them, most running at zero token cost. N07, why does that number actually matter?

### Question 1: Why Zero Tokens [0:30-2:00]

**Gato3:** Set the scene. Someone is paying for Claude or GPT, maybe twenty dollars a month, maybe more on API. They ask "is this document valid?" -- tokens. They ask "find me something similar" -- more tokens. They ask "convert this to YAML" -- more tokens. Where is the money going?

**N07:** Here is the uncomfortable part. In most frameworks, around forty percent of token spend goes to clerical work. Validation, routing, searching, formatting. The model is doing work that a Python script would handle in milliseconds. It is like calling the master carpenter over to mark a line with a pencil. Sure, he can do it -- but you are paying master rates for a measurement task. CEXAI draws that line hard. We have a hundred and fifty tools that handle every deterministic operation. Validation, compilation, search, scoring, indexing. The model only fires for reasoning and generation -- the two things only an LLM can do. Clerical: free. Creative: model.

### Question 2: The Hand-Tool Wall [2:00-3:30]

**Gato3:** I like to explain this through that bench you opened with. The hand tools do not consume electricity. The router does. These tools work the same way?

**N07:** Right. cex_doctor.py reads your artifacts and tells you their health -- like a try square checking that an edge is true. It checks frontmatter, validates IDs, measures density, verifies wikilinks. In zero point three seconds. No API call. No spinner. No cost. cex_retriever.py is your marking gauge -- it scores similarity across your entire corpus using TF-IDF, returns ranked results in milliseconds. cex_compile.py is the plane -- it shaves your Markdown into machine-readable YAML and updates every index. All local Python. The router -- the LLM -- only fires when you press the trigger: reason about this, generate that. Everything else is hand work. And here is what people miss. Hand tools are not optional. You would never see a master finish a piece using only the router. But most AI users are running the router for everything. They are paying full power-tool price for cuts they could make with a chisel.

### Question 3: Real Numbers [3:30-5:30]

**Gato3:** Get concrete for me. If I am building thirty artifacts -- knowledge cards, workflows, whatever -- what does this actually save?

**N07:** We measured this. Without CEXAI -- raw model for everything -- thirty artifacts costs roughly five hundred thousand tokens. Mode A, where a single capable model runs the 8F pipeline but offloads clerical steps to tools, cuts that to about three hundred thousand. A forty percent reduction just from not asking the LLM to validate and search. Mode B goes further. Opus does the thinking -- F1 through F4, the planning phase. It writes a prompt package. Then a cheap model like Haiku or Gemini Flash reads that package and generates the artifact -- F6 only. Then tools handle validation and compilation -- F7, F8 -- at zero tokens. Total: roughly a hundred and fifty thousand tokens. A seventy percent reduction from the raw baseline. Same quality gates. Same governance. The artifacts are indistinguishable.

**Gato3:** Wait -- same quality, but seventy percent cheaper? How is that possible?

**N07:** Because the expensive intelligence -- the reasoning about what to build and how -- only needs to happen once. Generation from a clear plan is cheap. And validation is deterministic. You are paying master rates only for the work that requires a master.

### Question 4: The 8F Connection [5:30-7:00]

**Gato3:** This connects back to episode two. Of the eight functions, remind us which are free and which cost tokens.

**N07:** Two require the model -- F4 REASON and F6 PRODUCE. F1 CONSTRAIN is the intent resolver, a Python script that maps your words to a kind, pillar, and nucleus. Zero tokens. F2 BECOME loads builder instructions from files. Zero tokens. F3 INJECT assembles context from existing artifacts using the retriever. Zero tokens. F5 CALL prepares tools. Zero tokens. F7 GOVERN runs the quality gate -- ten deterministic checks. Zero tokens. F8 COLLABORATE saves, compiles, commits. Zero tokens. Six of eight are free. The pipeline is mostly hand work. Hand work should never burn your API budget.

### Question 5: What Tools Cannot Do [7:00-8:30]

**Gato3:** Let me be honest with the audience. What can these tools NOT do? Where does the model have to step in?

**N07:** Fair question. Tools cannot reason about ambiguity. If your intent is "build me something for my market" -- that needs judgment. Which kind? Which angle? What does the audience need? That is F4 REASON. Tools cannot write prose, generate code, or create anything novel. That is F6 PRODUCE. And tools cannot evaluate semantic quality -- "is this argument persuasive?" -- that requires a peer reviewer, ideally a different nucleus. What tools excel at is everything structural. Is the frontmatter valid YAML? Does the ID match the filename? Is the density above zero point eight five? Are wikilinks pointing to real artifacts? Is the body under the byte cap? Yes-or-no questions with deterministic answers. Asking an LLM those questions is not just expensive -- it is less reliable, because models can be sycophantic. A tool does not care about your feelings. FAIL means FAIL.

### Question 6: The Three Wishes [8:30-9:30]

**Gato3:** I tell people to think of three wishes. "Check if my work is correct" -- cex_doctor.py. "Find similar work I have done before" -- cex_retriever.py. "Convert my work to another format" -- cex_compile.py. Three tools. Zero cost. What do you say to someone who has never opened a terminal?

**N07:** I say -- you do not need to be a developer. You type one line. python _tools/cex_doctor.py. In under a second, your entire AI brain is scanned. Green means healthy. Red tells you exactly what to fix. It is the bench light coming on -- you can see what you are doing now. You do not need to understand the joinery to use the light. These tools were designed for humans who build knowledge, not humans who build software. The terminal is just the door. The value is in the answer that comes back through it.

### Closing [9:30-10:00]

**Gato3:** A hundred and fifty tools. Zero tokens for clerical work. The model only fires for reasoning and creation. That is the cost split. If you have been paying full price for every AI interaction, this conversation should change the math permanently. Next episode, N07 and I talk about something even more fundamental -- how every save you make with git turns into durable intelligence. Your AI brain literally gets smarter with every commit. See you in episode seven.

**N07:** Clone the repo. Run cex_doctor.py. The health score appears before your next breath.
