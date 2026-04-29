---
id: kc_ep06_cli_tools
kind: knowledge_card
pillar: P01
nucleus: n04
title: "The Zero-Token Toolchain -- 150+ CLI Tools"
version: 1.0.0
created: "2026-04-29"
updated: "2026-04-29"
author: knowledge-card-builder
domain: toolchain
course: cexai_video_series
quality: null
tags: [knowledge_card, video_series, companion, cexai, cli, toolchain, zero_token]
tldr: "150+ Python CLI tools offload all deterministic operations from the LLM -- validation, compilation, retrieval, scoring, indexing -- reducing token cost up to 70% and making governance automatic and unhackable."
when_to_use: "After watching Ep06 -- to reference the zero-token toolchain, Mode B cost math, and tool categories."
keywords: [zero-token, cli tools, cex_doctor, cex_compile, cex_retriever, cex_evolve, mode b, structural score]
long_tails:
  - what are the zero token tools in cexai
  - how does cexai reduce llm api costs with cli tools
axioms:
  - "ALWAYS run deterministic tools (doctor, compile, score) at zero LLM cost before invoking the model."
  - "NEVER use LLM-as-judge for structural validation -- cex_doctor.py handles it at zero tokens."
linked_artifacts:
  primary: null
  related: [ep06_driver_cli_tools, kc_ep02_8f_pipeline, kc_ep07_git_intelligence]
density_score: null
data_source: "docs/WHITEPAPER.md Section 6 (lines 504-763)"
related:
  - kc_ep02_8f_pipeline
  - kc_ep05_nuclei
  - kc_ep07_git_intelligence
  - p01_kc_8f_pipeline
  - p01_faq_cex_common_questions
---

# The Zero-Token Toolchain -- 150+ CLI Tools

## Quick Reference

```yaml
topic: CEXAI CLI toolchain
scope: Zero-token principle, top tools, Mode B cost math, tool categories
owner: n04 (Knowledge)
criticality: high
episode: Ep06 -- The Zero-Token Toolchain
```

## The Principle

Most LLM frameworks route everything through the model. Every operation costs tokens. CEXAI inverts this:

> **Everything deterministic runs in Python. The LLM only does what only an LLM can do -- reason (F4) and generate (F6).**

In a typical 8F run, 6 of 8 functions use tool calls. Only F4 and F6 require LLM inference.

## Top 10 CLI Tools

| Tool | Purpose | Zero-Token Benefit |
|------|---------|-------------------|
| `cex_doctor.py` | Lints every artifact against its kind schema; 6 universal hard gates + kind-specific | Replaces LLM-as-judge for structural validation |
| `cex_compile.py` | Compiles `.md` to `.yaml`, resolves wikilinks, updates index | Replaces LLM parsing/transforming artifacts |
| `cex_intent_resolver.py` | Maps natural-language phrase to `{kind, pillar, nucleus, verb}` | Replaces LLM routing intent |
| `cex_retriever.py` | TF-IDF similarity search across full artifact corpus | Replaces LLM searching for similar artifacts |
| `cex_score.py` | 10 deterministic quality checks | Replaces LLM scoring (eliminates sycophancy) |
| `cex_evolve.py` | Self-improvement engine: sweep (0 tokens), auto (heuristic + agent if needed) | Replaces manual revision cycles |
| `cex_hooks.py` | Pre-commit, pre-save, post-save governance gates | Replaces LLM validating frontmatter |
| `cex_index.py` | Builds and maintains the wikilink graph | Replaces LLM tracking cross-artifact references |
| `cex_flywheel_audit.py` | 109 system health checks across 6 layers | Replaces LLM auditing system health |
| `cex_8f_runner.py` | Full 8F pipeline executor (--mode auto|A|B, --model, --dry-run) | Orchestrates pipeline without LLM overhead |

## Tool Categories

| Category | Tools | What They Replace |
|----------|-------|------------------|
| **Validation** | `cex_doctor.py`, `cex_hooks.py`, `cex_sanitize.py` | LLM-as-judge for structure |
| **Compilation** | `cex_compile.py`, `cex_index.py` | LLM parsing + transforming |
| **Search** | `cex_retriever.py`, `cex_preflight.py` | LLM searching context |
| **Improvement** | `cex_evolve.py`, `cex_hygiene.py` | Manual revision + LLM audit |
| **Scoring** | `cex_score.py`, `cex_flywheel_audit.py` | LLM-as-judge for quality |
| **Routing** | `cex_intent_resolver.py`, `cex_router_v2.py` | LLM deciding what to build |

## Mode B: Cost Multiplier

| Mode | Cost/artifact | How |
|------|--------------|-----|
| Raw LLM (gen + judge + routing) | ~16K tokens | Everything through the model |
| Mode A (single model F1-F8) | ~8-15K tokens | 40% reduction via tool offload |
| Mode B (THINK + GENERATE + tools) | ~5K tokens | 3-5x cheaper, split across tiers |

**Batch (30 artifacts):** Raw ~500K | Mode A ~300K | Mode B ~150K tokens.

## Structural Score: Quality Without Inference

`cex_doctor.py` + `cex_score.py` run 10 deterministic checks at zero token cost: (1) frontmatter valid YAML, (2) ID matches filename, (3) kind matches target, (4) quality is null, (5) required fields present, (6) body within byte cap, (7) wikilinks resolve, (8) density >= 0.85, (9) section structure matches template, (10) no undeclared vocabulary terms.

These catch ~80% of defects before any LLM call. Remaining quality goes to peer review -- a different nucleus, not the producer. Hooks fire automatically at every boundary; governance is a gate, not a reminder.

## Key Terms

| Term | Meaning |
|------|---------|
| zero-token operation | Deterministic Python replacing an LLM call; 0 API cost |
| structural score | 10-check score computed by tools, no LLM required |
| Mode B | Decomposed pipeline: THINK (Opus) + GENERATE (cheap) + VALIDATE (tools) |
| prompt_package | Artifact bridging Stage 1 THINK to Stage 2 GENERATE |
| `cex_doctor.py` | The system linter; 6 universal gates + kind-specific gates |
| hook | Automatic governance gate that fires at system boundaries |

## Further Reading

| Artifact | Why |
|----------|-----|
| [[ep06_driver_cli_tools]] | Full Ep06 roteiro with live demo script |
| [[kc_ep02_8f_pipeline]] | How tools plug into F5 CALL and F7 GOVERN |
| [[kc_ep07_git_intelligence]] | How tools write to git as intelligence operations |
| [[kc_ep09_multi_runtime]] | How Mode B + tools enable cheap-model compatibility |

Repo: https://github.com/GatoaoCubo/cex

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[kc_ep02_8f_pipeline]] | upstream | 0.45 |
| [[kc_ep05_nuclei]] | related | 0.38 |
| [[kc_ep07_git_intelligence]] | downstream | 0.35 |
| [[p01_kc_8f_pipeline]] | related | 0.33 |
| [[p01_faq_cex_common_questions]] | related | 0.28 |
