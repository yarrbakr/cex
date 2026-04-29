---
id: kc_ep09_multi_runtime
kind: knowledge_card
pillar: P01
nucleus: n04
title: "Runtime Sovereignty -- 4 Providers, Zero Lock-in"
version: 1.0.0
created: "2026-04-29"
updated: "2026-04-29"
author: knowledge-card-builder
domain: runtime_sovereignty
course: cexai_video_series
quality: null
tags: [knowledge_card, video_series, companion, cexai, multi_runtime, sovereignty, vendor_lock_in, mode_a, mode_b]
tldr: "CEXAI runs identical pipelines on Claude, GPT/Codex, Gemini, and Ollama. The artifacts are the brain; providers are the fuel. Switching runtimes is one YAML line. Mode A (full reasoning) vs Mode B (decomposed, cheap models) gives a 3-5x cost lever."
when_to_use: "After watching Ep09 -- to reference the 4 runtimes, Mode A vs Mode B cost math, and the YAML config anatomy."
keywords: [runtime sovereignty, multi-runtime, claude, gemini, ollama, codex, mode a, mode b, nucleus_models yaml, vendor lock-in, provider switch]
long_tails:
  - how does cexai work across multiple llm providers
  - what is the difference between mode a and mode b in cexai
  - how to switch llm provider in cexai with yaml
axioms:
  - "ALWAYS store the brain in git (artifacts), not in any provider's session memory -- migration cost = zero."
  - "NEVER hardcode a model name in a boot script; edit nucleus_models.yaml to change routing."
linked_artifacts:
  primary: null
  related: [ep09_driver_multi_runtime, kc_ep06_cli_tools, kc_ep02_8f_pipeline, kc_ep10_build_jarvis]
density_score: null
data_source: "docs/WHITEPAPER.md Section 5 (lines 453-501) + Appendix F"
related:
  - kc_ep06_cli_tools
  - kc_ep02_8f_pipeline
  - kc_ep10_build_jarvis
  - p01_kc_8f_pipeline
  - kc_ep01_what_is_cexai
---

# Runtime Sovereignty -- 4 Providers, Zero Lock-in

## Quick Reference

```yaml
topic: Multi-runtime architecture and sovereignty principle
scope: 4 runtimes, Mode A vs Mode B, nucleus_models.yaml config, budget profiles, migration cost
owner: n04 (Knowledge)
criticality: high
episode: Ep09 -- Runtime Sovereignty
```

## The Sovereignty Principle

> **Artifacts are the brain. Providers are the fuel.**

The brain lives in git (typed, governed, versioned). Any provider can burn the fuel. Switch providers by changing one YAML line -- no code changes, no prompt rewrites, no structural modifications.

**Migration cost = zero.** Because knowledge is in git, not in the provider.

## The 4 Runtimes

| Runtime | Provider | Best For | Auth |
|---------|----------|----------|------|
| **Claude** (Anthropic) | Anthropic API | High-quality reasoning, long context, tool use | API key or Anthropic Max |
| **GPT / Codex** (OpenAI) | OpenAI API | Code generation, broad capability | OpenAI API key |
| **Gemini** (Google) | Google AI API | Large context window, free tier available | Google API key |
| **Ollama** (local) | Local machine | Free, private, offline, no API key | None (local) |

All 4 runtimes share the same: builder ISOs, knowledge cards, quality gates, and 8F pipeline. The prompt_package format is runtime-agnostic -- any model that can read Markdown can execute it.

## Mode A vs Mode B

| Mode | Pipeline | Who Runs It | Cost | Best For |
|------|----------|-------------|------|----------|
| **Mode A** | Full F1-F8, single model | Opus, Sonnet (full_8f tier) | ~8K-15K tokens/artifact | High-quality single artifacts |
| **Mode B** | Stage 1 THINK (Opus) + Stage 2 GENERATE (cheap) + Stage 3 VALIDATE (tools) | Mixed: capable + cheap + tools | ~5K tokens/artifact (3-5x cheaper) | Batch operations, cost-sensitive |

**Mode B breakdown:**

```
Stage 1: THINK    ~2K tokens  -- Opus plans: F1-F4, writes prompt_package
Stage 2: GENERATE ~3K tokens  -- Haiku/Flash executes: F6 only
Stage 3: VALIDATE  0 tokens   -- Tools enforce: F7-F8 (doctor + compile)
```

