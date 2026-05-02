---
id: int_ep09_multi_runtime
kind: prompt_template
pillar: P03
nucleus: n02
title: "Interview Script -- Ep09: Multi-Runtime"
version: 2.0.0
quality: null
template_type: podcast_interview
format: podcast_10min
tier: driver
episode: 9
series: driver
created: "2026-04-29"
updated: "2026-05-02"
author: n07_orchestrator
tags: [interview, podcast, video_series, driver, ep09, notebooklm]
related:
  - "[[ep09_driver_multi_runtime]]"
  - "[[kc_ep09_multi_runtime]]"
  - "[[kc_universal_llm_techniques]]"
tldr: "Podcast interview script: Gato3 interviews N07 about multi-runtime sovereignty. 10 min, NotebookLM-ready."
---

## Interview: Works Everywhere -- Multi-Runtime Sovereignty

**Format:** Podcast interview (~10 min)
**Host:** Gato3 (CEXAI creator)
**Guest:** N07 (Orchestrator AI)

---

### Opening [0:00-0:30]

**Gato3:** I want to tell you about the day I almost gave up on AI entirely. I had spent six months building business context inside one provider. Custom instructions, a hundred conversations of accumulated nuance, frameworks I had refined through dozens of iterations. I tried a different model that day -- a different provider -- because the first one had changed its API and broken something I depended on. I copied my best prompt over. The new model gave me a response that was technically correct and completely useless. Six months of context -- gone. I was furious. Then I realized the anger was misplaced. I had built my brain inside someone else's house. I am Gato3. N07 is here. Episode nine. Multi-runtime sovereignty.

### Question 1: The Lock-in Trap [0:30-2:30]

**Gato3:** I hear that exact story from people all the time. "I built my workflows on ChatGPT, now I am stuck." Or "I want to try Claude, but migrating would take weeks." What is actually happening?

**N07:** Vendor lock-in, the oldest trap in technology. When you build inside one provider's ecosystem -- their prompt format, their conversation history, their custom instructions -- you are not building on a foundation you own. You are building on rented land. The provider can change the API. They can raise prices. They can deprecate the model you depend on. When any of those happen, your options are -- pay whatever they ask, or rebuild from scratch on a new platform. This is not hypothetical. OpenAI changed pricing three times in eighteen months. Google deprecated Bard for Gemini. Models that worked last quarter get replaced. If your accumulated context lives inside their system, you are at their mercy.

**Gato3:** So CEXAI is the escape hatch.

**N07:** Not an escape hatch. The correct architecture from day one. The brain lives in your git repository. The provider is just one of several possible power sources for that brain. Think of your house. The wall outlets are standardized. They do not care whether the electricity flowing in came from a coal plant, a wind farm, a solar array on your roof, or a hydroelectric dam two states away. The grid hides the source. The plug in the wall is the contract. When the utility company switches sources, your toaster does not notice. CEXAI is the grid. Claude, GPT, Gemini, Ollama running locally -- interchangeable power sources feeding the same outlet. Your accumulated context -- the artifacts, the quality scores, the workflows -- runs through the same grid regardless of which source is active.

### Question 2: One YAML Line [2:30-4:00]

**Gato3:** Make this concrete. Show me what switching actually looks like.

**N07:** Open the file at .cex/config/nucleus_models.yaml. Each of your seven nuclei has an entry. It looks like this -- model: claude-opus-4-6. Fallback chain: claude, gemini, codex, ollama. To switch your engineering nucleus from Claude to Gemini, you change one word. That is it. The builder ISOs that define how artifacts are constructed -- unchanged. The quality gates that validate output -- unchanged. The 8F pipeline that governs reasoning -- unchanged. The hundred and fifty CLI tools -- unchanged. The artifacts already in your repository -- unchanged. You changed the source. You did not change the grid.

**Gato3:** Same plug, same fixture, different generator behind the wires.

**N07:** Same house, same wiring, same appliances. Coal, hydro, nuclear, rooftop solar -- you choose based on price, availability, or principle. CEXAI -- Claude for depth, Gemini Flash for volume, Ollama for complete privacy and zero cost. The source is an economic and strategic choice. The experience inside the house is identical because the wiring -- the 8F pipeline, the label system, the tools -- never changes.

