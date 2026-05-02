# How CEXAI Compares

> Honest, side-by-side. CEXAI is one option in a thriving OSS agent ecosystem. This page helps you decide when CEXAI fits and when a different framework fits better.

CEXAI is a typed knowledge system for LLM agents. It is opinionated: 300+ artifact kinds, 12 pillars, 7 nuclei, 8-function pipeline, multi-runtime by construction. Other frameworks are more flexible primitives; some are more focused tools. This page maps the landscape.

---

## Quick decision matrix

| If you want... | Best fit | Why |
|---|---|---|
| Maximum flexibility, primitives to assemble | LangChain / LangGraph | Lowest-level building blocks, largest ecosystem |
| Multi-agent collaboration patterns out of the box | CrewAI | Crews + Flows model is purpose-built for this |
| RAG over your data with minimal code | LlamaIndex | "5 lines of code" claim is real for the basics |
| Programs > prompts (compile prompts, optimize them) | DSPy | Modules-as-code paradigm; optimizer-first |
| Build agents on top of Claude with built-in tools | Claude Agent SDK | Tightest integration with Anthropic stack |
| Microsoft / .NET-first multi-agent | AutoGen / Microsoft Agent Framework | First-class .NET support, MS ecosystem fit |
| **Typed, governed, exchangeable knowledge that compounds** | **CEXAI** | **300 typed kinds + 12-pillar fractal + sovereignty across 4 runtimes** |
| **Run the same artifacts on Claude, GPT, Gemini, AND Ollama** | **CEXAI** | **Provider-agnostic by construction; one YAML edit swaps providers per nucleus** |
| **Typed quality gates on every artifact** | **CEXAI** | **F7 GOVERN runs on every build; H01-H07 hard gates + 5D scoring + cross-provider council** |

---

## Side-by-side comparison

| Dimension | LangChain | LangGraph | CrewAI | AutoGen | LlamaIndex | DSPy | Claude Agent SDK | **CEXAI** |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Approach** | Primitives | Graph orchestration | Agent crews | Multi-agent chat | Data framework | Modules + optimizers | Tool-using agent loop | Typed knowledge system |
| **Typed artifacts (frontmatter + schema + quality score)** | - | - | - | - | - | - | - | + |
| **Multi-runtime out of box (Claude / GPT / Gemini / Ollama)** | + | + | + | + | + | + | - (Claude only) | + |
| **One-YAML provider swap per agent** | ~ | ~ | ~ | ~ | ~ | ~ | - | + |
| **Quality gates baked into the pipeline** | - | ~ | - | - | - | + (eval) | - | + |
| **Cross-provider council scoring (anti-sycophancy)** | - | - | - | - | - | - | - | + |
| **Fine-tuned local secretariat (intent + ranking, free)** | - | - | - | - | - | - | - | + |
| **Reverse compiler (artifacts -> CLAUDE.md / .cursorrules / CustomGPT)** | - | - | - | - | - | - | - | + |
| **300+ typed artifact kinds** | - | - | - | - | - | - | - | + |
| **12-pillar fractal (every nucleus mirrors the same structure)** | - | - | - | - | - | - | - | + |
| **Built-in agent crews + handoffs** | + (LangGraph) | + | + | + | + | ~ | + (subagents) | + |
| **MCP protocol support** | + | + | ~ | + | ~ | ~ | + | + |
| **Ecosystem / 3rd-party integrations directory** | + (largest) | + | ~ | ~ | + (LlamaHub) | ~ | + | ~ |
| **Production maturity (years, scale)** | 4+ years, massive | 2+ years, large | 2+ years, growing | 3+ years, MS-backed | 4+ years, large | 2+ years, research | 1 year, Anthropic | 1 year, solo-built |
| **Knowledge stays in your git repo (sovereignty)** | ~ | ~ | ~ | ~ | ~ | ~ | ~ | + |
| **Same SDK + CLI (no vendor lock-in)** | + | + | + | + | + | + | - (Anthropic) | + |
| **Opinionated workflow (less assembly required)** | - | ~ | + | ~ | + | ~ | ~ | + |
| **Slash commands / skills as first-class** | - | - | - | - | - | - | + | + |
| **Multi-language SDK (Python + TS / .NET)** | + (Py) | + (Py) | + (Py) | + (Py + .NET) | + (Py + TS) | + (Py) | + (Py + TS) | - (Py only) |
| **Mature optimizer / prompt compilation** | - | - | - | - | - | + | - | ~ (prompt_compiler kind) |

Legend: + has it, ~ partial, - missing.

---

## Per-competitor: when to choose them, when to choose CEXAI

### LangChain
**Choose LangChain when:** you want the largest ecosystem, the most third-party integrations, and the freedom to assemble your own architecture from primitives.

**Choose CEXAI when:** you want the assembly already done in a typed, governed, exchangeable form. CEXAI runs *on top* of multiple LLM SDKs (including LangChain-compatible providers); they are not mutually exclusive at the tool level.

### LangGraph
**Choose LangGraph when:** you need stateful, durable, low-level graph orchestration with explicit nodes/edges and full control over the agent loop.

**Choose CEXAI when:** you want a higher-level system that includes the orchestration *and* the typed artifacts, quality gates, and multi-runtime routing. CEXAI's `workflow` and `crew_template` kinds give you orchestration without writing the graph manually.

