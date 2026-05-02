---
id: thinking_in_cexai
kind: knowledge_card
pillar: P01
nucleus: N02
title: "Thinking in CEXAI"
quality: null
density_score: null
created: "2026-05-02"
sin_lens: creative_lust
tags: [mental_model, narrative, onboarding, oss, thinking_in_x]
related:
  - mental_model_cex_architecture
  - doc_executive_summary
  - p01_kc_cex_as_digital_asset
  - vocabulary_cex_rosetta
  - spec_cexai_rebrand
---

# Thinking in CEXAI

> For the senior architect who has wired one too many graphs, declared one too many `Tool(name='...')`, and is quietly tired of the YAML soup that holds modern AI systems together.

CEXAI is not another framework. It is a **vocabulary** for everything an LLM can produce, and a **grammar** for how that production is governed.

The unit of CEXAI is not the agent. The unit is the **typed artifact** -- a `.md` file with frontmatter, lineage, a quality score, and a coordinate in a 12-pillar fractal. Once every output of every LLM session in your team is a typed artifact, knowledge **compounds**, quality **gates itself**, and the provider **commoditizes** (the artifact survives the model that produced it).

That is the shift.

## The shift

> "From assembly to C." DSPy nailed the metaphor for prompts ([DSPy](https://dspy.ai/)). CEXAI extends it from prompts to *every* output of a team: **from prose to types.**

You have been thinking of LLM work as **scripts**: chain a prompt, call a tool, parse a response, log a trace. CEXAI asks you to think in **artifacts**: a research session is a `knowledge_card`. A pricing decision is a `content_monetization`. A pipeline is a `workflow`. A safety rule is a `guardrail`. Every one carries `id`, `kind`, `pillar`, `quality`, `nucleus`, `version`.

SQL turned ad-hoc data wrangling into queryable tables. CEXAI does the same for LLM work. The artifacts are not documentation **about** the work -- they **are** the work.

## The 4 dimensions of every CEXAI artifact

Every CEXAI artifact lives at the intersection of four orthogonal axes. Pick the right value on each, and the system writes the rest.

| Axis | Answers | Example |
|---|---|---|
| **8F protocol** (8 stages) | *How was this thought through?* | `F6 PRODUCE`, `F7 GOVERN` |
| **12 pillars** (taxonomy) | *Where does it live?* | `P01 Knowledge`, `P05 Output`, `P12 Orchestration` |
| **301 kinds** (atomic types) | *What kind of thing is it?* | `knowledge_card`, `landing_page`, `crew_template` |
| **8 nuclei** (sin-lens agents) | *Who produced it, with what bias?* | `N02 Marketing` (Creative Lust); `N05 Operations` (Gating Wrath) |

The axes are independent. The same `landing_page` in `P05 Output` is measurably different when produced by N02 (Creative Lust) versus N03 (Inventive Pride). Both pass through the same 8F protocol.

This is what makes the system **composable**. Instead of inheriting an agent class and hoping it fits, you pick coordinates.

## Nuclei as personalities

Each nucleus is an autonomous agent with a **sin lens** -- a built-in optimization bias that decides what it cares about when the task is ambiguous. The lens is the difference between three completely different artifacts from the same input.

Worked example -- the prompt is identical: *"make pricing tiers for my SaaS."*

| Nucleus | Sin lens | What you get |
|---|---|---|
| **N06 Commercial** (Strategic Greed) | Maximize every margin | 3-tier table, annual discounts, expansion play, churn-prevention hooks, modeled margins |
| **N02 Marketing** (Creative Lust) | Make the offer irresistible | Landing section: seductive tier names, FOMO copy, social-proof slots, value-anchored CTAs |
| **N05 Operations** (Gating Wrath) | Prevent disasters | `guardrail` for tier validation, `content_filter` against free-tier abuse, `quality_gate` blocking unauthorized changes |

Three nuclei, same input, three artifacts that **compose** into one launch. The seven deadly sins are not aesthetic -- they are alignment vectors that prevent the homogenized "helpful assistant" output of every other framework.

## The 8F pipeline as universal grammar

Most frameworks treat their pipeline as a **build script** -- run it on `/build`, ignore it otherwise. CEXAI treats 8F as the **grammar of every LLM thought.** Research is 8F. Writing is 8F. Deploying is 8F. Even orchestration is 8F.

Borrowing LangGraph's "thinking in graphs" framing and turning the dial ([LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)): the 8 functions are not 8 nodes you wire. They are **8 lenses you cannot skip.**

```
F1 CONSTRAIN     resolve {kind, pillar, nucleus, verb}
F2 BECOME        load the right builder + sin lens
F3 INJECT        retrieve, ground, persist context
F4 REASON        plan: sections, density, template
F5 CALL          tools: compile, retrieve, validate, sub-agent
F6 PRODUCE       generate (frontmatter + body, density >= 0.85)
F7 GOVERN        score (H01-H06 hard gates + 5D + optional cross-provider council)
F8 COLLABORATE   save, compile, commit, signal -- intelligence becomes asset
```

Every artifact carries a stamp -- often the frontmatter `8f:` field -- that says *which stage produced or governs me*. That stamp is what makes the corpus searchable as a system, not a pile of files.

## The exchange (the X in CEXAI)

The "X" stands for **Exchange**, not Engine. The choice was deliberate: an engine is monolithic; an exchange is composable. Three consequences:

1. **Composition over monolith.** Export a `crew_template` from your repo, import it into mine, and it runs -- every artifact carries its own type, pillar, and provenance. No central runtime to install.
2. **Sovereignty over SaaS lock-in.** CEXAI runs on Claude *or* GPT *or* Gemini *or* Ollama. Artifacts survive any of them. Switch providers with one YAML edit (`.cex/config/nucleus_models.yaml`); the corpus does not change.
3. **Self-assimilating over manual docs.** Every conversation, every dispatch, every `/consolidate` writes typed artifacts. The corpus appreciates with every commit, the way a balance sheet appreciates with every transaction. Knowledge becomes capital.

## When this thinking pays off

1. **You produce many artifacts of similar kind across many sessions.** 50 typed `prompt_template` artifacts with quality scores beat 50 ad-hoc `.txt` files. You can grep, score, version, and reuse.
2. **You deploy the same agent to multiple LLM providers.** Claude this quarter, Ollama next quarter -- the 4-runtime substrate means one YAML edit, not 50 prompts. Artifacts are provider-agnostic.
3. **You need governance you can audit.** Every artifact has `quality:`, `nucleus:`, `lineage_record`, and an optional cross-provider council score. When compliance asks "who built this prompt and how was it validated?", the answer is one `git blame` away.

## When this thinking is overkill

Honest disclosure -- non-negotiable for the senior architect's trust:

- **One prompt, one LLM call, one response.** If your task is "summarize this email," call the API. The typing overhead is wasted on a one-shot.
- **One-shot scripts and notebooks.** Jupyter exploration does not need a `kind` and a `pillar`. CEXAI shines on **production knowledge work**, not on prototyping.
- **Solo hobby project with no need to compound.** If the artifacts will never be referenced by another agent, session, or teammate, the typing tax has not earned back its cost.

The honest line: **CEXAI is for teams (or solo builders aiming at team scale) where every conversation should make the next one cheaper, smarter, and more governed.** Otherwise, use the right-sized tool. We will be here when it becomes your situation.

---

- [Concepts](concepts.md) -- the 4 dimensions in technical detail
- [Comparison](comparison.md) -- how CEXAI compares to frameworks you already know
- [Use Cases](use-cases.md) -- what people build with this mental model
- [Executive Summary](EXECUTIVE_SUMMARY.md) -- the 60-second version
