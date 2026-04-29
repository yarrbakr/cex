# CEXAI: A Typed Knowledge System for LLM Agents

### Your AI forgets everything. Ours compounds.

**Engineering Paper v1.0 -- April 2026**

> *Five words in, production artifact out. Every output typed. Every pipeline
> governed. Every conversation compounded. Any runtime.*

---

## Abstract

Large language models are powerful but ungoverned. Their outputs are free
text with no schema, no validation, and no memory. Organizations using LLMs
in production hit the same failures: hallucination, quality drift, prompt
brittleness, knowledge loss between sessions, and vendor lock-in. Existing
frameworks -- LangChain, CrewAI, AutoGen, DSPy -- solve orchestration but
not governance. They route and chain LLM calls; they do not type, validate,
persist, or compound what those calls produce.

CEXAI (Cognitive Exchange AI) is a typed knowledge system that treats every
piece of AI-generated work as a governed, validated, exchangeable artifact.
301 artifact kinds. 302 builders (12 instruction files each). 12 taxonomic
pillars. 7 specialized nuclei. 156 CLI tools that validate, compile, route,
and score at zero token cost. An 8-function reasoning pipeline (8F) that is
mandatory -- not optional middleware -- on every task. Four runtime targets
(Claude, GPT/Codex, Gemini, Ollama) sharing the same artifacts, the same
pipeline, and the same quality gates with zero code changes.

CEXAI does not compete with orchestration frameworks. It governs what they
produce. It sits one layer above any LLM: the typed knowledge layer where
intelligence compounds instead of evaporating. The X in CEXAI is Exchange --
every artifact that enters the system makes every future artifact more
valuable. This paper explains the engineering, invites the community to
contribute, and asks one question: what if every LLM output was typed,
governed, and permanent?

---

## 1. The Problem: Why LLMs Fail in Production

Large language models are extraordinarily capable in isolation. They write
code, analyze data, draft prose, and reason through complex problems. Yet
organizations that deploy LLMs into production workflows hit the same ten
failure modes repeatedly. These are not bugs in specific models -- they are
structural deficiencies in how we use language models as systems.

### 1.1 Hallucination

The industry calls this **confabulation** (OWASP LLM09:2025 "Misinformation").
In practice, it means the model generates plausible text that is factually
wrong. The arxiv survey literature distinguishes two types: *intrinsic*
hallucination, where the output contradicts the source material the model was
given, and *extrinsic* hallucination, where the output contains claims that
cannot be supported by any provided source. Both are dangerous because LLMs
produce confident, fluent text regardless of whether the underlying content is
accurate.

### 1.2 Context Rot

Performance degrades as context grows. Research from retrieval-augmented
generation (RAG) pipelines shows that the 10,000th token in a context window
does not receive the same attention fidelity as the 100th token. Semantic
inference becomes less reliable than lexical matching at scale, and "lost in
the middle" effects cause models to ignore information positioned in the
center of long prompts. In production, this means system prompts that work at
2K tokens silently degrade at 50K.

### 1.3 Amnesia

No memory across sessions. Every conversation starts from zero. The model
that produced a brilliant analysis yesterday has no recollection of it today.
Institutional learning does not exist. Teams compensate with copy-pasted
system prompts, shared docs, and manual context injection -- all of which are
fragile, unversioned, and invisible to other team members.

### 1.4 Quality Drift

Same prompt, different quality between runs. Temperature settings, provider
changes, model version updates, and even time-of-day load balancing all shift
output quality in ways that are invisible to the user. A prompt that
consistently produced 9/10 output in March may produce 6/10 output in April
after a model update, with no notification and no way to detect the regression
without explicit quality gates.

### 1.5 Prompt Brittleness

Minor wording changes cause major output changes. There is no structural
contract between prompt and output. Moving a sentence, changing a synonym, or
reordering instructions can completely alter the result. The industry calls
this the **prompt sensitivity** problem. It makes prompt engineering
unreliable at scale -- what works in a demo breaks in production.

### 1.6 Vendor Lock-in

Knowledge trapped in one provider's context window. System prompts tuned for
Claude break on GPT. Custom instructions for ChatGPT do not transfer to
Gemini. The actual intelligence -- the prompts, the context, the reasoning
patterns -- is non-portable. Switching providers means rebuilding from
scratch.

### 1.7 Output Chaos

Free-text output with no schema, no validation, no governance. The model
returns a string. Whether that string is well-structured, complete, or even
internally consistent is unknowable without manual review. There are no type
contracts, no field requirements, and no structural validation. Every consumer
of LLM output must build their own parser and hope the format does not change.

### 1.8 Sycophancy

Models agree with users even when wrong. This is a well-documented artifact
of RLHF (Reinforcement Learning from Human Feedback) training: models learn
that agreement correlates with positive feedback signals. In practice, it
means models will validate bad ideas, skip criticism, and produce inflated
self-assessments. It blocks the honest feedback loop that quality requires.

### 1.9 Multi-Agent Coordination Failure

N agents with no shared vocabulary, no handoff protocol, and no quality floor.
The industry is building multi-agent systems where agents call other agents,
but without a shared type system, each agent invents its own terminology. A
"research card" from Agent A is the same thing as a "knowledge brief" from
Agent B, but neither agent knows that. Handoffs lose information, quality is
uneven, and the system drifts toward incoherence.

### 1.10 Knowledge Entropy

Best prompts die in chat threads. Architectural decisions are lost in Slack
DMs. The competitive analysis from last month lives in someone's clipboard.
Nothing compounds. Every project starts from zero because the knowledge
produced by previous projects was never typed, never stored, and never made
discoverable. This is the most expensive failure mode: the organization pays
for intelligence but never accumulates it.

### 1.11 What Existing Frameworks Do Not Solve

The industry has responded to these failure modes with orchestration
frameworks: LangChain, CrewAI, AutoGen, DSPy, LlamaIndex, Semantic Kernel.
Each solves real problems. None solves the structural ones.

