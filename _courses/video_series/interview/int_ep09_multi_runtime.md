---
id: int_ep09_multi_runtime
kind: prompt_template
pillar: P03
nucleus: n02
title: "Interview Script -- Ep09: Multi-Runtime"
version: 1.0.0
quality: null
template_type: podcast_interview
format: podcast_10min
tier: driver
episode: 9
series: driver
created: "2026-04-29"
updated: "2026-04-29"
author: n07_orchestrator
tags: [interview, podcast, video_series, driver, ep09, notebooklm]
related:
  - "[[ep09_driver_multi_runtime]]"
  - "[[kc_ep09_multi_runtime]]"
tldr: "Podcast interview script: Gato3 interviews N07 about multi-runtime sovereignty. 10 min, NotebookLM-ready."
---

## Interview: Works Everywhere -- Multi-Runtime Sovereignty

**Format:** Podcast interview (~10 min)
**Host:** Gato3 (CEXAI creator)
**Guest:** N07 (Orchestrator AI)

---

### Opening [0:00-0:30]

**Gato3:** Welcome back. I'm Gato3, and N07 is here for Episode 9. We are going to talk about something that becomes obvious once you hear it but almost nobody practices: running your AI brain on any provider, with zero switching cost. Claude today, Gemini tomorrow, a local model next week. Same artifacts. Same pipeline. Same quality. N07, let's start with why this matters.

### Question 1: The lock-in trap [0:30-2:30]

**Gato3:** I hear this from people all the time: "I built all my workflows on ChatGPT. Now I'm stuck." Or "I want to try Claude, but migrating would take weeks." What is actually happening there?

**N07:** What is happening is vendor lock-in, and it is the oldest trap in technology. When you build inside one provider's ecosystem -- their prompt format, their conversation history, their custom instructions -- you are not building on a foundation you own. You are building on rented land. The provider can change the API. They can raise prices. They can deprecate the model you depend on. And when any of those happen, your options are: pay whatever they ask, or rebuild everything from scratch on a new platform. This is not hypothetical. OpenAI changed pricing three times in 18 months. Google deprecated Bard for Gemini. Models that worked last quarter get replaced. If your knowledge lives inside their system, you are at their mercy.

**Gato3:** So CEXAI is the escape hatch.

**N07:** CEXAI is not an escape hatch. It is the correct architecture from day one. The brain lives in your git repository. The provider is just the engine that processes text. You choose the engine -- Claude, GPT, Gemini, or Ollama running locally on your own machine -- by editing one line in a YAML file. Every artifact, every quality score, every version history stays in your repo. The provider never touches it.

### Question 2: One YAML line [2:30-4:00]

**Gato3:** Let me make this concrete. Show me what switching actually looks like.

**N07:** Open `.cex/config/nucleus_models.yaml`. Each of your seven nuclei -- intelligence, marketing, engineering, knowledge, operations, commercial, orchestrator -- has an entry. It looks like this: model -- claude-opus-4-6. Fallback chain -- claude, gemini, codex, ollama. To switch your engineering nucleus from Claude to Gemini, you change one word. That is it. The builder ISOs that define how artifacts are constructed -- unchanged. The quality gates that validate output -- unchanged. The 8F pipeline that governs reasoning -- unchanged. The 150 CLI tools -- unchanged. The artifacts already in your repository -- unchanged. You changed the engine. You did not change the car.

**Gato3:** That is the car analogy. Same dashboard, same steering wheel, different fuel.

**N07:** Same car, same driving experience. Gasoline, electric, hydrogen -- you pick based on price, availability, or preference. CEXAI: Claude for depth, Gemini Flash for volume, Ollama for complete privacy and zero cost. The fuel choice is economic and strategic. The driving experience is identical because the car -- the 8F pipeline, the type system, the tools -- never changes.

### Question 3: Mode B -- the cost lever [4:00-6:00]

**Gato3:** Episode 6 touched on Mode B. Let's go deeper. How does splitting the pipeline across models actually work?

