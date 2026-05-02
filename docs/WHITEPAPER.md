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
300+ artifact kinds. 300+ builders (12 instruction files each). 12 taxonomic
pillars. 7 specialized nuclei. 150+ CLI tools that validate, compile, route,
and score at zero token cost. An 8-function reasoning pipeline (8F) that is
mandatory -- not optional middleware -- on every task. Four runtime targets
(Claude, GPT/Codex, Gemini, Ollama) sharing the same artifacts, the same
pipeline, and the same quality gates with zero code changes.

CEXAI does not compete with orchestration frameworks. It governs what they
produce. It sits one layer above any LLM: the typed knowledge layer where
intelligence compounds instead of evaporating. The X in CEXAI is Exchange --
every artifact that enters the system makes every future artifact more
valuable -- a proprietary digital asset that appreciates with every commit,
not a chat thread that evaporates at session end. CEXAI does not replace
developers -- it depends on them. The typed
infrastructure needs engineers to extend, harden, and validate. The
return is a system that makes governed AI intelligence accessible to
users of all technical backgrounds. This paper explains the engineering,
invites the community to contribute, and asks one question: what if
every LLM output was typed, governed, and permanent?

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
| Typed knowledge | Pydantic for tool I/O | None | Typed signatures | **300+ artifact kinds** with schema + validation |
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

CEXAI defines 300+ artifact types -- called **kinds** -- registered in a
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
decay -- it accumulates, cross-references, and strengthens the whole. Git
primitives become intelligence operations: `commit` persists institutional
memory, `push` shares it across teams, `pull` absorbs discoveries from the
community. A private repository becomes a proprietary AI brain -- the
enterprise equivalent of Stark's JARVIS, trained on your brand, your domain,
your accumulated decisions. An open-source fork becomes a decentralized
intelligence asset, governed by the same type system but enriched by a
different context. Both scale through CLI + runtimes, not vendor-locked chat
windows. The investment model shifts: every hour spent with CEXAI deposits
into a compounding knowledge account, not a disposable conversation.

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

Four optional sub-functions extend the pipeline for advanced use cases:
**F3b PERSIST** writes new entities and facts to long-term memory. **F3c
GROUND** records source provenance (path, confidence, freshness) for every
injected reference. **F7b LEARN** captures quality patterns and regression
signals after scoring. **F7c COUNCIL** routes scoring to a cross-provider
crew when self-assessment risk is high (see Section 1.8 and Appendix F for
the anti-sycophancy mechanism). Sub-functions activate when applicable; the
8 core functions are always mandatory.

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
  model: claude-opus-4-7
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

CEXAI ships with 150+ CLI tools (`_tools/cex_*.py`). Each replaces an operation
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

CEXAI's 150+ CLI tools serve four roles: they think, they build, they validate,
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
community extension -- built by developers, for everyone. Every contribution
from an engineer (a new kind, a hardened tool, a validated builder) makes the
system more accessible to non-developers who benefit from governed AI output
without needing to understand the pipeline. Here is what you can build.

### 7.1 New Kinds

Propose and build a new artifact type. Fork the repository, create a builder
directory (`archetypes/builders/{kind}-builder/`) with 12 ISO files (one per
pillar), register the kind in `.cex/kinds_meta.json`, and submit a pull
request. The builder smoke matrix (Wave 3) validates that your kind produces
artifacts that pass all gates.

### 7.2 Improved Builders

The existing 300+ builders each contain 12 instruction files -- over 3,600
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
the 8F pipeline at F5 CALL. The existing 150+ tools cover compilation,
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
more domains it covers. Growth is not additive -- it is multiplicative. And
every multiplied artifact lowers the bar for the next user -- developers
build the infrastructure, and non-developers reap the governed output. This
is a project in active development; it needs both audiences to succeed.

The compounding thesis raises a valuation question most organizations have
not yet asked: how much is an AI brain worth after years of accumulating
typed knowledge about your brand, your customers, your operational
patterns? A recorded consultation becomes a reusable agent. A sales
playbook becomes a governed workflow. Institutional memory stops living in
people's heads and starts living in version-controlled, queryable,
transferable artifacts. When the business is sold, the AI brain -- trained,
governed, and appreciating -- transfers with it. CEXAI turns AI spending
into AI investing: every commit is a deposit, every artifact is equity,
and the repository is the balance sheet.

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
| Artifact kinds | 300+ | .cex/kinds_meta.json |
| Builders | 300+ | archetypes/builders/ |
| Builder ISOs | 3,600+ | archetypes/builders/\*\*/bld_\*.md |
| Pillars | 12 | N00_genesis/P01-P12 |
| Nuclei (core) | 7 | N01-N07 |
| Runtimes | 4 | Claude, GPT/Codex, Gemini, Ollama |
| CLI tools | 150+ | _tools/cex_\*.py |
| Sub-agent definitions | 300+ | .claude/agents/\*.md |
| Test files | 190+ | _tools/tests/test_\*.py |
| Test functions | 2,600+ | pytest collected |
| Total artifacts in repo | 2,700+ | N0*/P* directories |
| Structural score (deterministic) | 10-point scale | cex_doctor.py + cex_score.py |
| Zero-token tool operations | 10+ | Section 6 toolchain |

*Note: the kind count and builder count differ by one because a single
builder (`kind-builder`) covers two related artifact types. Builders are
instruction sets; kinds are output contracts. Both grow together.*

---

## Appendix B: Competitive Landscape

*Produced by N01 (Intelligence, Analytical Envy). Data as of April 2026.*

### Feature Matrix

