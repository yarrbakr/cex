---
id: p03_pt_oss_launch_announcements
kind: prompt_template
pillar: P03
title: "OSS Launch Announcements -- CEXAI Multi-Platform"
version: 2.0.0
created: 2026-04-28
updated: 2026-04-29
author: n02-marketing
quality: null
nucleus: n02
domain: marketing_launch
variables:
  - {name: repo_url, type: string, required: true, default: "https://github.com/GatoaoCubo/cex"}
  - {name: tagline, type: string, required: true, default: "Intelligence compounds when exchanged"}
  - {name: stats_kinds, type: integer, required: false, default: 301}
  - {name: stats_builders, type: integer, required: false, default: 302}
  - {name: stats_tools, type: integer, required: false, default: 156}
  - {name: stats_nuclei, type: integer, required: false, default: 7}
  - {name: stats_runtimes, type: integer, required: false, default: 4}
variable_syntax: mustache
composable: false
8f: F6_produce
density_score: 0.94
tldr: "4 platform-tuned launch announcements (GitHub, Reddit r/LocalLLaMA, HN Show HN, X 5-tweet). Real CEXAI stats as defaults; vars override for forks."
tags: [marketing, launch, oss, github, reddit, hackernews, twitter, CEXAI]
keywords: [launch announcement, oss, github readme, show hn, twitter thread, CEXAI]
related: [p05_cg_cexai_showcase, p02_nd_n02, p03_sp_n02, p01_kc_cex_positioning_statement]
---

## Purpose

Render platform-optimized OSS launch copy for CEXAI across 4 channels. Each sub-template enforces its own budget and voice. Real stats (301 kinds / 302 builders / 156 tools / 7 nuclei / 4 runtimes) ship as defaults; vars override for forks.

## Variables Table

| name | type | required | default | description |
|------|------|----------|---------|-------------|
| repo_url | string | true | https://github.com/GatoaoCubo/cex | Canonical repo URL |
| tagline | string | true | Intelligence compounds when exchanged | One-line positioning |
| stats_kinds | int | false | 301 | Typed kinds |
| stats_builders | int | false | 302 | Builders |
| stats_tools | int | false | 156 | CLI tools |
| stats_nuclei | int | false | 7 | Nuclei |
| stats_runtimes | int | false | 4 | Runtimes |

## Template Body

### Sub-template 1 -- GitHub README (~300 words)

```
# CEXAI -- Cognitive Exchange AI

> {{TAGLINE}}

The open-source AI brain. Typed knowledge. Sovereign runtime. Compounding intelligence.

![MIT](https://img.shields.io/badge/license-MIT-green) ![LLMs](https://img.shields.io/badge/LLMs-Claude%20%7C%20GPT%20%7C%20Gemini%20%7C%20Ollama-8A2BE2) ![kinds](https://img.shields.io/badge/kinds-{{STATS_KINDS}}-red) ![builders](https://img.shields.io/badge/builders-{{STATS_BUILDERS}}-brightgreen) ![tools](https://img.shields.io/badge/tools-{{STATS_TOOLS}}-informational)

## Why this exists

Most "AI agents" are a system prompt plus a few tools. They forget. They leak your knowledge into someone else's model. Every product starts from scratch.

CEXAI treats AI as **typed infrastructure**. {{STATS_KINDS}} kinds. {{STATS_BUILDERS}} builders (12 ISO files each, 1:1 with pillars). The 8-Function Pipeline runs every task: CONSTRAIN -> BECOME -> INJECT -> REASON -> CALL -> PRODUCE -> GOVERN -> COLLABORATE.

## Three properties

- **Composable** -- 8 functions x 12 pillars x {{STATS_KINDS}} kinds.
- **Sovereign** -- runs on Claude / Codex / Gemini / Ollama. Knowledge in your repo, your git history.
- **Self-assimilating** -- every conversation compiles into typed, governed, searchable assets.

## {{STATS_NUCLEI}} sin-driven nuclei

N01 Analytical Envy, N02 Creative Lust, N03 Inventive Pride, N04 Knowledge Gluttony, N05 Gating Wrath, N06 Strategic Greed, N07 Orchestrating Sloth.

## Get started

git clone {{REPO_URL}} && cd cex && pip install -r requirements.txt
python _tools/cex_bootstrap.py

First artifact in 5 minutes. MIT. {{STATS_TOOLS}} CLI tools. {{STATS_RUNTIMES}} runtimes.
```

### Sub-template 2 -- Reddit r/LocalLLaMA (~280 words)