### CrewAI
**Choose CrewAI when:** you want polished agent-crew abstractions (Crews + Flows), strong community education resources, and a focused multi-agent collaboration model.

**Choose CEXAI when:** you want crews *plus* the surrounding governance (typed artifacts, quality gates, sin-lens behavioral biases, knowledge-as-asset persistence). CEXAI ships a `crew_template` kind and a working 4-role example (`product_launch`); it is one capability inside a larger system.

### AutoGen / Microsoft Agent Framework
**Choose AutoGen / MAF when:** you are in the Microsoft / .NET ecosystem, want first-class enterprise support, and need AutoGen Studio's no-code GUI.

**Choose CEXAI when:** you want sovereignty over runtime (no Microsoft lock-in), Python-first DX, and explicit multi-provider fallback chains in YAML. CEXAI runs on your infrastructure regardless of cloud.

### LlamaIndex
**Choose LlamaIndex when:** RAG over your documents is the primary use case, and you want the deepest data-framework specialization (loaders, indexes, query engines, observability).

**Choose CEXAI when:** RAG is one of N use cases. CEXAI's P01 Knowledge + P10 Memory pillars cover RAG (`knowledge_card`, `rag_source`, `chunk_strategy`, `entity_memory`, `knowledge_index`) but extend to 11 other domains (Prompt, Tools, Output, Schema, Evals, Architecture, Config, Feedback, Orchestration).

### DSPy
**Choose DSPy when:** you want to compile and optimize prompts as code, run automated optimizer loops, and treat AI behavior as algorithms over signatures.

**Choose CEXAI when:** you want typed prompts (`prompt_template`, `system_prompt`, `chain` kinds) plus everything else (research, copy, code, deploy, monetize) in one system. CEXAI's `prompt_compiler` kind shares DSPy's compilation philosophy at a coarser level.

### Claude Agent SDK
**Choose Claude Agent SDK when:** you are committed to Anthropic, want the same tools and agent loop that powers Claude Code, and need TypeScript / Python parity with Anthropic-managed infrastructure options.

**Choose CEXAI when:** you want runtime sovereignty (Claude / GPT / Gemini / Ollama), typed artifacts with governance, and a system that survives any single provider going away. CEXAI runs natively on Claude (and uses the Claude Agent SDK patterns where applicable) but is not bound to it.

---

## What CEXAI uniquely offers

These are the dimensions where CEXAI is the only "+" in the matrix above:

1. **Typed artifacts with frontmatter, schema, and quality score** -- every `.md` file CEXAI produces carries `id`, `kind`, `pillar`, `quality`, `tags`. It validates with `cex_doctor.py`. Other frameworks produce free-form text.
2. **Cross-provider council scoring** -- F7c sub-step runs the same scoring rubric against Claude + Gemini + Ollama and surfaces consensus + dissent. Anti-sycophancy by construction.
3. **Fine-tuned local secretariat** (cex-student, QLoRA gemma2:9b) -- knows all 300+ kinds, runs on any 12GB+ GPU, free intent resolution + ISO ranking.
4. **Reverse compiler** -- one source-of-truth artifact set compiles down to CLAUDE.md, `.cursorrules`, CustomGPT instructions, etc. Edit once, deploy everywhere.
5. **300+ typed artifact kinds organized in a 12-pillar fractal** -- the entire taxonomy is the product. Other frameworks let you build agents; CEXAI gives you a vocabulary for *every* AI work product.
6. **Knowledge as a portable, exchangeable asset** -- export a knowledge card, a builder, or an entire vertical nucleus from one CEXAI instance and import it into another. Intelligence compounds when shared (the X in CEXAI).

---

## What CEXAI does not (yet) offer

Honesty before envy:

- **No TypeScript SDK.** Python-first. The Claude Agent SDK and LlamaIndex have TypeScript; CEXAI does not.
- **Smaller production footprint.** LangChain has years of production deployments at scale. CEXAI is < 1 year old and solo-built.
- **No managed hosting.** LangChain has LangSmith, Anthropic has Managed Agents, AutoGen has Microsoft cloud. CEXAI runs on your infra; that is by design but it means you operate it yourself.
- **No no-code GUI.** AutoGen Studio + LangSmith UI > CEXAI's CLI-only surface for non-developers.
- **Smaller integration directory.** LangChain and LlamaHub have hundreds of pre-built connectors. CEXAI has the kinds + builders to *generate* connectors, but the curated catalog is shallower.

---

## Are these mutually exclusive?

No. CEXAI is a system *on top of* LLM providers, not a replacement for the providers' SDKs. Many real deployments mix:

- **CEXAI + Anthropic Client SDK** -- use CEXAI for the typed pipeline, drop down to the raw SDK for streaming or fine-grained control.
- **CEXAI + LangChain integrations** -- use a LangChain integration as an MCP server inside a CEXAI nucleus.
- **CEXAI + DSPy** -- use DSPy to optimize a `prompt_template` artifact, then let CEXAI govern its lifecycle.

The ecosystem is additive when you use each tool for what it does best.

---

## See also

- [Quickstart](quickstart.md) -- build your first artifact in 5 minutes
- [Concepts](concepts.md) -- 8F, pillars, nuclei, kinds, builders
- [FAQ](faq.md) -- "How is CEXAI different from CrewAI / LangChain / AutoGen?"
- [Use cases](use-cases.md) -- what people actually build with CEXAI
- Audit that produced this doc: `_docs/audits/competitive_docs_audit_2026_05_02.md`