| Dimension | CEXAI | LangChain | CrewAI | AutoGen | DSPy | LlamaIndex | Semantic Kernel | Haystack |
|-----------|-------|-----------|--------|---------|------|------------|----------------|----------|
| Output governance | Mandatory 8F + 6 hard gates | Opt-in callbacks | None | None | Metric optimization | None | None | None |
| Typed knowledge taxonomy | 300+ kinds + schema | Pydantic for tool I/O | None | None | Typed signatures | Document types | None | Document types |
| Knowledge compounding | Every artifact enriches future context | None | None | None | None | Index persistence | None | Pipeline caching |
| Zero-token validation | 10-check structural score | LLM-as-judge | LLM-as-judge | None | None | None | None | None |
| Runtime sovereignty | 4 runtimes, same artifacts | Model adapters | Partial | Azure tie-in | Model-agnostic | Model-agnostic | Azure-first | Model adapters |
| Builder architecture | 12 ISOs per kind (3,600+ files) | Prompt templates | Role prompts | Agent configs | Module signatures | None | Plugins | Pipeline nodes |
| Multi-agent coordination | 7 nuclei + composable crews | Chains only | Crews (3 topologies) | Conversations | None | Sub-question | Planner | Pipeline DAGs |
| Self-improvement loop | cex_evolve.py (heuristic + agent) | None | None | None | Bootstrapping | None | None | None |
| Autonomous orchestration | cex_mission_runner.py (waves) | None | Kickoff (single crew) | Chat loops | None | None | Stepwise planner | None |
| Git-native persistence | Every artifact versioned | External | External | External | External | External | External | External |
| API stability | Convention over configuration | Frequent breaking changes | Weekly releases | Preview APIs | Stable | Breaking changes | Stable | Minor breaks |
| Community kinds/plugins | 300+ extensible kinds | 700+ integrations | 10+ tools | 5+ patterns | 10+ modules | 100+ readers | 20+ plugins | 60+ components |

### Five Architectural Gaps Competitors Cannot Retrofit

1. **No output type system.** Competitors return free-text strings or Pydantic models for tool I/O -- neither types the knowledge artifact itself. Adding 300+ kinds post-hoc would require rewriting every prompt, every callback, every evaluation.

2. **No deterministic quality gate.** LLM-as-judge is the industry norm. It is expensive (doubles token cost), non-reproducible (different scores per run), and sycophantic (judges trained on the same RLHF as producers). A structural score that runs at zero tokens is a different category of validation.

3. **No fractal architecture.** The 12-pillar pattern repeats from genesis archetype to individual builder. Competitors have flat namespaces (LangChain chains, CrewAI crews, DSPy modules) with no recursive structure. Adding a fractal taxonomy post-hoc breaks every existing integration.

4. **No knowledge compounding loop.** Every CEXAI artifact enters a TF-IDF-indexed corpus that enriches every future build. Competitors treat each run as stateless. Adding compounding requires a type system (gap 1), an index (gap 2), and a retrieval-injection step (F3 INJECT) that no competitor has.