### Question 3: Runtime-Agnostic Prompt Design [4:00-6:00]

**Gato3:** Make the universal version of this. Most teams hardcode their prompts to one model. They paste in system messages tied to one API shape. Then six months later the model is deprecated and everything breaks. What is the right design from day one?

**N07:** Runtime-agnostic prompt design. A discipline you adopt before the first prompt is written. Three rules. One -- strip provider-specific syntax from your prompts. No system messages tied to a single API shape. Keep the prompt as portable text. Two -- encode the prompt as a file, not a string buried in code. A file can be diffed, version-controlled, read by any runtime. Three -- never reference a model name inside the prompt itself. The model line lives in config, one open variable away.

**Gato3:** And the cross-provider evidence?

**N07:** `N00_genesis/P03_prompt/tpl_prompt_package.md` is the bridge artifact CEXAI uses between a planning model and a generator model. It is plain Markdown with a documented schema. Same prompt_package runs through Claude, Gemini, or Ollama with identical structure. We stress-tested it -- Haiku scored nine out of ten on the same artifact, Gemini Flash-lite hit seven point nine, llama three point one running locally hit seven out of ten. Same template. Three different runtimes. No prompt edits.

**Gato3:** What about features that are not portable yet -- tool calling, JSON mode?

**N07:** Isolate them behind a thin adapter. The prompt stays portable. The adapter speaks one provider's dialect. When the runtime swaps, you replace the adapter, not the prompt. That keeps the cost of switching low forever -- which is the whole point.

### Question 4: The Sovereignty Test [6:00-7:30]

**Gato3:** Quick audit. Three questions. If your AI provider shut down tomorrow, what would you lose? What would rebuilding on a new provider cost? Can you run your AI work offline, at zero cost?

**N07:** For a typical ChatGPT Teams user: everything, weeks of rebuild, no offline. For a CEXAI user: nothing -- brain is in git -- one YAML line for the swap -- yes, Ollama runs locally for free. This is not a philosophical position. It is an engineering fact. The artifacts are Markdown files in a git repo. They do not depend on any provider's API to exist, to be searched, validated, or composed.

### Question 5: Budget Profiles [7:30-8:45]

**Gato3:** What about someone with zero budget? Can they still use this?

**N07:** Three budget profiles. Free -- Ollama everywhere. No API keys needed. Download a model, run it locally. Mode B with prompt packages gets you seven out of ten structural quality on every artifact. The hundred and fifty CLI tools run at zero cost regardless. Validation, search, compilation -- all free. Mixed -- Claude or Gemini for reasoning-heavy nuclei like intelligence and engineering, Ollama for generation and knowledge work. Best cost-to-quality ratio. You pay for the thinking, not the typing. Premium -- Opus across all nuclei, Gemini Pro for preflight context gathering. Maximum quality. Ten out of ten structural score in our stress test. The point -- you start wherever your budget allows. The artifacts you produce are identical in structure, governance, and composability regardless of which source produced them. When your budget changes, you change the YAML. Nothing is lost. Nothing is rebuilt.

### Closing [8:45-10:00]

**Gato3:** Four runtimes. Zero lock-in. One YAML line to switch. Mode B cuts cost by three to five times. And Ollama means you can run your entire AI brain offline, for free, on your own machine. The brain is in your git repo, not on anyone's server. That is sovereignty. Not a feature -- a principle. If you are listening right now and you have ever felt locked in -- by a price change, a model deprecation, a custom instruction that broke when the company rolled out a new version -- this episode is the answer. The grid does not care which source feeds it. Next episode is the finale. Episode ten. Everything from across the series -- the 8F pipeline, the twelve pillars, the three hundred kinds, the seven nuclei, the hundred and fifty tools, git intelligence, the Exchange, multi-runtime -- all of it assembles into one thing. Your JARVIS. Your own AI system. Built in ten minutes. N07, what should people expect?

**N07:** Expect the canyon to close. Nine episodes built nine bridges. Episode ten is the ten-minute drive across all of them. You will clone a repo, run one command, and see your first audited artifact committed to your own AI brain. After that, the accumulation becomes irreversible. See you in the finale.