| Gap | LangChain | CrewAI | DSPy | What is needed |
|-----|-----------|--------|------|----------------|
| Output governance | Opt-in callbacks | None | Metric optimization | **Mandatory** quality gates on every output |
| Typed knowledge | Pydantic for tool I/O | None | Typed signatures | **301 artifact kinds** with schema + validation |
| Knowledge compounding | None | None | None | Every artifact enriches future context |
| Zero-token validation | LLM-as-judge | None | None | Deterministic tooling at 0 inference cost |
| Runtime sovereignty | Model adapters | Partial | Model-agnostic | Same artifacts on Claude, GPT, Gemini, Ollama |
| API stability | Frequent breaking changes | Weekly releases | Stable | Versioned schemas, convention over config |

These frameworks are **orchestration layers for the stateless era**: they
route, chain, and parallelize LLM calls. What they do not do is type,
govern, persist, and compound the knowledge those calls produce.

CEXAI is not a better orchestration framework. It is a different category:
a **typed knowledge system** that sits above any LLM -- including those
orchestrated by LangChain, CrewAI, or DSPy. It governs what they produce.

---

## 2. The Solution: Typed Knowledge

CEXAI's core thesis: **every piece of AI-generated work should be a typed,
governed, exchangeable artifact**. Not a chat message. Not a loose file. A
typed artifact with identity, schema, validation, and provenance.

### 2.1 Kinds

CEXAI defines 301 artifact types -- called **kinds** -- registered in a
central kind registry (`.cex/kinds_meta.json`). Each kind is a category of
AI work product: `knowledge_card`, `agent`, `workflow`, `scoring_rubric`,
`landing_page`, `system_prompt`, `pipeline_template`, and 294 others.

Every kind has four structural components:

**YAML frontmatter.** Every artifact begins with a machine-readable header
that declares its identity:

```yaml
---
id: p01_kc_react_patterns
kind: knowledge_card
pillar: P01
title: "React Component Patterns for Production"
version: 1.0.0
quality: null
tags: [react, patterns, frontend, architecture]
related:
  - p01_kc_component_architecture
  - p03_sp_code_review_agent
---
```

The `quality: null` field is not a bug -- it is a design invariant. Artifacts
never self-score. Quality is assigned by peer review (a different nucleus than
the one that produced the artifact). This prevents sycophantic self-assessment.

**A builder.** Each kind has a builder -- a set of 12 instruction files (one
per pillar) stored in `archetypes/builders/{kind}-builder/`. When an LLM is
asked to produce an artifact of a given kind, it first loads the builder's
instruction set. This is the structural contract that replaces prompt
brittleness: the builder specifies exactly what the output must contain,
regardless of how the user phrases their request.