Auto-detection: `cex_router_v2.py` reads the model tier and selects mode. `--mode auto` resolves Mode B for Haiku/Flash automatically.

## Model Tiers

| Tier | Models | Pipeline Mode | Capabilities |
|------|--------|---------------|-------------|
| `full_8f` | Opus, Sonnet | Mode A | F1-F8 autonomous |
| `f6_generation` | Gemini Flash, GPT | Mode B | F6 only (needs prompt_package) |
| `preflight_aux` | Gemini Pro, Codex | N/A | Read-only: web fetch, code scan |
| `unsupported` | Raw Ollama (untrained) | N/A | Blocked -- zero deliverables in stress test |

## nucleus_models.yaml Config Anatomy

```yaml
n03:
  model: claude-opus-4-6        # primary model
  context: 200000               # context window
  fallback_chain:               # ordered fallback on failure/quota
    - claude
    - gemini
    - codex
    - ollama
```

To switch N03 from Claude to Gemini: change `model: claude-opus-4-6` to `model: gemini-2.5-pro`. One line. The builder ISOs, knowledge cards, quality gates, and 8F pipeline remain identical.

**Per-nucleus routing:** each of the 7 nuclei has its own entry. High-reasoning nuclei (N01, N03) can use Opus; generation-heavy nuclei (N04) can use Haiku. Budget is configurable per task, not globally.

## Budget Profiles

| Profile | Configuration | Cost | Quality |
|---------|---------------|------|---------|
| **Free** | Ollama everywhere, no API keys | $0 | Mode B with prompt packages; llama3.1:8b passes (7/10 structural score) |
| **Mixed** | Claude/Gemini for reasoning, Ollama for generation | Low | Best cost/quality tradeoff |
| **Premium** | Opus across all nuclei, Gemini Pro for preflight | High | Maximum quality (10/10 structural score in stress test) |

## Stress Test Data (April 2026)

| Model | Mode | Structural Score | Tasks Passed |
|-------|------|-----------------|-------------|
| Claude Opus (Mode A) | A | 10/10 | 9/9 |
| Claude Haiku (Mode B) | B | 9/10 | 9/9 |
| Gemini Flash-lite (Mode B) | B | 7.9/10 | 6/9 |
| llama3.1:8b (Mode B) | B | 7/10 | 9/9 |
| qwen3:14b, gemma2:9b (raw) | -- | 0/10 | 0/9 |

**Key finding**: Mode B with a capable cheap model is production-viable. Raw Ollama without prompt packages is blocked.

## Why It Works

Runtime-agnostic artifacts are possible because CEXAI separates:

1. **Reasoning** (F4) -- done by the capable model once, encoded in prompt_package
2. **Generation** (F6) -- done by any model that follows Markdown instructions
3. **Validation** (F7-F8) -- done by deterministic Python tools, zero tokens

The expensive intelligence is used once. The cheap generation is parallelizable.

## Key Terms

| Term | Meaning |
|------|---------|
| runtime sovereignty | the system runs on any provider; knowledge is not locked to any model or vendor |
| Mode A | monolithic pipeline: single capable model runs F1-F8 |
| Mode B | decomposed pipeline: THINK (capable) + GENERATE (cheap) + VALIDATE (tools) |
| prompt_package | artifact bridging Stage 1 THINK to Stage 2 GENERATE; carries the reasoning plan |
| fallback_chain | ordered list of providers to try when primary is unavailable or over quota |
| nucleus_models.yaml | single config file controlling model, tier, and fallback per nucleus |

## Further Reading

| Artifact | Why |
|----------|-----|
| [[ep09_driver_multi_runtime]] | Full Ep09 roteiro with live YAML config demo |
| [[kc_ep06_cli_tools]] | How the zero-token toolchain enables Stage 3 VALIDATE |
| [[kc_ep02_8f_pipeline]] | Mode A vs Mode B explained in the pipeline context |
| [[kc_ep10_build_jarvis]] | How to apply multi-runtime in your first JARVIS build |

Repo: https://github.com/GatoaoCubo/cex

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[kc_ep06_cli_tools]] | related | 0.48 |
| [[kc_ep02_8f_pipeline]] | upstream | 0.45 |
| [[kc_ep10_build_jarvis]] | downstream | 0.40 |
| [[p01_kc_8f_pipeline]] | related | 0.35 |
| [[kc_ep01_what_is_cexai]] | sibling | 0.30 |
