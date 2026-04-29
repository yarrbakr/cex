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

Artifacts are the brain. Providers are the fuel. The brain lives in git; any provider can burn the fuel. Switch providers with one YAML line -- no code changes, no prompt rewrites. Migration cost = zero because knowledge is in git, not in the provider.

## The 4 Runtimes

| Runtime | Provider | Best For | Auth |
|---------|----------|----------|------|
| **Claude** (Anthropic) | Anthropic API | High-quality reasoning, long context, tool use | API key / Anthropic Max |
| **GPT / Codex** (OpenAI) | OpenAI API | Code generation, broad capability | OpenAI API key |
| **Gemini** (Google) | Google AI API | Large context window, free tier available | Google API key |
| **Ollama** (local) | Local machine | Free, private, offline, no API key | None |

All 4 share the same builder ISOs, knowledge cards, quality gates, and 8F pipeline. prompt_package is runtime-agnostic -- any model that reads Markdown can execute it.

## Mode A vs Mode B

| Mode | Pipeline | Cost/artifact | Best For |
|------|----------|--------------|----------|
| **Mode A** | Full F1-F8, single capable model | ~8-15K tokens | High-quality single artifacts |
| **Mode B** | THINK (Opus, F1-F4) + GENERATE (cheap, F6) + VALIDATE (tools, 0 tokens) | ~5K tokens | Batch, cost-sensitive |

Auto-detection: `cex_router_v2.py` reads model tier; `--mode auto` resolves Mode B for Haiku/Flash.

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

To switch N03 from Claude to Gemini: change one line. Builder ISOs, KCs, quality gates, and 8F pipeline remain identical. Each of the 7 nuclei has its own entry -- N01/N03 can use Opus, N04 can use Haiku. Budget is per-nucleus, not global.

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

Mode B with a capable cheap model is production-viable. Raw Ollama without prompt packages is blocked.

## Why It Works

CEXAI separates: **Reasoning** (F4, capable model once -> prompt_package) | **Generation** (F6, any Markdown-capable model) | **Validation** (F7-F8, deterministic tools, 0 tokens). The expensive intelligence is used once. The cheap generation is parallelizable.

## Key Terms

| Term | Meaning |
|------|---------|
| runtime sovereignty | runs on any provider; knowledge never locked to a vendor |
| Mode A | monolithic: single capable model runs F1-F8 |
| Mode B | decomposed: THINK (capable) + GENERATE (cheap) + VALIDATE (tools) |
| prompt_package | artifact bridging Stage 1->Stage 2; carries the reasoning plan |
| fallback_chain | ordered providers tried when primary is unavailable or over quota |
| nucleus_models.yaml | config file: model + tier + fallback per nucleus |

## Further Reading

| Artifact | Why |
|----------|-----|
| [[ep09_driver_multi_runtime]] | Ep09 roteiro with live YAML config demo |
| [[kc_ep06_cli_tools]] | Zero-token toolchain enables Stage 3 VALIDATE |
| [[kc_ep02_8f_pipeline]] | Mode A vs Mode B in the pipeline context |
| [[kc_ep10_build_jarvis]] | Apply multi-runtime in your first JARVIS build |

Repo: https://github.com/GatoaoCubo/cex

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[kc_ep06_cli_tools]] | related | 0.48 |
| [[kc_ep02_8f_pipeline]] | upstream | 0.45 |
| [[kc_ep10_build_jarvis]] | downstream | 0.40 |
| [[p01_kc_8f_pipeline]] | related | 0.35 |
| [[kc_ep01_what_is_cexai]] | sibling | 0.30 |