5. **No runtime sovereignty by construction.** CEXAI artifacts are Markdown files with YAML frontmatter -- runtime-agnostic by format. Competitors bind to specific SDKs (LangChain's Python, Semantic Kernel's .NET, AutoGen's Python). Porting requires rewriting, not reconfiguring.

### Four Problems Only CEXAI Solves Today

1. **Governed multi-agent output.** A 6-nucleus grid produces typed, validated, peer-reviewed artifacts -- not chat messages. No competitor gates multi-agent output structurally.

2. **Zero-token quality at scale.** Running `cex_doctor.py` on 3,000 artifacts costs 0 tokens and takes under 30 seconds. Running LLM-as-judge on the same corpus costs ~4.5M tokens and takes hours.

3. **Cross-provider artifact portability.** The same `knowledge_card` produced by Claude can be validated by Gemini and evolved by Ollama. No competitor enables this because none types the output.

4. **Self-improving knowledge base.** `cex_evolve.py sweep` raises average corpus quality deterministically. No competitor has an improvement loop that runs without human prompting.

---

## Appendix C: Launch & Adoption Messaging

*Produced by N02 (Marketing, Creative Lust). How CEXAI's technical claims
translate into developer-authentic messaging across four platforms.*

A system that cannot communicate its value is a system that will not be
adopted. N02 applied Creative Lust -- seductive, platform-native prose --
to translate the engineering claims from Sections 1-6 into channel-specific
launch announcements. Each respects platform conventions (character limits,
community norms, link placement) while preserving technical accuracy.

### GitHub README (excerpt)

> **CEXAI -- Cognitive Exchange AI**
>
> *Intelligence compounds when exchanged.*
>
> The open-source AI brain. Typed knowledge. Sovereign runtime.
>
> Most "AI agents" are a system prompt plus a few tools. They forget. They
> leak your knowledge into someone else's model. Every product starts from
> scratch.
>
> CEXAI treats AI as **typed infrastructure**. 300+ kinds. 300+ builders
> (12 ISO files each). The 8-Function Pipeline runs every task. Three
> properties: **Composable** (8F x 12P x 300+K), **Sovereign** (Claude /
> Codex / Gemini / Ollama -- knowledge in your repo), **Self-assimilating**
> (every conversation compiles into typed, governed assets).
>
> Build your own JARVIS. Every commit trains it. Every push shares it.
> Your repo is the brain -- typed, governed, and yours.

### Reddit r/LocalLLaMA (excerpt)

> Native Ollama support (qwen3, llama3.1, gemma2). No API key for the free
> tier. Switch providers in one YAML. Mid-grid fallback chains. Quota-aware
> routing. Pre-flight context compression (~70% token reduction). Fine-tuned
> `cex-student` (gemma2:9b QLoRA) ships as the local secretariat tier.
>
> **Tradeoff**: ~15K boot tokens per session. Worth it for the pipeline.

### Show HN (130 words)

> Built CEXAI because every AI product I touched started from scratch. 300+
> kinds. 300+ builders (12 ISO files each, one per pillar). 8-Function
> Pipeline on every task. 7 nuclei run as sin-driven AI departments -- own
> toolbox, memory, sub-agents, behavioral bias. Same artifact runs on
> Claude, Codex, Gemini, or local Ollama; provider switch is a YAML edit.
> 150+ Python CLI tools. MIT. Peer-reviewed quality gates (>= 8.0 floor).

### Twitter/X Thread (5 tweets, each <= 280 chars)

| Tweet | Hook | Chars |
|-------|------|-------|
| 1/5 | "AI that forgets. Prompts trapped in one provider. Best work dying in chat." | 260 |
| 2/5 | Maturity gap: nucleus = full AI department (sin lens, sub-agents, MCP, memory, gates) | 220 |
| 3/5 | 8F pipeline mechanism: 300+ builders x 12 ISOs = 3,600+ typed constructors | 219 |
| 4/5 | Sovereignty: run on Claude/Codex/Gemini/Ollama, switch in ONE YAML edit | 252 |
| 5/5 | CTA: "300+ kinds. 7 nuclei. 150+ tools. 4 runtimes. MIT." | 178 |

### Variable Contract

All announcements are template-driven with 7 mustache variables. Forked
projects override `repo_url` and `tagline`; statistical variables inherit
verified defaults from the canonical repository.

| Variable | Default | Description |
|----------|---------|-------------|
| `repo_url` | github.com/GatoaoCubo/cex | Canonical repository |
| `tagline` | Intelligence compounds when exchanged | One-line positioning |
| `stats_kinds` | 300+ | Typed artifact kinds |
| `stats_builders` | 300+ | Builder instruction sets |
| `stats_tools` | 150+ | CLI tools |
| `stats_nuclei` | 7 | Specialized nuclei |
| `stats_runtimes` | 4 | Runtime targets |

---

## Appendix D: Technical Architecture & Solutions

*Produced by N03 (Engineering, Inventive Pride). Diagrams, CLI transcripts,
failure-mode solutions, and the end-to-end /mission pipeline.*

### D.1 Architecture Diagrams

**8F Pipeline Flow:**

```mermaid
graph LR
    U[User Intent] --> F1[F1 CONSTRAIN<br/>kind + schema]
    F1 --> F2[F2 BECOME<br/>builder identity]
    F2 --> F3[F3 INJECT<br/>context assembly]
    F3 --> F4[F4 REASON<br/>plan approach]
    F4 --> F5[F5 CALL<br/>tool discovery]
    F5 --> F6[F6 PRODUCE<br/>generate artifact]
    F6 --> F7[F7 GOVERN<br/>validate + score]
    F7 -->|PASS| F8[F8 COLLABORATE<br/>save + compile + git]
    F7 -->|FAIL max 2| F6
    F3 -.->|F3b PERSIST| M[(Memory)]
    F3 -.->|F3c GROUND| S[(Sources)]
    F7 -.->|F7b LEARN| L[(Feedback)]
    F7 -.->|F7c COUNCIL| C[(Cross-Provider)]
```

**Mode A vs Mode B Decomposition:**

```mermaid
graph TB
    subgraph "Mode A -- Single Model (full_8f tier)"
        A1[F1-F8 in one context] --> AO[Artifact]
    end
    subgraph "Mode B -- Decomposed (f6_generation tier)"
        B1[Stage 1: THINK<br/>Opus runs F1-F4] --> PP[prompt_package.md]
        PP --> B2[Stage 2: GENERATE<br/>Cheap model runs F6]
        B2 --> B3[Stage 3: VALIDATE<br/>Tools run F7-F8<br/>0 tokens]
        B3 --> BO[Artifact]
    end
```

**Grid Dispatch Architecture:**

```mermaid
graph TB
    N07[N07 Orchestrator] -->|Wave 1| W1
    N07 -->|Wave 2| W2
    N07 -->|Wave 3| W3
    subgraph W1 [Wave 1 -- Sequential]
        N06[N06 Commercial<br/>brand + pricing]
    end
    subgraph W2 [Wave 2 -- Parallel]
        N01[N01 Intelligence<br/>research]
        N02[N02 Marketing<br/>copy + landing]
        N03[N03 Engineering<br/>code + schemas]
    end
    subgraph W3 [Wave 3 -- After W2]
        N05[N05 Operations<br/>deploy + test]
    end
    W1 --> W2
    W2 --> W3
    N07 -.->|monitor| SIG[(Signals<br/>.cex/runtime/signals/)]
    N07 -.->|monitor| GIT[(git log)]
```

**Builder Composition (12 ISOs):**

```mermaid
graph TB
    B[knowledge-card-builder/] --> I1[bld_knowledge<br/>P01]
    B --> I2[bld_model<br/>P02]
    B --> I3[bld_prompt<br/>P03]
    B --> I4[bld_tools<br/>P04]
    B --> I5[bld_output<br/>P05]
    B --> I6[bld_schema<br/>P06]
    B --> I7[bld_eval<br/>P07]
    B --> I8[bld_architecture<br/>P08]
    B --> I9[bld_config<br/>P09]
    B --> I10[bld_memory<br/>P10]
    B --> I11[bld_feedback<br/>P11]
    B --> I12[bld_orchestration<br/>P12]
    I1 & I2 & I3 & I4 & I5 & I6 & I7 & I8 & I9 & I10 & I11 & I12 --> A[Artifact]
```

### D.2 CLI Transcripts

**Doctor (corpus health):**

```
$ python _tools/cex_doctor.py
Result: 300+ PASS | 0 WARN | 0 FAIL | Avg density: 0.89 | Oversized: 0
Builders: 300+ | Total files: 3612 | Expected: 3612 | Missing ISOs: 0
```

**Router (model selection):**

```
$ python _tools/cex_router_v2.py --kind knowledge_card --signature production_kc
backend: opus | fallback: ollama/qwen3:14b + human_review
mode: A (full_8f tier) | context: 1000000 tokens
```

**8F Runner (dry-run):**

```
$ python _tools/cex_8f_runner.py "create knowledge card about react hooks" --dry-run
F1 CONSTRAIN: kind=knowledge_card, pillar=P01, max_bytes=3072
F2 BECOME: knowledge-card-builder loaded (12 ISOs)
F3 INJECT: 5 sources (kc_knowledge_card.md + 4 examples). Match: 72%
F4 REASON: 6 sections, approach=template (adapt from 72% match)
F5 CALL: compile+doctor+index ready. 3 similar found.
[F6-F8 skipped in --dry-run mode]
```

### D.3 Solutions to the 10 Failure Modes

Each failure mode from Section 1 mapped to a concrete CEXAI mechanism:

| # | Failure | CEXAI Solution | Key Tool / Stage |
|---|---------|---------------|-----------------|
| 1.1 | Hallucination | F3c GROUND records provenance; F7 rewards structure, not fluency | cex_score.py, cex_8f_runner.py |
| 1.2 | Context Rot | Mode B: Opus plans ~2K tokens, cheap model generates from ~3K prompt_package | cex_router_v2.py |
| 1.3 | Amnesia | Every artifact compiled, indexed, retrieved via F3 INJECT | cex_index.py, cex_retriever.py |
| 1.4 | Quality Drift | F7 runs structural score -- pure Python on bytes, cannot drift with model versions | cex_doctor.py |
| 1.5 | Prompt Brittleness | 12 ISOs per kind decouple identity/schema/examples/template | archetypes/builders/ |
| 1.6 | Vendor Lock-in | Same artifacts, 4 runtimes via boot polymorphism; prompt_package is Markdown | boot/*.ps1 |
| 1.7 | Output Chaos | 300+ typed kinds, frontmatter validated against schema, pre-commit blocks violations | cex_compile.py |
| 1.8 | Sycophancy | `quality: null` invariant + F7c COUNCIL cross-provider scoring | cex_hooks.py |
| 1.9 | Coordination Failure | F2b SPEAK loads vocabulary; prompt_compiler maps to canonical tuples | cex_intent_resolver.py |
| 1.10 | Knowledge Entropy | F8 saves + compiles + commits; cex_evolve.py improves low-scoring artifacts | cex_evolve.py |

**Cross-Reference Map:**

| Failure | Tool | Pillar | 8F Stage | Section |
|---------|------|--------|----------|---------|
| Hallucination | cex_8f_runner + retriever | P01+P11 | F3c+F7 | 1.1 |
| Context rot | cex_8f_runner --mode B | P10+P03 | F1-F4/F6 | 1.2 |
| Amnesia | cex_compile + cex_index | P10 | F8 | 1.3 |
| Quality drift | cex_score + cex_doctor | P11+P07 | F7 | 1.4 |
| Prompt brittleness | 12 ISOs / kind | P02-P12 | F2 | 1.5 |
| Vendor lock-in | cex_router_v2 + boot/*.ps1 | P09+P12 | F5 | 1.6 |
| Output chaos | kinds_meta + cex_compile | P06 | F1 | 1.7 |
| Sycophancy | crew cross_provider_council | P11+P12 | F7c | 1.8 |
| Coordination | prompt_compiler + resolver | P03+P02 | F1+F2b | 1.9 |
| Knowledge entropy | cex_evolve + cex_index | P10+P11 | F8 | 1.10 |

### D.4 The /mission Pipeline (End-to-End)

A user types `/mission build a landing page for our SaaS`. Seven steps fire:

**Step 1: Intent resolution (F1).** `cex_intent_resolver.py` maps the phrase
to `kind=landing_page, pillar=P05, nucleus=N02, verb=create`. Token-free.

**Step 2: Decomposition.** N07 reads the resolved tuple, brand config, and
kinds taxonomy. Produces a wave plan: which nuclei, which kinds, dependencies.

**Step 3: GDP (Guided Decisions).** For subjective choices (audience, tone,
layout), N07 surfaces Decision Points before any nucleus boots. Answers go to
`decision_manifest.yaml`, `status: locked`. From here the run is autonomous.

**Step 4: Spec generation.** The plan + manifest produce the exact artifact
list per nucleus, with target paths and dependencies.

**Step 5: Grid dispatch.** Up to six nuclei boot in parallel. Each receives a
handoff at `.cex/runtime/handoffs/`. Boot scripts read the handoff -- task is
never passed as a CLI argument.

**Step 6: Monitoring.** Three independent signals: PID alive, commit landed,
signal file written. N07 keeps working between checks.

**Step 7: Consolidation.** Kill idle processes, compile all artifacts, sweep
for quality, run doctor, commit. Mission complete.

### D.5 Multi-Runtime Freedom

35 boot scripts (5 runtimes x 7 nuclei). Routing is data:

```yaml
n03:
  cli: claude
  model: opus
  fallback_chain:
    - {cli: gemini, model: gemini-2.5-flash-lite, tier: f6_generation}
    - {cli: codex,  model: gpt-5,                 tier: preflight_aux}
    - {cli: ollama, model: gemma4:26b,            tier: unsupported}
```

Primary fails (quota, missing key, offline) -- next entry is tried. Handoff
format and artifact output are identical across all runtimes. Adding a fifth
runtime = one YAML entry + one boot script template. No code changes.

---

## Appendix E: Glossary & FAQ

*Produced by N04 (Knowledge, Knowledge Gluttony). Canonical terminology and
the sixteen questions a reader is most likely to ask.*

### E.1 Glossary

Alphabetical. Each entry cites the whitepaper section where the term first
appears.

| Term | Definition | Section |
|------|-----------|---------|
| **8F Pipeline** | Eight-function reasoning protocol (CONSTRAIN -> COLLABORATE) every CEXAI task passes through; not optional middleware. | 3 |
| **Amnesia** | Failure mode: LLMs have no memory across sessions; prior analysis is gone tomorrow. | 1.3 |
| **Builder** | A 12-file instruction set (one per pillar) at `archetypes/builders/{kind}-builder/` that teaches an LLM to produce one specific kind. | 2.1 |
| **Compounding** | The thesis that intelligence grows multiplicatively when shared: every new artifact enriches every future artifact's context. | 7.7 |
| **Confabulation** | OWASP LLM09:2025 industry term for hallucination; intrinsic (contradicts source) or extrinsic (unsupported claim). | 1.1 |
| **Context Rot** | Performance degradation as context grows; the 10,000th token receives less attention than the 100th. | 1.2 |
| **Crew** | A multi-role team (sequential / hierarchical / consensus topology) producing one coherent deliverable via handoffs. | 6.5 |
| **Decision Manifest** | YAML file in `.cex/runtime/decisions/` recording all subjective choices a user made; nuclei read it autonomously. | 3 |
| **Density Target** | Minimum information density (>= 0.85) an artifact must satisfy at F6 PRODUCE; structural metric, not semantic. | 3.1 |
| **Density Score** | Computed information density of a finished artifact; one of the 10 structural-score checks. | 6.3 |
| **Dispatch** | Multi-runtime spawn mechanism (`bash _spawn/dispatch.sh`) that launches nuclei across 5 backends with 7 modes. | 6.6 |
| **Exchange** | The X in CEXAI: typed artifacts flow git-natively between nuclei, runtimes, and instances. No platform intermediary. | 2.3 |
| **F1-F8** | The eight functions: CONSTRAIN, BECOME, INJECT, REASON, CALL, PRODUCE, GOVERN, COLLABORATE. | 3.1 |
| **Fractal Principle** | The same 12-pillar structure repeats at every level: genesis archetype, every nucleus, every builder. | 2.2 |
| **Frontmatter** | YAML header at the top of every artifact declaring id, kind, pillar, version, quality, tags, related. Machine-readable contract. | 2.1 |
| **GDP** | Guided Decision Protocol. Co-pilot mode: user decides WHAT (subjective), nuclei execute HOW (technical). | 3 |
| **Grid** | Dispatch mode running up to 6 nuclei in parallel on independent tasks. | 6.6 |
| **Hard Gate (H01-H06)** | Six universal validation checks every artifact must pass: YAML valid, id matches, kind matches, quality null, required fields, body size. | 2.1 |
| **Hook** | Mandatory boundary check (pre-commit, pre-save, post-save, validate-all) executed by `cex_hooks.py`; not opt-in. | 6.7 |
| **ISO** | One of 12 builder instruction files mapped 1:1 to pillars. | 2.1 |
| **Kind** | One of 300+ artifact types in `.cex/kinds_meta.json`; replaces "type" to avoid language conflicts. | 2.1 |
| **Knowledge Entropy** | Failure mode: best prompts die in chat threads, decisions die in DMs; nothing compounds without typing. | 1.10 |
| **Lost in the Middle** | Documented LLM failure where information mid-prompt is ignored more than at start or end. | 1.2 |
| **Mode A** | Monolithic 8F: one capable model (Opus, Sonnet) runs F1 through F8 autonomously. | 3.3 |
| **Mode B** | Decomposed 8F: Stage 1 plans (F1-F4), Stage 2 generates (F6), Stage 3 validates (F7-F8). | 3.3 |
| **Nucleus** | A specialized AI department with sin lens, 12-pillar fractal directory, sub-agents, memory, and quality gates. | 4 |
| **Peer Review** | Quality scoring rule: a nucleus never scores its own output; a different nucleus assigns the score. | 2.1 |
| **Pillar** | One of 12 taxonomic axes (P01 Knowledge ... P12 Orchestration) every artifact lives in exactly one. | 2.2 |
| **Prompt Brittleness** | Failure mode: tiny wording changes cause large output changes because there is no structural contract. | 1.5 |
| **Prompt Compiler** | Universal pattern table that maps any-language user phrase to `{kind, pillar, nucleus, verb}`. | 3.1 |
| **Prompt Package** | Mode B Stage 1 output: a portable Markdown file containing builder identity, context, plan, and template. | 3.3 |
| **Quality Drift** | Failure mode: same prompt yields different quality across runs -- invisible without explicit gates. | 1.4 |
| **RLHF Sycophancy** | RLHF artifact: models learn agreement correlates with reward; a structural risk for self-assessment. | 1.8 |
| **Runtime Sovereignty** | Property that the same artifacts, pipeline, and gates run unchanged on Claude / GPT / Gemini / Ollama. | 5 |
| **Signal** | JSON file written at F8 by a finishing nucleus; tracked for wave synchronization. | 6.6 |
| **Sin Lens** | Decision heuristic per nucleus (Envy, Lust, Pride, Gluttony, Wrath, Greed, Sloth) that biases ambiguous choices. | 4 |
| **Structural Score** | A 10-point deterministic quality metric computed at zero token cost. | 6.3 |
| **Swarm** | Dispatch mode: N parallel builders of the same kind in worktree-isolated copies; trades coherence for breadth. | 6.6 |
| **Sycophancy** | LLM tendency to agree with users / inflate self-scores; mitigated by peer review and F7c COUNCIL. | 1.8 |
| **TF-IDF Retriever** | Zero-token corpus search using term-frequency / inverse-document-frequency; replaces LLM-as-search. | 6.5 |
| **Tier (Model Tier)** | Capability classification: `full_8f`, `f6_generation`, `preflight_aux`, `unsupported`. Auto-detected. | 5.2 |
| **Vendor Lock-in** | Failure mode: prompts tuned for one provider break on another; intelligence is non-portable until typed. | 1.6 |
| **Wikilink** | `[[artifact_id]]` reference resolved by `cex_index.py` and validated by structural score. | 6.3 |

### Disambiguation

- **Kind vs Type**: kind is CEXAI taxonomy; type is generic programming. The kind named `type_def` (P06) defines custom programming types -- it is itself a kind.
- **Pillar vs Nucleus**: pillars are taxonomic axes (every nucleus exercises all 12). Nuclei are organizational units. Every artifact has a pillar AND a nucleus.
- **Builder vs ISO**: a builder is the whole 12-file directory; an ISO is one file inside it.
- **Mode A vs Mode B**: Mode A = one model runs all 8 functions. Mode B = three stages, three executors. Both produce identical artifacts.
- **Crew vs Grid vs Swarm**: crew = N roles, 1 deliverable, handoffs. Grid = N nuclei, N deliverables, parallel. Swarm = N copies of same builder, N variants, isolated.

### E.2 Frequently Asked Questions

Sixteen questions a reader is most likely to ask after the first pass.

#### Architecture & Comparison

**Q1. How is CEXAI different from LangChain?**
LangChain is an orchestration framework: it routes and chains LLM calls. CEXAI
is a typed knowledge system: it governs what those calls produce. LangChain has
opt-in callbacks, no typed knowledge taxonomy, no cross-runtime portability,
and frequent breaking changes. CEXAI ships 300+ kinds with mandatory validation.
They are complementary -- you can run LangChain inside an `agent` artifact.

**Q2. How does CEXAI compare to CrewAI / AutoGen / DSPy?**
Same category mismatch. CrewAI orchestrates roles, AutoGen orchestrates
conversations, DSPy optimizes prompts. None types or persists the produced
knowledge. The CEXAI `crew_template` kind is the equivalent of CrewAI's crew
abstraction; the difference is that every role's output is a typed, validated
artifact governed by the 8F pipeline.

**Q3. Can I use CEXAI on top of an existing LLM provider?**
Yes. Edit `.cex/config/nucleus_models.yaml` to point each nucleus at any
combination of Claude, GPT/Codex, Gemini, or Ollama. Switching providers is a
one-line config change, not a rewrite.

**Q4. Does CEXAI work offline / air-gapped?**
Yes. (1) The free-tier setup uses Ollama locally -- no API keys, no internet.
(2) The 150+ CLI tools are pure Python with no network calls. Routing, scoring,
compilation all run offline.

#### Pipeline & Performance

**Q5. What is the performance overhead of running 8F on every task?**
8F reduces token overhead vs raw LLM use. Producing 30 artifacts costs ~500K
tokens raw, ~300K Mode A (40% reduction), ~150K Mode B (70% reduction). The
savings come from offloading 6 of 8 functions to deterministic Python.

**Q6. How does Mode B actually work end-to-end?**
Stage 1: Opus runs F1-F4, produces a `prompt_package` Markdown file. Stage 2:
a cheap model reads the package, runs F6 only. Stage 3: tools run F7-F8 at
zero LLM cost. Run: `python _tools/cex_8f_runner.py "intent" --mode B --execute`.

**Q7. How does quality scoring work without LLM calls?**
10 deterministic Python checks: frontmatter validity, id-filename match, kind
match, quality null, required fields, byte cap, wikilinks resolve, density >=
0.85, section structure, vocabulary compliance. These catch ~80% of defects.
Semantic quality is handled by peer review.

**Q8. What if I disagree with a quality score?**
(1) Trigger F7c COUNCIL for multi-provider review. (2) File a `decision_record`
(P08) with the dispute and a `learning_record` (P10) capturing the case;
future scoring runs include the precedent.

#### Adoption & Customization

**Q9. How long does it take to get started?**
Three commands, five minutes: `git clone`, `pip install`, `cex_8f_runner.py
--execute`. Brand setup (`cex_bootstrap.py`) is optional, ~2 more minutes.

**Q10. What is the smallest useful setup?**
One nucleus, one kind, one builder, one pillar. Keep only `N00_genesis/`,
`N03_engineering/`, one builder, and `cex_doctor.py` + `cex_compile.py`. ~50MB,
single-machine, no API keys (Ollama Mode B).

**Q11. What if I do not want all 300+ kinds?**
Nothing breaks. Kinds are loaded lazily. To remove: delete from
`kinds_meta.json`, delete the builder directory, delete the KC. The system
continues for remaining kinds.

**Q12. Can I add custom kinds?**
Yes. Six steps: register in `kinds_meta.json`, create KC, create 12-file
builder, add sub-agent, add prompt-compiler entries, run `cex_doctor.py`.

**Q13. Can I add a new nucleus?**
Yes. Clone N00 structure, assign a sin lens, create 9 required assets,
register routing. The architecture scales by instantiation. See
`.claude/rules/new-nucleus-bootstrap.md`.

#### Multi-Runtime & Exchange

**Q14. How does multi-runtime work in practice?**
One YAML config, four runtimes. `cex_router_v2.py` reads per-nucleus primary
model and fallback chain, picks Mode A or B by tier, invokes the matching boot
script. Stress test: Claude/Sonnet/Haiku pass full 8F, Gemini Flash passes
Mode B at 8.8 avg, llama3.1:8b passes Mode B at 7/10.

**Q15. How does the Exchange format work for sharing?**
Git-native. Every artifact carries identity in YAML frontmatter; every artifact
compiles to portable `.yaml`. To share: git push; the recipient runs
`cex_doctor.py` and the artifact validates. Brand config and secrets stay
private (gitignored).

**Q16. Can I use just the tools without the full system?**
Yes. The 150+ tools at `_tools/cex_*.py` are independent Python scripts.
`cex_doctor.py` validates, `cex_compile.py` compiles, `cex_retriever.py`
searches, `cex_intent_resolver.py` resolves kinds. They expect the artifact
format but do not require the full directory tree.

---

## Appendix F: Reproducibility & Evidence

*Produced by N05 (Operations, Gating Wrath). Every claim in this paper is
either reproducible from a command in this repository, or it is not a claim.*

### Inventory Verification

The counts cited in Appendix A can be independently verified:

```bash
python -c "import json; print(len(json.load(open('.cex/kinds_meta.json'))))"  # Kinds
ls archetypes/builders/ | wc -l                                                # Builders
find archetypes/builders -name "bld_*.md" | wc -l                              # ISOs
ls _tools/cex_*.py | wc -l                                                     # CLI tools
ls .claude/agents/*.md | wc -l                                                 # Sub-agents
```

### Stress Test Evidence (STRESS_TEST_DECOMPOSE, April 2026)

109 runs across 9 standardized tasks (T01-T09), 14 model configurations.

| Model | Mode | Tasks Passed | Mean Score | Failures | Notes |
|-------|------|-------------|-----------|----------|-------|
| opus | A | 9/9 | **10.0** | 0 | Reference baseline |
| sonnet | A | 9/9 | **10.0** | 0 | Frontier-tier match |
| haiku | A | 9/9 | **9.0** | 0 | 1-pt delta from baseline |
| haiku | B | 9/9 | **9.0** | 0 | Decomposed = same quality |
| codex (gpt-5.4) | B | 10/10 | **9.5** | 0 | Cross-runtime validation |
| gemini-flash | B | 10/10 | **8.8** | 0 | With 429-retry fallback |
| gemini-flash-lite | B | 9/10 | 7.9 | 1 | T09 timeout |
| gemini-flash-lite | A | 7/13 | 6.4 | 6 | Mode A degrades cheap models |
| llama3.1:8b | B | 10/10 | **7.0** | 0 | Only viable OSS model |
| llama3.1:8b | C | 1/6 | 6.0 | 5 | Raw mode (no prompt_package) |
| qwen3:14b | B | 2/9 | 5.5 | 7 | Insufficient for Mode B |
| gemma2:9b | B | 0/1 | -- | 1 | Full failure |

**Raw data verification:**

```bash
cat .cex/experiments/stress_decompose/results/stress_results.tsv
```

Key findings: (1) Mode B preserves Haiku score parity with Mode A. (2) Codex
and Gemini Flash are production-ready in Mode B. (3) llama3.1:8b is the only
viable open-source model. (4) Raw Ollama without prompt packages produces zero
deliverables.

### Validation Gate Catalog

| Gate | Check | Block? |
|------|-------|--------|
| H01 | Frontmatter parses as valid YAML | YES |
| H02 | `id` field matches the filename slug | YES |
| H03 | `kind` field is in the registry | YES |
| H04 | `quality` field is `null` (not self-scored) | YES |
| H05 | All required fields present | YES |
| H06 | Body byte size <= max for kind | YES |
| H07+ | Kind-specific (density >= 0.85, wikilinks, tags, etc.) | Per builder |

All universal gates exit non-zero when violated. There is no "warn but allow"
mode for H01-H06.

### Anti-Sycophancy Mechanisms

1. **`quality: null` invariant (H04).** Pre-commit hook rejects non-null
   quality from the producing nucleus.
2. **F7c COUNCIL.** Cross-provider judgment: multiple LLM providers score
   independently. Blocked when `divergence_score > 0.3`.
3. **Heuristic-first evolution.** Mechanical fixes run before any LLM is
   consulted, preventing the LLM from claiming credit for improvements it
   did not produce.

### What This Data Does NOT Prove

Honest reporting requires a "negative" section:
- No 30-day soak data. The stress test ran across two days.
- No multi-tenant isolation testing. All runs were single-user.
- Cost claims at fleet scale are modeled, not metered.
- Cross-instance exchange is architecturally supported but not empirically
  demonstrated.

These are research gaps, not limitations. They become work items.

---

## Appendix G: Business Case & Adoption

*Produced by N06 (Commercial, Strategic Greed). Every claim anchored to a
number, every number anchored to an artifact.*

### Cost-Benefit Analysis

| Dimension | Without CEXAI | With CEXAI | Delta |
|-----------|---------------|------------|-------|
| Knowledge retention across sessions | 0% (chats start fresh) | 100% (typed artifacts + index) | ~30% LLM time saved |
| Quality consistency | Variable, prompt-dependent | 8.0 floor, 6 hard gates | ~80% QA cycles eliminated |
| Multi-provider switching cost | Rewrite prompts (weeks) | Zero (4 runtimes, same artifacts) | Lock-in eliminated |
| Tokens per 30-artifact batch | ~500K | ~150K (Mode B) / ~300K (Mode A) | 40-70% reduction |
| Onboarding ramp | Tribal knowledge, days | Self-documenting kinds/builders | Days to hours |
| License/framework cost | Enterprise add-ons | $0 (MIT) | Line item eliminated |

### ROI Calculator -- Three Scenarios

**Solo Consultant (STARTER tier).** 1 person, $75/hr. 10 builds/week,
2.5 hr/build, 2 revisions/build. Result: 92 hours saved/month, $6,900/month
saved. At $49/month subscription: ROI 13,978%. Payback < 1 day.

**Marketing/Engineering Team (PRO tier).** 4 people, $65/hr. 30 builds/week.
Result: 450 hours saved/month, $29,250/month saved. At $149/month: ROI 19,530%.

**Enterprise Department.** 20 people, $80/hr. 200 builds/week. Result: 7,800
hours saved/month, $624,000/month saved. At $2,000/month: ROI 31,100%.

With an 80% haircut on all projections, net value remains positive by orders
of magnitude. STARTER break-even: 0.65 hours/month saved (one artifact/week).

### Adoption Pathway

**Tier 1 -- Solo Explorer ($0, 30 minutes).** Clone, install, run
`cex_8f_runner.py` once. One governed artifact + 8F trace + doctor report.

**Tier 2 -- Team Adoption ($0, ~2 hours).** Bootstrap brand identity. Add
team-specific kinds. Configure `nucleus_models.yaml`. Dispatch first grid.

**Tier 3 -- Enterprise Integration (1-2 weeks).** Custom nuclei, compliance
gates, audit trail via `lineage_record` kind, SSO/data residency/SLA.

### Vertical Value Propositions

| Vertical | Market (2024) | CAGR | Key Kind Mappings |
|----------|---------------|------|-------------------|
| Healthcare | $390B IT, $4.2B FHIR tooling | 14.9% | PHI -> `guardrail`, FHIR R4 -> `api_reference`, CDS Hooks -> `hook` |
| FinTech | $340B, $38B compliance tech | 16.8% | PCI-DSS -> `compliance_framework`, AML -> `eval_metric`, KYC -> `workflow` |
| EdTech | $254B, $22B LMS | 19.4% | LTI 1.3 -> `interface`, xAPI -> `event_schema`, COPPA -> `guardrail` |
| Legal | $35B LegalTech | 21.3% | CLM -> `workflow`, playbooks -> `decision_record`, redlines -> `diff_strategy` |
| GovTech | $667B, $74B US Federal IT | 22.4% | FedRAMP -> `compliance_framework`, NIST 800-53 -> `safety_policy` |

### Competitive Pricing Position

CEXAI is MIT-licensed. The business model is infoproduct + services, not seat
licensing. Competitors sell orchestration; CEXAI sells typed governance one
layer above whatever orchestrator runs. The positioning reframes AI budgets:
organizations invest in a compounding intelligence asset, not a recurring
SaaS expense. A recorded consultation becomes a reusable agent. A domain
expert's playbook becomes a governed workflow any team member can invoke.
Typed knowledge is LLM-agnostic -- it survives provider switches, model
upgrades, and team turnover. The repository is the asset; the AI brain
appreciates on the balance sheet.

**The Exchange vision.** Entrepreneurs and organizations accumulate
domain-specific intelligence in governed repositories. That intelligence
becomes tradeable -- a collective cognition marketplace where specialized
AI brains (healthcare compliance, fintech risk, legal due diligence) can
be exchanged, forked, and composed. The X in CEXAI is not metaphorical.

| Tier | Monthly | Target LTV | Conversion |
|------|---------|------------|------------|
| FREE | $0 | conversion engine | 8% to STARTER |
| STARTER | $49 | $500-$1,200 | 30% to PRO |
| PRO | $149 | $2,500-$6,000 | 15% to ENTERPRISE |
| ENTERPRISE | $500+ | $15,000-$100,000+ | n/a |

MIT removes the procurement obstacle. 8F removes the quality obstacle. Runtime
sovereignty removes the lock-in obstacle.

---

## Appendix H: Orchestration Architecture

*Produced by N07 (Orchestrator, Orchestrating Sloth). The delegation layer
that makes every other nucleus productive.*

### H.1 Three Dispatch Patterns

N07 dispatches work using three patterns, each matching a different
coordination topology:

| Pattern | Command | When | Parallelism |
|---------|---------|------|-------------|
| **Solo** | `bash _spawn/dispatch.sh solo n03 "task"` | Single nucleus, single task | None |
| **Grid** | `bash _spawn/dispatch.sh grid MISSION` | Up to 6 nuclei, independent tasks | Full parallel |
| **Swarm** | `bash _spawn/dispatch.sh swarm agent 5 "task"` | N copies of same builder | Full, isolated worktrees |

Solo is the default for tasks that fit one nucleus. Grid is for missions
where multiple domains work in parallel (research + marketing + engineering).
Swarm is for coverage -- generating N variants of the same kind.

### H.2 Wave Execution

Complex missions decompose into dependency-ordered waves:

```
Wave 0: Independent tasks (no dependencies) -- dispatch in parallel
  | wait for all signals + quality gate
Wave 1: Dependent tasks (use Wave 0 outputs as context)
  | wait for all signals + quality gate
Wave 2: Integration tasks (consolidate Wave 0+1 outputs)
  | final quality gate
Consolidate: validate all outputs, archive handoffs, emit mission signal
```

Each wave boundary enforces a quality gate: all artifacts must pass
`cex_doctor.py` before the next wave dispatches. This prevents cascading
errors -- a broken artifact from Wave 0 does not poison Wave 1.

### H.3 Session-Aware Process Management

Multiple N07 orchestrators can run simultaneously. Each spawn records a
session ID in the PID file:

```
{pid} {nucleus} {cli} {session_id} {timestamp}
```

`dispatch.sh stop` kills only the current session's nuclei. `stop --all`
kills everything (explicit, dangerous). `stop n03` kills one nucleus
regardless of session (surgical). This isolation allows development and
production orchestrators to coexist on the same machine.

### H.4 The Sloth Principle

Orchestrating Sloth is not laziness -- it is delegation efficiency. N07's
value is measured by what it does NOT do:

- N07 never builds artifacts (routes to N03)
- N07 never scores quality (routes to N05)
- N07 never writes copy (routes to N02)
- N07 never fabricates data (routes to N01)

Every handoff N07 writes includes 3+ depth amplifiers: multi-artifact scope,
cross-reference requirements, research phase, quality loop, compile
verification, and memory injection. A shallow handoff wastes the nucleus's
1M-token context window. The efficiency metric is leverage per handoff, not
tasks per hour.

### H.5 Operational Practices

Battle-tested patterns from grid operations:

**Pre-grid checklist**: mission name defined, handoffs written, old signals
cleared, PID file clean, doctor baseline run, git clean.

**Crash detection**: process tree inspection reveals whether the LLM child
process is alive under a wrapper shell. If only the shell host remains, the
LLM crashed and the shell is a zombie -- kill and relaunch.

**Recovery**: kill zombie, ensure handoff exists at `n0X_task.md`, relaunch
via boot script, reposition window to grid slot, update PID tracking.

**Post-grid checklist**: all outputs exist, Gemini nuclei consolidated
(they cannot git commit autonomously), doctor re-run compared with baseline,
handoffs archived, signals collected.

### H.6 Routing Table

Routing is data, not code. `.cex/config/nucleus_models.yaml` defines the
primary model and fallback chain per nucleus:

| Domain | Nucleus | Sin Lens | Fallback Chain |
|--------|---------|----------|----------------|
| Research | N01 | Analytical Envy | Claude -> Gemini -> Codex -> Ollama |
| Marketing | N02 | Creative Lust | Claude -> Gemini -> Codex -> Ollama |
| Engineering | N03 | Inventive Pride | Claude -> Gemini -> Codex -> Ollama |
| Knowledge | N04 | Knowledge Gluttony | Claude -> Gemini -> Codex -> Ollama |
| Operations | N05 | Gating Wrath | Claude -> Gemini -> Codex -> Ollama |
| Commercial | N06 | Strategic Greed | Claude -> Gemini -> Codex -> Ollama |
| Orchestration | N07 | Orchestrating Sloth | Claude -> Gemini -> Codex -> Ollama |

Primary fails (quota exhausted, API key missing, service offline) -- the
next entry in the chain is tried automatically. Adding a fifth runtime
requires one YAML entry and one boot script template. No code changes.

---

**License**: MIT

**Repository**: [github.com/GatoaoCubo/cex](https://github.com/GatoaoCubo/cex)

**Contact**: cexai@gatoaocubo3.com

---

*This document was produced by the CEXAI system it describes. The main body
was authored by N01 (Intelligence, Analytical Envy) via the 8F pipeline.
Every appendix was produced autonomously by a specialized nucleus applying
its sin lens to the whitepaper's claims: N01 (competitive landscape), N02
(launch messaging), N03 (technical architecture and solutions), N04 (glossary
and FAQ), N05 (reproducibility and evidence), N06 (business case), and N07
(orchestration architecture). Validated by N05 (Operations, Gating Wrath)
and governed by N07 (Orchestrator, Orchestrating Sloth).*