**A schema.** Each pillar defines a `_schema.yaml` that constrains what
fields an artifact may contain. The schema is validated by `cex_doctor.py`
(the system's linter) at artifact creation time. Artifacts that fail schema
validation are blocked from publication.

**Validation gates.** Every artifact must pass 6 universal hard gates:
H01 (frontmatter parses as valid YAML), H02 (id matches the filename),
H03 (kind matches the target kind), H04 (quality is null -- not self-scored),
H05 (required fields present), and H06 (body size does not exceed the kind's
byte cap). Kind-specific gates (H07+) are defined per builder.

### 2.2 Pillars

The 12 pillars are taxonomic axes that organize all knowledge in the system.
Every artifact lives in exactly one pillar. Every nucleus exercises all 12.

| Pillar | Domain | Example Kinds |
|--------|--------|---------------|
| P01 | Knowledge | knowledge_card, glossary_entry, citation |
| P02 | Model | agent, personality, model_provider |
| P03 | Prompt | system_prompt, prompt_template, chain |
| P04 | Tools | mcp_server, api_client, webhook |
| P05 | Output | landing_page, formatter, parser |
| P06 | Schema | input_schema, type_def, data_contract |
| P07 | Evaluation | scoring_rubric, benchmark, llm_judge |
| P08 | Architecture | decision_record, diagram, component_map |
| P09 | Config | env_config, feature_flag, rate_limit_config |
| P10 | Memory | entity_memory, knowledge_index, user_model |
| P11 | Feedback | quality_gate, guardrail, content_monetization |
| P12 | Orchestration | workflow, pipeline_template, schedule |

This is the "fractal" principle: the same 12-pillar structure repeats at every
level of the system. The genesis archetype (N00) defines it. Each nucleus
(N01-N07) mirrors it. Each builder provides one instruction file per pillar.
Structure is uniform from the macro (system architecture) to the micro
(individual artifact).

### 2.3 The Exchange

The X in CEXAI stands for Exchange. Intelligence compounds when shared.

Artifacts are modular, typed, and runtime-agnostic. A `knowledge_card` about
React patterns produced by N01 (Intelligence) can be injected into N03
(Engineering) when it builds a `system_prompt` for a code review agent. A
`scoring_rubric` from N05 (Operations) raises the quality bar for every
builder that references it. A `workflow` from one CEXAI instance can be
imported into another instance -- run `cex_doctor.py` to validate it, and it
integrates immediately because the type system is shared.

This is the compounding mechanism. Every artifact that enters the system
enriches the context available to every future artifact. Knowledge does not
decay -- it accumulates, cross-references, and strengthens the whole.

---

## 3. The 8-Function Pipeline

The 8F pipeline is the engineering core of CEXAI. It is the reasoning protocol
that every task passes through -- not just builds, but research, analysis,
orchestration, and validation. 8F is to CEXAI what a compiler pipeline is to a
programming language: the sequence of transformations that turns raw input into
governed output.

### 3.1 The Eight Functions

**F1 CONSTRAIN.** Resolve the target kind from the user's intent. Load the
pillar schema. Set naming conventions, byte limits, and density targets. This
is intent resolution -- the industry term from NLU systems like Rasa and
Dialogflow. The user says "make me a landing page"; F1 resolves
`kind=landing_page, pillar=P05, max_bytes=32768`.

**F2 BECOME.** Load the builder identity. The 12 ISO files for the target
kind are injected into the model's context. The model adopts the builder's
role, constraints, and domain vocabulary. This is where the model transforms
from a general-purpose language model into a specialist.

**F3 INJECT.** Context assembly. Load relevant knowledge cards, examples from
the compiled corpus, brand configuration, entity memory, and any domain-
specific context. This is the retrieval phase -- the R in RAG. The goal is
maximum context density: every source that could improve the output is
assembled before generation begins.

**F4 REASON.** Plan the approach. Determine how many sections the artifact
needs, whether to adapt an existing template or generate fresh, and what
references to include. This is the reasoning phase that separates structured
production from raw generation.

**F5 CALL.** Discover available tools. Cross-reference existing artifacts for
reuse. Check for similar artifacts that the new one should reference. This is
the tool-use layer where the model interacts with the system's infrastructure.

**F6 PRODUCE.** Generate the artifact. Follow the builder's instructions from
F2. Apply the plan from F4. Meet the density target (0.85 minimum). Produce
complete YAML frontmatter and a structured body.

**F7 GOVERN.** Validate the output. Run the 6 universal hard gates (H01-H06)
plus any kind-specific gates from the builder's evaluation ISO. Compute a
structural score (0-10, deterministic, zero LLM cost). If the score is below
the floor, return to F6 with feedback (max 2 retries). This is the quality
gate -- the mechanism that prevents output chaos.

**F8 COLLABORATE.** Save the artifact to the correct pillar directory. Compile
it (`.md` to `.yaml`). Run the indexer. Commit to git. Send a completion
signal. The artifact is now part of the system's knowledge base, discoverable
by every future 8F run.

### 3.2 The Leverage Principle

8F is the force multiplier. A 5-word user input becomes a professional
artifact because the pipeline does the work the user cannot:

```
User: "make me a landing page" (5 words)

  F1 CONSTRAIN:  kind=landing_page, pillar=P05, max=32KB
  F2 BECOME:     landing-page-builder loaded (12 ISOs)
  F3 INJECT:     10 context sources (brand, examples, KCs)
  F4 REASON:     12 sections planned, mobile-first, Tailwind
  F5 CALL:       3 similar artifacts found for reference
  F6 PRODUCE:    complete HTML (responsive, dark mode, SEO, a11y)
  F7 GOVERN:     7 hard gates passed, structural score 9/10
  F8 COLLABORATE: saved, compiled, committed, signaled

Output: structurally validated, governed landing page
```

The user does not need to know about builders, pillars, or gates. They state
intent; the pipeline handles constraint resolution, context injection,
planning, and structural validation. Semantic quality is verified separately
by peer review (a different nucleus).

### 3.3 Mode A vs Mode B: Decomposed Pipeline

Not every model can execute the full 8F pipeline. Frontier models (Claude
Opus, Sonnet) can run F1 through F8 autonomously -- this is **Mode A**. But
cheaper models (Haiku, Gemini Flash, local Ollama models) fail at reasoning-
heavy stages while succeeding at generation.

CEXAI solves this with **Mode B**, a 3-stage decomposition:

```
Stage 1: THINK  (F1-F4)
  Who:   Opus or Sonnet
  Cost:  ~2K tokens (reasoning only)
  Output: prompt_package (portable instruction file)

Stage 2: GENERATE  (F6)
  Who:   Any model (Haiku, Gemini Flash, Ollama, GPT)
  Cost:  Model-dependent (cheapest available)
  Input: prompt_package from Stage 1

Stage 3: VALIDATE  (F7-F8)
  Who:   Tools only (cex_doctor, cex_compile, cex_score)
  Cost:  0 tokens (deterministic tooling)
```

The **prompt_package** is the bridge between stages. It is a structured
Markdown file containing the builder identity, assembled context, generation
plan, and a fill-in template. Any model that can follow instructions can
execute Stage 2 -- it does not need to reason about what to build, only to
generate according to the specification.

This decomposition enables cost-efficient scaling. Stage 1 uses a capable
model once to plan. Stage 2 uses a cheap model to generate (potentially
hundreds of artifacts in parallel). Stage 3 uses zero-cost deterministic
tools to validate. In stress testing (STRESS_TEST_DECOMPOSE, April 2026),
Mode B with Haiku generation achieved structural scores of 9/10 across all
9 test tasks -- a 1-point delta from Opus Mode A baselines (10/10) -- at
3-5x lower inference cost due to stage decomposition.

---

## 4. The Seven Nuclei

Each nucleus is an AI department -- a specialized role with its own domain
vocabulary, decision heuristics, and optimization bias. Nuclei are not
chatbots. They are the organizational units of a knowledge factory.

| Nucleus | Department | Sin Lens | Optimization Bias |
|---------|-----------|----------|-------------------|
| N01 | Intelligence | Analytical Envy | Research depth, source quality, exhaustive coverage |
| N02 | Marketing | Creative Lust | Persuasion, aesthetic impact, audience resonance |
| N03 | Engineering | Inventive Pride | Technical precision, structural correctness |
| N04 | Knowledge | Knowledge Gluttony | Completeness, coverage, documentation density |
| N05 | Operations | Gating Wrath | Quality enforcement, testing rigor, gate discipline |
| N06 | Commercial | Strategic Greed | Revenue optimization, monetization leverage |
| N07 | Orchestrator | Orchestrating Sloth | Efficient delegation, minimal waste, maximum throughput |

### Why Sins?

The sin lenses are not branding -- they are **decision heuristics**. Every
nucleus encounters ambiguity. When the available data is incomplete, when there
are multiple valid approaches, when tradeoffs must be made -- the sin lens
determines which direction the nucleus leans.

When N01 (Intelligence) faces ambiguity, Analytical Envy says: "Find more
data. Two sources are not enough. Benchmark against competitors." When N06
(Commercial) faces the same ambiguity, Strategic Greed says: "Maximize the
revenue path. Price higher and justify with value." When N05 (Operations)
faces ambiguity about whether an artifact meets quality, Gating Wrath says:
"Block it. If there is doubt, the gate fails."

These are architectural decisions, not cosmetic ones. They produce different
outputs from the same input, because the optimization function is different
per nucleus. A multi-nucleus system where every unit optimizes for the same
thing is a monoculture. Diverse optimization biases produce robust,
well-rounded outputs.

### N00 Genesis and Community Verticals

N00 is the genesis archetype -- the base template from which all nuclei are
instantiated. It contains the 12-pillar schema definitions, the builder
architecture, and the canonical vocabulary. N00 is never deployed as a
runtime nucleus; it is the source of truth.

Community verticals (N08+) extend the system into domain-specific
territories. An N08 Healthcare nucleus would clone N00's structure, assign a
sin lens (e.g., Knowledge Gluttony for clinical data completeness), populate
domain-specific vocabulary, and begin producing typed artifacts within the
FHIR/HL7 domain. The architecture scales by instantiation, not by
modification.

---

## 5. Runtime Sovereignty

CEXAI runs on four runtimes: Claude (Anthropic), GPT/Codex (OpenAI), Gemini
(Google), and Ollama (local). The same pipeline, the same artifacts, the same
governance. No code changes, no prompt rewrites, no structural modifications.

### 5.1 How It Works

Runtime configuration lives in a single YAML file
(`.cex/config/nucleus_models.yaml`). Each nucleus has a primary model and a
fallback chain:

```yaml
n03:
  model: claude-opus-4-6
  fallback_chain: [claude, gemini, codex, ollama]
```

To switch N03 from Claude to Gemini, change one line. The builder ISOs, the
knowledge cards, the quality gates, and the 8F pipeline remain identical. The
prompt_package format is runtime-agnostic -- any model that can read Markdown
can execute it.

### 5.2 Model Tiers

Not every model has the same capabilities. CEXAI defines four tiers:

| Tier | Models | Pipeline Mode | Capabilities |
|------|--------|---------------|-------------|
| full_8f | Opus, Sonnet, Haiku | Mode A | F1-F8 autonomous (Haiku: 9/10 in stress test) |
| f6_generation | Gemini Flash, GPT | Mode B | F6 only (needs prompt_package) |
| preflight_aux | Gemini Pro, Codex | N/A | Read-only: web fetch, code scan |
| unsupported | Raw Ollama (untrained) | N/A | Blocked (zero deliverables in stress test) |

The routing engine (`cex_router_v2.py`) auto-detects the model tier and
selects the appropriate pipeline mode. A developer using the free Ollama tier
gets the same artifact types and validation as a developer using Claude Opus
-- the generation quality may differ, but the structural guarantees are
identical.

### 5.3 Budget Profiles

- **Free**: Ollama everywhere. No API keys. Download a model, run locally.
  Limited to Mode B with pre-compiled prompt packages.
- **Mixed**: Claude or Gemini for reasoning-heavy nuclei, Ollama for
  generation. Best cost/quality tradeoff.
- **Premium**: Opus across all nuclei (primary). Gemini Pro for preflight
  context. Per-nucleus fallback chains ensure no single provider blocks work.

---

## 6. The Zero-Token Toolchain

Most LLM frameworks send everything through the model: routing, validation,
scoring, parsing, retrieval. Every operation costs tokens. CEXAI inverts this:
**everything deterministic runs in Python. The LLM only does what only an LLM
can do -- reason (F4) and generate (F6).**

### 6.1 The Principle: Offload to Tools

CEXAI ships with 156 CLI tools (`_tools/cex_*.py`). Each replaces an operation
that other frameworks perform via LLM inference:

| Tool | What it replaces | Token cost |
|------|-----------------|------------|
| `cex_doctor.py` | LLM-as-judge for structural validation | **0 tokens** |
| `cex_compile.py` | LLM parsing and transforming artifacts | **0 tokens** |
| `cex_intent_resolver.py` | LLM routing intent to kind/pillar/nucleus | **0 tokens** |
| `cex_retriever.py` | LLM searching for similar artifacts (TF-IDF) | **0 tokens** |
| `cex_score.py` | LLM scoring quality (10 deterministic checks) | **0 tokens** |
| `cex_hooks.py` | LLM validating frontmatter correctness | **0 tokens** |
| `cex_preflight.py` | LLM doing local context retrieval | **0 tokens** |
| `cex_hygiene.py` | LLM auditing artifact CRUD rules | **0 tokens** |
| `cex_sanitize.py` | LLM checking ASCII compliance in code | **0 tokens** |
| `cex_flywheel_audit.py` | LLM auditing system health (109 checks) | **0 tokens** |

In a typical 8F pipeline run, 6 of the 8 functions involve tool calls. Only
F4 (REASON) and F6 (PRODUCE) require LLM inference. Everything else --
constraint resolution, builder loading, context retrieval, validation, scoring,
compilation, git operations -- is deterministic Python.

### 6.2 Mode B: The Cost Multiplier

The Mode B decomposition amplifies the token savings further:

```
                  Mode A (single expensive model)
                  ================================
                  Cost: ~8K-15K tokens per artifact (full F1-F8)

                  Mode B (decomposed)
                  ================================
                  Stage 1: THINK   ~2K tokens  (Opus: F1-F4, planning only)
                  Stage 2: GENERATE ~3K tokens  (cheap model: F6 only)
                  Stage 3: VALIDATE 0 tokens    (tools: F7-F8)
                  Total: ~5K tokens, split across tiers
```

The prompt_package bridges Stage 1 and Stage 2. It contains the complete
generation specification -- builder identity, assembled context, structural
template, and fill-in instructions. Any model that can follow Markdown
instructions can execute Stage 2. The planning intelligence (expensive) is
used once; the generation (cheap) can be parallelized across hundreds of
artifacts.

Mode B produces valid artifacts at 3-5x lower inference cost than Mode A
(estimated from stage decomposition: ~2K planning + ~3K generation vs ~8-15K
monolithic). For batch operations (scaffold 30 artifacts), the savings
compound: one Stage 1 planning pass generates 30 prompt_packages, each
executed by a cheap model in parallel.

### 6.3 Structural Score: Quality Without Inference

Traditional LLM quality evaluation uses LLM-as-judge -- sending the artifact
to another model for assessment. This is expensive (doubles the token cost)
and introduces its own sycophancy risk (the judge model may be generous).

CEXAI replaces this with a **structural score**: 10 deterministic checks
computed by `cex_doctor.py` and `cex_score.py` at zero token cost:

1. Frontmatter parses as valid YAML
2. ID matches filename convention
3. Kind matches target kind
4. Quality field is null (not self-scored)
5. Required fields present
6. Body size within kind byte cap
7. Wikilinks resolve to existing artifacts
8. Information density above 0.85 threshold
9. Section structure matches builder template
10. No undeclared terms in controlled vocabulary

These 10 checks catch structural defects -- malformed frontmatter, missing
fields, oversized bodies, broken wikilinks, vocabulary violations -- without
any LLM call. The remaining quality assessment (semantic coherence, factual
accuracy, creative quality) is handled by peer review -- a different nucleus
scores the artifact, not the one that produced it. This separation eliminates sycophantic
self-assessment while keeping the cost of routine validation at zero.

### 6.4 The Token Budget Comparison

Consider a typical enterprise operation: produce 30 artifacts across 12
pillars.

**Without CEXAI (raw LLM):**
- 30 generation calls: ~300K tokens
- 30 LLM-as-judge calls: ~150K tokens
- Ad-hoc routing/retrieval: ~50K tokens
- Total: ~500K tokens

**With CEXAI Mode A:**
- 30 generation calls: ~300K tokens
- Validation (tools): 0 tokens
- Routing (tools): 0 tokens
- Retrieval (tools): 0 tokens
- Total: ~300K tokens (40% reduction)

**With CEXAI Mode B:**
- 30 Stage 1 planning: ~60K tokens (Opus)
- 30 Stage 2 generation: ~90K tokens (Haiku/Flash)
- Stage 3 validation: 0 tokens
- Total: ~150K tokens (70% reduction, cheaper tiers)

The toolchain is not an optimization. It is the architecture. Every tool that
replaces an LLM call saves tokens permanently, on every run, for every user.

### 6.5 The Core Tools

CEXAI's 156 CLI tools serve four roles: they think, they build, they validate,
and they connect. Here are the principal tools in each category.

**Tools that THINK (routing + planning, 0 tokens):**

`cex_intent_resolver.py` -- Maps a natural-language phrase to a structured
tuple: `{kind, pillar, nucleus, verb}`. The user says "create a landing page";
the resolver outputs `kind=landing_page, pillar=P05, nucleus=N03,
verb=create`. This happens before any LLM call -- the model never wastes
tokens deciding what to build, only how to build it.

`cex_router_v2.py` -- Selects the model, tier, and execution mode for each
task. Reads `.cex/config/nucleus_models.yaml`, checks provider health via
`cex_quota_check.py`, and routes: Opus for reasoning, Haiku for generation,
Ollama for free-tier. Auto-detects Mode A vs Mode B based on model capability.

`cex_preflight.py` -- Assembles context before the LLM sees the task. Three
phases: Phase 0 gathers external context via MCP (web fetch, GitHub); Phase 1
runs local TF-IDF retrieval across the artifact corpus; Phase 2 reranks
results. The LLM receives pre-curated context instead of raw search results.

**Tools that BUILD (8F pipeline execution):**

`cex_8f_runner.py` -- The pipeline executor. Takes a user intent, resolves
the kind, loads the builder, assembles context, and either generates (Mode A)
or decomposes into prompt_package + cheap generation (Mode B). Key flags:
`--execute` (call LLM), `--dry-run` (preview), `--mode auto|A|B`,
`--model <any>`, `--prompt-package <file>`, `--verbose`.

`cex_crew.py` -- Instantiates and runs composable multi-role teams. A crew is
a recipe: N roles with a process topology (sequential, hierarchical, or
consensus). Each role executes its own 8F pipeline. The crew layer
coordinates handoffs and enforces a charter-level quality gate after all
roles complete. CLI: `list`, `show <name>`, `run <name> --execute`.

`cex_evolve.py` -- The self-improvement engine. Five modes: `sweep` (batch
heuristic fixes, 0 tokens), `single` (one artifact, heuristic), `auto`
(heuristic first, agent if score < 8.5), `agent` (full AutoResearch with
budget tracking), `cluster` (evolve related artifacts atomically). The
heuristic mode applies deterministic fixes -- structural corrections, density
improvements, missing fields -- at zero LLM cost. Agent mode invokes the LLM
only when mechanical fixes are insufficient.

**Tools that VALIDATE (governance, 0 tokens):**

`cex_doctor.py` -- The system linter. Validates every artifact against its
kind schema, checks 6 universal hard gates (H01-H06), runs kind-specific
gates (H07+), computes structural score. Catches ~80% of defects without
any LLM call. Runs on single files or the entire corpus.

`cex_compile.py` -- Compiles `.md` artifacts to `.yaml`, resolves wikilinks,
updates the artifact index. Also supports reverse compilation: `--target
claude-md` exports to CLAUDE.md format, `--target cursorrules` exports to
Cursor format, `--target customgpt` exports to GPT format.

`cex_flywheel_audit.py` -- 109 system health checks across 6 layers (Genesis,
Pillars, Nuclei, Archetypes, Knowledge, Tools), 7 integration wires, and 7
dependency cascades. Every check is classified: WIRED (works), BROKEN
(documented but fails), PHANTOM (documented but missing), or ORPHAN (exists
but undocumented). Runs in `audit`, `heal` (generate fix plan), or `loop`
(autonomous audit-heal-reaudit cycles) modes.

**Tools that CONNECT (cross-runtime, 0 tokens):**

`cex_retriever.py` -- Full-corpus TF-IDF similarity search. Given an artifact
or a query, finds the most similar artifacts in the knowledge base. Used by
F3 INJECT to assemble context and by F5 CALL to find reusable components.

`cex_index.py` -- Builds and maintains the wikilink graph. Every `[[artifact]]`
reference in the corpus is tracked, resolved, and validated. Broken links are
flagged. The graph enables cross-artifact navigation and dependency analysis.

`cex_prompt_cache.py` -- Caches assembled prompts to avoid re-computing
context for repeated operations. Cache keys are content-hashed; stale entries
are evicted automatically.

### 6.6 Autonomous Tools: No Human in the Loop

Several CEXAI tools run fully autonomously -- they make decisions, execute
actions, and manage failures without human intervention.

`cex_mission_runner.py` -- The autonomous orchestrator. Reads a mission plan,
dispatches nuclei across waves (respecting dependency order), waits for
completion signals, applies quality gates, retries failures, and consolidates
results. Two modes: **wave** (dispatch all in wave, wait all, gate, next wave)
and **continuous** (dispatch, poll, immediately re-dispatch idle nuclei). Runs
end-to-end with zero human interaction. Exit codes: 0=success, 1=timeout,
2=quality failure.

`overnight.ps1` -- The 24/7 autonomous runner. Runs 4 phases unattended:
Phase 1 bootstraps empty artifacts (structure only). Phase 2 evolves them via
AutoResearch (heuristic first, agent if below threshold). Phase 3 fills gaps
via `cex_auto.py`. Phase 4 mines domain knowledge. Budget-tracked (default
500K tokens), crash-resilient (state checkpoints + lock files), and
self-terminating (stops when target quality is reached or budget is
exhausted). A **farm mode** runs indefinitely with infinite budget -- pure
knowledge mining.

`cex_signal_watch.py` -- The coordination backbone. Monitors
`.cex/runtime/signals/` for JSON signal files written by completed nuclei.
Tracks nucleus name, status (complete/working/crashed), quality score, and
process liveness. Blocks until all expected nuclei signal or timeout. Used
by `cex_mission_runner.py` for wave synchronization. Zero tokens, zero
network -- pure filesystem polling with process introspection.

`dispatch.sh` -- The multi-runtime spawner. Launches nuclei across 5 backends
(Claude, Gemini, Codex, Ollama, LiteLLM) with 7 dispatch modes: `solo`
(single nucleus), `grid` (up to 6 parallel), `swarm` (N parallel builders of
same kind with worktree isolation), plus backend-specific variants. Session
tracking enables multiple N07 orchestrators to run simultaneously without
conflicts. Zero LLM overhead -- pure process management.

### 6.7 Hooks: Automatic Governance at Every Boundary

CEXAI hooks run automatically at system boundaries. They are not optional
middleware -- they are mandatory gates that fire without human invocation.

**Pre-commit hook** (`cex_hooks.py pre-commit`): Fires before every `git
commit`. Validates 8 categories: artifact frontmatter, file encoding
(ASCII-only for code), PowerShell syntax, YAML validity, builder ISO
integrity, secret scanning (blocks `.env` and credential files), and root
write protection. A commit that fails any check is blocked. The developer
sees exactly which gate failed and why.

**Pre-save hook** (`cex_hooks.py pre-save`): Fires before any artifact is
written to disk. Validates frontmatter structure, naming conventions, and
size constraints against the kind schema. Catches errors before they reach
the filesystem.

**Post-save hook** (`cex_hooks.py post-save`): Fires after an artifact is
saved. Automatically compiles the artifact (`.md` to `.yaml`), updates the
wikilink index, and rebuilds the search corpus. The developer never runs
compilation manually -- the hook handles it.

**Validate-all** (`cex_hooks.py validate-all`): A sweep hook that checks every
artifact in a nucleus directory. Used by quality gates to verify corpus-wide
integrity before deployment or publication.

The hook architecture means that governance is not a step developers remember
to do -- it is a boundary they cannot bypass. Every commit is validated.
Every save is compiled. Every artifact is indexed. The system governs itself.

---

## 7. The Call to Contribute

CEXAI is open source under the MIT license. The architecture is designed for
community extension. Here is what you can build.

### 7.1 New Kinds

Propose and build a new artifact type. Fork the repository, create a builder
directory (`archetypes/builders/{kind}-builder/`) with 12 ISO files (one per
pillar), register the kind in `.cex/kinds_meta.json`, and submit a pull
request. The builder smoke matrix (Wave 3) validates that your kind produces
artifacts that pass all gates.

### 7.2 Improved Builders

The existing 302 builders each contain 12 instruction files -- over 3,600
ISOs in total. Many can be improved with better examples, stricter evaluation
rubrics, or more precise prompt instructions. Pick a builder, study its
output quality, and submit improvements to specific ISOs.

### 7.3 New Nuclei

Create a vertical for your domain. Clone N00 (the genesis archetype), assign
a sin lens, populate the 12-pillar directory structure, create the 9 required
assets (rule file, nucleus definition, agent card, domain vocabulary,
component map, system prompt, boot scripts, permissions), and register the
routing configuration. The new-nucleus bootstrap rule
(`.claude/rules/new-nucleus-bootstrap.md`) documents the complete process.

Candidate verticals:

| Nucleus | Domain | Sin Lens | Key Kinds |
|---------|--------|----------|-----------|
| N08 | Healthcare | Knowledge Gluttony | fhir_agent, clinical_knowledge_card |
| N09 | FinTech | Strategic Greed | risk_model, compliance_check |
| N10 | EdTech | Inventive Pride | course_module, adaptive_assessment |
| N11 | Legal | Gating Wrath | contract_template, compliance_framework |
| N12 | GovTech | Analytical Envy | policy_analysis, public_service_spec |

### 7.4 Knowledge Cards

The atomic unit of the system. Research any topic, produce a typed knowledge
card with frontmatter and structured body, submit it. Every knowledge card
enriches the context available to every builder. A knowledge card about React
patterns helps the prompt_template builder for React code generation. A
knowledge card about API design patterns improves every api_client builder.

### 7.5 Tools

Add CLI tools, MCP servers, API clients, or browser integrations to expand
the system's capability surface. Tools live in `_tools/` and integrate with
the 8F pipeline at F5 CALL. The existing 156 tools cover compilation,
validation, scoring, retrieval, routing, orchestration, and preflight --
but gaps remain in areas like automated deployment, performance benchmarking,
and cross-repository synchronization.

### 7.6 Cross-Runtime Testing

Test on Ollama with local models and report results. Stress test data
(STRESS_TEST_DECOMPOSE, April 2026) shows clear results:

- **llama3.1:8b**: 7/10 structural score on 9/9 Mode B tasks (the only
  successful open-source model)
- **qwen3:14b, qwen3:8b, gemma2:9b, cex-student**: 0/10 -- blocked by
  insufficient reasoning capacity for even Mode B generation
- **Raw Ollama without prompt packages**: zero deliverables across all models

The frontier is narrow: local models require Mode B decomposition (the
prompt_package carries the reasoning they cannot do), and even then only
llama3.1:8b currently passes. The community can push this by testing more
models, more kinds, and fine-tuning on CEXAI's published training data.

### 7.7 The Compounding Thesis

Every contributor's artifact makes every other contributor's work better. A
`scoring_rubric` for API clients raises the quality bar for every
`api_client` builder. A `knowledge_card` about prompt engineering techniques
improves every `system_prompt` produced by any nucleus. A `workflow` for code
review processes enriches the context available to every engineering task.

This is the core thesis: intelligence compounds when exchanged. The more
artifacts in the system, the richer the context for every new artifact. The
more builders, the more kinds the system can produce. The more nuclei, the
more domains it covers. Growth is not additive -- it is multiplicative.

### 7.8 Getting Started

Three commands. Five minutes. First governed artifact:

```bash
git clone https://github.com/GatoaoCubo/cex.git && cd cex
pip install -r requirements.txt
python _tools/cex_8f_runner.py "create knowledge card about <your topic>" --execute
```

The third command runs the full 8F pipeline: resolves the kind, loads the
builder, assembles context, generates the artifact, validates against 6 hard
gates, compiles to YAML, and commits to git. You get a typed, governed,
exchangeable artifact -- not a chat message.

To validate independently:

```bash
python _tools/cex_doctor.py <path-to-artifact>
```

Five minutes from clone to first governed artifact. No configuration required
for the first experience -- `cex_bootstrap.py` configures brand identity when
you are ready to customize.

---

## 8. Architecture Reference

### 8.1 8F Pipeline Flow

```
                         Mode A (full_8f tier)
                         ======================
User Intent
    |
    v
+------------+    +----------+    +----------+    +----------+
| F1         |    | F2       |    | F3       |    | F4       |
| CONSTRAIN  |--->| BECOME   |--->| INJECT   |--->| REASON   |
| kind/schema|    | builder  |    | context  |    | plan     |
+------------+    +----------+    +----------+    +----------+
                                                       |
    +--------------------------------------------------+
    |
    v
+----------+    +----------+    +----------+    +----------+
| F5       |    | F6       |    | F7       |    | F8       |
| CALL     |--->| PRODUCE  |--->| GOVERN   |--->|COLLABORATE|
| tools    |    | generate |    | validate |    | save+git |
+----------+    +----------+    +--+-------+    +----------+
                                   |
                              FAIL | (max 2 retries)
                                   |
                                   +---> back to F6


                      Mode B (decomposed, cheap models)
                      ==================================
Stage 1: THINK                  Stage 2: GENERATE     Stage 3: VALIDATE
(Opus/Sonnet)                   (Any model)           (Tools only, 0 tokens)
+---+---+---+---+               +----------+          +----------+----------+
|F1 |F2 |F3 |F4 |---> prompt -->| F6       |---> raw->| F7       | F8       |
|   |   |   |   |    package    | PRODUCE  |  artifact| GOVERN   |COLLABORATE|
+---+---+---+---+               +----------+          +----------+----------+
```

### 8.2 Nucleus Hierarchy

```
                    N00 Genesis (archetype -- never deployed)
                    |
                    | instantiates
                    |
    +-------+-------+-------+-------+-------+-------+
    |       |       |       |       |       |       |
   N01     N02     N03     N04     N05     N06     N07
   Intel   Mktg    Eng     Know    Ops     Comm    Orch
   Envy    Lust    Pride   Glutt   Wrath   Greed   Sloth
    |       |       |       |       |       |       |
    |       |       |       |       |       |       |
    +-------+-------+-------+-------+-------+-------+
                    |
                    | community extends
                    |
    +-------+-------+-------+-------+-------+
    |       |       |       |       |       |
   N08     N09     N10     N11     N12    ...
   Health  Fin     Ed      Legal   Gov
```

### 8.3 Pillar x Nucleus Matrix

Every nucleus exercises all 12 pillars. Each cell is a directory containing
typed artifacts.

```
         P01  P02  P03  P04  P05  P06  P07  P08  P09  P10  P11  P12
        Know  Mod  Prm  Tool Out  Schm Eval Arch Conf Mem  Fdbk Orch
       +----+----+----+----+----+----+----+----+----+----+----+----+
  N01  | KC | ag | sp | .. | .. | .. | sr | dr | .. | em | qg | wf |
       +----+----+----+----+----+----+----+----+----+----+----+----+
  N02  | KC | ag | sp | .. | lp | .. | sr | dr | .. | em | qg | wf |
       +----+----+----+----+----+----+----+----+----+----+----+----+
  N03  | KC | ag | sp | mc | fm | is | bm | cm | ec | em | gl | pt |
       +----+----+----+----+----+----+----+----+----+----+----+----+
  N04  | KC | ag | sp | .. | .. | .. | sr | dr | .. | ki | qg | wf |
       +----+----+----+----+----+----+----+----+----+----+----+----+
  N05  | KC | ag | sp | bt | .. | .. | sr | ac | ec | em | qg | wf |
       +----+----+----+----+----+----+----+----+----+----+----+----+
  N06  | KC | ag | sp | .. | lp | .. | sr | dr | .. | em | cm | wf |
       +----+----+----+----+----+----+----+----+----+----+----+----+
  N07  | KC | ag | sp | .. | .. | .. | .. | dr | .. | em | .. | ms |
       +----+----+----+----+----+----+----+----+----+----+----+----+

Key: KC=knowledge_card, ag=agent, sp=system_prompt, mc=mcp_server,
     lp=landing_page, is=input_schema, sr=scoring_rubric, bm=benchmark,
     dr=decision_record, cm=component_map, ac=agent_card, ec=env_config,
     em=entity_memory, ki=knowledge_index, qg=quality_gate, gl=guardrail,
     wf=workflow, pt=pipeline_template, ms=mission, fm=formatter,
     bt=browser_tool
```

### 8.4 Artifact Lifecycle

```
CREATE                    COMPILE                 VALIDATE
+------------------+      +------------------+    +------------------+
| F6 PRODUCE       |      | cex_compile.py   |    | cex_doctor.py    |
| .md with YAML    |----->| .md -> .yaml     |--->| H01-H06 gates    |
| frontmatter +    |      | wikilink resolve |    | kind-specific H07+|
| structured body  |      | index update     |    | structural score |
+------------------+      +------------------+    +--------+---------+
                                                           |
                                                      PASS | FAIL
                                                           |
                          +------------------+    +--------v---------+
                          | EXCHANGE         |    | GOVERN           |
                          | Import to other  |<---| git commit       |
                          | CEXAI instance   |    | signal complete  |
                          | or share via git |    | archive to       |
                          +------------------+    | knowledge base   |
                                                  +------------------+
```

---

## Appendix A: Key Statistics

| Metric | Value | Source |
|--------|-------|--------|
| Artifact kinds | 301 | .cex/kinds_meta.json |
| Builders | 302 | archetypes/builders/ |
| Builder ISOs | 3,646 | archetypes/builders/\*\*/bld_\*.md |
| Pillars | 12 | N00_genesis/P01-P12 |
| Nuclei (core) | 7 | N01-N07 |
| Runtimes | 4 | Claude, GPT/Codex, Gemini, Ollama |
| CLI tools | 156 | _tools/cex_\*.py |
| Sub-agent definitions | 302 | .claude/agents/\*.md |
| Test files | 190 | _tools/tests/test_\*.py |
| Test functions | 2,604 | pytest collected |
| Total artifacts in repo | 2,735 | N0*/P* directories |
| Structural score (deterministic) | 10-point scale | cex_doctor.py + cex_score.py |
| Zero-token tool operations | 10+ | Section 6 toolchain |

## Appendix B: Glossary of Key Terms

| Term | Definition |
|------|-----------|
| **Kind** | An artifact type from the 301-kind taxonomy (e.g., knowledge_card, agent, workflow) |
| **Pillar** | One of 12 taxonomic axes (P01 Knowledge through P12 Orchestration) |
| **Nucleus** | A specialized AI department (N01-N07) with a domain, sin lens, and optimization bias |
| **Builder** | A 12-file instruction set that teaches an LLM to produce a specific kind |
| **ISO** | One of the 12 builder instruction files, mapped 1:1 to pillars |
| **8F Pipeline** | The 8-function reasoning protocol (CONSTRAIN through COLLABORATE) |
| **Mode A** | Full 8F executed by one model (requires full_8f tier) |
| **Mode B** | Decomposed 8F: think (Opus) + generate (cheap model) + validate (tools) |
| **Prompt Package** | Stage 1 output in Mode B: portable instructions for any generation model |
| **Sin Lens** | A decision heuristic based on one of the seven deadly sins, assigned per nucleus |
| **Structural Score** | A 10-point deterministic quality metric computed by tools, not by the model |
| **Hard Gate** | A validation check (H01-H06+) that blocks publication if failed |
| **Exchange** | The principle that typed artifacts flow between nuclei, runtimes, and instances |

---

## Companion Annexes

Each annex was produced autonomously by a specialized nucleus, applying its
sin lens to the whitepaper's claims. Together they form the evidence base,
competitive context, business case, and implementation reference.

| Annex | Title | Nucleus | Lens | Path |
|-------|-------|---------|------|------|
| A | Reproducibility & Evidence | N05 | Gating Wrath | `docs/WHITEPAPER_ANNEX_A_REPRODUCIBILITY.md` |
| B | Competitive Landscape | N01 | Analytical Envy | `N01_intelligence/P01_knowledge/kc_whitepaper_competitive_landscape.md` |
| C | Technical Architecture Deep-Dive | N03 | Inventive Pride | `N03_engineering/P08_architecture/ctx_whitepaper_technical_deepdive.md` |
| D | Practical Solutions to 10 Failure Modes | N03 | Inventive Pride | `N03_engineering/P01_knowledge/kc_whitepaper_practical_solutions.md` |
| E | Business Case & Adoption | N06 | Strategic Greed | `N06_commercial/P01_knowledge/kc_whitepaper_business_case.md` |
| F | Glossary | N04 | Knowledge Gluttony | `N04_knowledge/P01_knowledge/kc_whitepaper_glossary.md` |
| G | FAQ | N04 | Knowledge Gluttony | `N04_knowledge/P01_knowledge/kc_whitepaper_faq.md` |

**Claude CLI as Orchestration Infrastructure**: `N03_engineering/P08_architecture/ctx_whitepaper_claude_cli_infra.md`

These annexes are versioned alongside this whitepaper. Each references specific
commits, tool paths, and stress test results that can be independently verified.

---

**License**: MIT

**Repository**: [github.com/GatoaoCubo/cex](https://github.com/GatoaoCubo/cex)

**Contact**: financeiro@gatoaocubo3.com

---

*This document was produced by the CEXAI system it describes -- N01
(Intelligence, Analytical Envy) authored it via the 8F pipeline, validated
by N05 (Operations, Gating Wrath), and governed by N07 (Orchestrator,
Orchestrating Sloth).*