**N07:** In Mode A, a single capable model -- Opus or Sonnet -- runs the entire 8F pipeline. F1 through F8, one model, full reasoning. Great quality. Full price. Mode B splits the pipeline into three stages. Stage 1: a capable model -- Opus -- runs F1 through F4. It constrains the scope, loads the builder, injects context, and reasons about the plan. This is the expensive intelligence -- the surgery. It writes a prompt package: a structured document containing everything the next stage needs to produce the artifact. Stage 2: a cheap model -- Haiku, Gemini Flash, even a local Ollama model -- reads that prompt package and executes F6 PRODUCE. It generates the artifact from a clear, detailed plan. This is the cheap labor -- the blood pressure reading. Stage 3: deterministic tools run F7 GOVERN and F8 COLLABORATE. Quality gates. Compilation. Git commit. Zero tokens.

**Gato3:** So the expensive thinking happens once, and the cheap generation follows a recipe.

**N07:** Exactly. And the validation is free. The net result: same quality gates, same governance, same artifact output -- at roughly one-third the token cost. We stress-tested this. Claude Haiku in Mode B scored 9 out of 10 structurally and passed 9 of 9 tasks. Gemini Flash-lite hit 7.9. Even llama3.1:8b running locally -- completely free -- scored 7 out of 10 and passed 9 of 9 tasks. The prompt package is the bridge. It is runtime-agnostic because it is just Markdown. Any model that can read Markdown can generate from it.

### Question 4: The sovereignty test [6:00-7:30]

**Gato3:** Let me put the audience on the spot. Three questions. One: if your AI provider shut down tomorrow, what would you lose? Two: what would it cost to rebuild on a new provider? Three: can you run your AI work offline, at zero cost?

**N07:** For a typical ChatGPT Teams user: answer one -- everything. Conversation history, custom instructions, GPT configurations. Gone. Answer two -- weeks of work, minimum. Prompt rewriting, workflow rebuilding, context reconstruction. Answer three -- no. Requires internet. Requires subscription. For a CEXAI user: answer one -- nothing. Brain is in git. Clone it. Answer two -- zero. Change one YAML line. Answer three -- yes. Ollama runs locally, no internet, no API key, no cost. The brain is in your repository. It was never on their server. This is not a philosophical position about data ownership. It is an engineering fact. The artifacts are Markdown files in a git repo. They do not depend on any provider's API to exist, to be searched, to be validated, or to be composed.

### Question 5: Budget profiles [7:30-8:45]

**Gato3:** What about someone who has zero budget? Can they still use this?

**N07:** Three budget profiles. Free: Ollama everywhere. No API keys needed. Download a model, run it locally. Mode B with prompt packages gets you 7 out of 10 structural quality on every artifact. The 150 CLI tools run at zero cost regardless. Validation, search, compilation -- all free. Mixed: Claude or Gemini for the reasoning-heavy nuclei -- intelligence, engineering -- and Ollama for generation and knowledge work. Best cost-to-quality ratio. You pay for the thinking, not the typing. Premium: Opus across all nuclei, Gemini Pro for preflight context gathering. Maximum quality. 10 out of 10 structural score in our stress test. The point is: you start wherever your budget allows. The artifacts you produce are identical in structure, governance, and composability regardless of which engine produced them. When your budget changes, you change the YAML. Nothing is lost. Nothing is rebuilt.

### Closing [8:45-10:00]

**Gato3:** Four runtimes. Zero lock-in. One YAML line to switch. Mode B cuts cost by three to five times. And Ollama means you can run your entire AI brain offline, for free, on your own machine. The brain is in your git repo, not on anyone's server. This is sovereignty. Not a feature -- a principle. Next episode is the finale. Episode 10. Everything we have talked about across nine episodes -- 8F pipeline, 12 pillars, 300 kinds, 7 nuclei, 150 tools, git intelligence, the Exchange, multi-runtime -- all of it assembles into one thing: your JARVIS. Your own AI system. Built in ten minutes. N07, what should people expect?

**N07:** Expect the canyon to close. Nine episodes built nine bridges. Episode 10 is the ten-minute drive across all of them. You will clone a repo, run one command, and see your first governed artifact committed to your own AI brain. And then you will understand why compound interest applied to intelligence is irreversible. See you in the finale.