```
**[Show] CEXAI -- typed AI knowledge system for local + cloud LLMs. Open source.**

Hey r/LocalLLaMA -- {{TAGLINE}}.

Tired of every project starting from scratch. Best prompts locked in chat. Workflows in my head. Knowledge dying in DMs. So I built CEXAI.

**Thesis**: AI agents need a typed substrate, not another framework. Every artifact has a kind, pillar, quality score, and 8-Function Pipeline trace. Same {{STATS_KINDS}} kinds whether you run Claude, Codex, Gemini, or local Ollama.

**Why it might matter**:
- Native Ollama (qwen3, llama3.1, gemma2). No API key for the free tier.
- Switch providers in one YAML. Mid-grid fallback chains. Quota-aware routing.
- Pre-flight context compression (~70% token reduction) before nucleus boot.
- Fine-tuned `cex-student` (gemma2:9b QLoRA) ships as the local secretariat tier.

**Numbers**: {{STATS_BUILDERS}} builders, {{STATS_TOOLS}} CLI tools, {{STATS_NUCLEI}} nuclei (each a full AI department: sin lens, MCP toolbox, sub-agents, memory, quality gates), {{STATS_RUNTIMES}} runtimes.

**Tradeoff**: ~15K boot tokens per session. Worth it for the pipeline.

Repo: {{REPO_URL}} -- MIT. Happy to answer routing or taxonomy questions.
```

### Sub-template 3 -- HackerNews Show HN (~130 words)

```
Show HN: CEXAI -- typed AI knowledge system that compounds across runtimes ({{REPO_URL}})

Built CEXAI because every AI product I touched started from scratch. Prompts locked in vendor context. Knowledge dying in chat. No accumulation.

CEXAI is typed infrastructure on top of LLMs. {{STATS_KINDS}} kinds. {{STATS_BUILDERS}} builders (12 ISO files each, one per pillar). 8-Function Pipeline on every task: constrain, become, inject, reason, call, produce, govern, collaborate.

{{STATS_NUCLEI}} nuclei run as sin-driven AI departments -- own toolbox, memory, sub-agents, behavioral bias. Same artifact runs on Claude, Codex, Gemini, or local Ollama; provider switch is a YAML edit.

{{STATS_TOOLS}} Python CLI tools. MIT. Peer-reviewed quality gates (>= 8.0 floor).

Curious what this unlocks. {{TAGLINE}}.
```

### Sub-template 4 -- Twitter/X Thread (5 tweets, each <= 280 chars)

```
[1/5 -- Hook]
You've felt it: AI that forgets. Prompts trapped in one provider. Best work dying in chat threads.

CEXAI is the open-source AI brain that compounds.

Typed knowledge. Sovereign runtime. {{TAGLINE}}.

{{REPO_URL}}

[2/5 -- Maturity gap]
Basic agent = prompt + 3 tools.

CEXAI nucleus = full AI department: sin lens, sub-agents, MCP toolbox, memory, quality gates.

12 maturity axes. Every nucleus covers all 12.

Your AI grows like a company, not a chatbot.

[3/5 -- Mechanism]
8-Function Pipeline:

CONSTRAIN -> BECOME -> INJECT -> REASON -> CALL -> PRODUCE -> GOVERN -> COLLABORATE

Same 8 steps. Every task. Repetition = institutional memory.

{{STATS_BUILDERS}} builders x 12 ISOs = 3,624 typed constructors.

[4/5 -- Sovereignty]
Run on Claude. Codex. Gemini. Or local Ollama on your GPU.

Switch providers in ONE YAML edit. Fallback chains. Quota-aware routing.

Knowledge in YOUR repo. YOUR git history. No vendor owns your brain.

Anti-fragile: better models -> better artifacts.

[5/5 -- CTA]
{{STATS_KINDS}} kinds. {{STATS_NUCLEI}} nuclei. {{STATS_TOOLS}} tools. {{STATS_RUNTIMES}} runtimes. MIT.

git clone {{REPO_URL}}
First artifact in 5 minutes.

Build your Jarvis. Own your brain. Exchange cognition.
```

## Quality Gates

| Gate | Status | Notes |
|------|--------|-------|
| H01 | PASS | id matches `^p03_pt_[a-z][a-z0-9_]+$` |
| H02 | PASS | required frontmatter present |
| H03 | PASS | every `{{var}}` declared |
| H04 | PASS | every declared var used |
| H05 | PASS | <= 8192 bytes |
| H06 | PASS | mustache, consistent |
| H07 | PASS | platform budgets met |
| H08 | PASS | tweets: 260/220/219/252/178 chars |

## Examples

**Defaults (live launch)**:

```yaml
repo_url: https://github.com/GatoaoCubo/cex
tagline: Intelligence compounds when exchanged
stats_kinds: 301; stats_builders: 302; stats_tools: 156; stats_nuclei: 7; stats_runtimes: 4
```

Tweet 1 renders to 260 chars: opens with "You've felt it: AI that forgets..." closes with `https://github.com/GatoaoCubo/cex`. All 5 tweets within the 280-char hard limit (260/220/219/252/178).

**Fork override** -- swap `repo_url`/`tagline`; stats inherit defaults.
