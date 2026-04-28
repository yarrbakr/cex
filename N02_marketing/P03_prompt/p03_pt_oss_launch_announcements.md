---
id: p03_pt_oss_launch_announcements
kind: prompt_template
pillar: P03
nucleus: N02
title: CEXAI Open Source Launch Announcements
version: 2.0.0
quality: null
domain: marketing
created: '2026-04-28'
updated: '2026-04-28'
author: n02_marketing
tags: [prompt_template, P03, oss, launch, marketing, multi-platform]
tldr: Launch copy generator — GitHub, Reddit, HN, Twitter. Platform tone + live-stat defaults. Creative Lust lens.
8f: F6_produce
density_score: 0.92
related:
  - p03_sp_marketing_nucleus
  - personality_n02
  - p05_cg_cexai_showcase
  - p01_faq_cex_common_questions
  - p08_cm_n02
---

# CEXAI Open Source Launch — Multi-Platform Announcement Templates

## Purpose
Launch copy for CEXAI across GitHub release, Reddit r/LocalLLaMA, HackerNews Show HN, Twitter/X. Encodes platform tone, length, hook. Defaults are live stats — verify via `python _tools/cex_stats.py`.

## Variables

All required. Defaults are live (verify: `python _tools/cex_stats.py`).

| Name | Type | Default |
|------|------|---------|
| `kinds` | integer | `300` |
| `tools` | integer | `166` |
| `builders` | integer | `305` |
| `isos` | integer | `3646` |
| `pillars` | integer | `12` |
| `nuclei` | integer | `8` |
| `repo_url` | string | `https://github.com/GatoaoCubo/cex` |
| `tagline` | string | `Build your Jarvis. Own your brain. Exchange cognition.` |
| `release` | string | `v1.0.0` |
| `runtimes` | string | `Claude / GPT / Gemini / Ollama` |

---

## Template 1: GitHub Release Announcement

**Tone**: factual, badges-first. **Length**: < 4K chars. **Hook**: lead with positioning.

`````markdown
# CEXAI {{release}} — open source

**Open-source AI brain. Intelligence compounds when exchanged.**

Most "AI agents" are a system prompt plus a few tools — they forget, drift, leak your knowledge. CEXAI treats AI as **typed infrastructure**: every fact is a `kind`, every kind has a builder, every build runs through an 8-function pipeline.

## What ships

- **{{kinds}} typed artifact kinds** — one schema per knowledge unit
- **{{builders}} builders** with {{isos}} ISO files ({{pillars}} per builder, 1:1 with pillars)
- **{{tools}} Python CLI tools** — scriptable, pipeable, auditable
- **{{nuclei}} nuclei** (1 archetype + 7 operational) — each an AI department with memory, sin lens, and crew
- **{{pillars}} pillars** — Knowledge, Model, Prompt, Tools, Output, Schema, Evals, Architecture, Config, Memory, Feedback, Orchestration

## Sovereign runtime

Runs on {{runtimes}}. One YAML picks providers per nucleus. No vendor owns your brain.

## Quickstart

```bash
git clone {{repo_url}} && cd cex
pip install -r requirements.txt
python _tools/cex_8f_runner.py "your intent" --kind knowledge_card --execute
```

License: MIT. Read [README]({{repo_url}}#readme) and [QUICKSTART]({{repo_url}}/blob/main/QUICKSTART.md).

> *{{tagline}}*
`````

---

## Template 2: Reddit r/LocalLLaMA

**Tone**: builder-to-builder, casual, "I built this". **Length**: 1.5-3K chars. **Hook**: open with a shared frustration.

```markdown
**I got tired of every AI agent forgetting everything between sessions, so I built a typed knowledge system that compounds.**

Releasing **CEXAI** — Cognitive Exchange AI. Not a chatbot, not an API wrapper, not a prompt library. A typed knowledge layer that sits *on top* of {{runtimes}} and turns every conversation into a permanent, governed asset.

**Numbers:**
- {{kinds}} artifact kinds (knowledge_card, agent, workflow, prompt_template, …)
- {{builders}} builder factories — {{isos}} instruction files ({{pillars}} ISOs each)
- {{tools}} Python CLI tools, chainable in bash
- {{nuclei}} nuclei — each a full AI department driven by one of the seven deadly sins as a behavioral bias

**Why local-LLM folks should care:**
- Runs **fully offline on Ollama** (zero cloud dependency on the free profile)
- Reverse compiler emits CLAUDE.md, .cursorrules, CustomGPT JSON from one source
- Pre-flight context compression cuts ~70% of tokens before nucleus boot
- Ships `cex-student`, a QLoRA fine-tune of gemma2:9b that knows the entire {{kinds}}-kind taxonomy

**8-function pipeline:** every task passes CONSTRAIN → BECOME → INJECT → REASON → CALL → PRODUCE → GOVERN → COLLABORATE. Quality gate blocks anything below 8.0.

MIT. {{repo_url}}

Happy to answer questions on the architecture, the seven-sin design, or the Ollama-only setup.
```

---

## Template 3: HackerNews "Show HN"

**Tone**: technical credibility, no hype. **Length**: < 1.8K chars; title < 80. **Hook**: architectural claim first, product name second.

```markdown
**Show HN: CEXAI — a typed knowledge layer that turns LLM conversations into compounding assets**

Most "AI agents" are a system prompt plus a few tools — they forget, drift, and leak knowledge.

CEXAI treats AI as **typed infrastructure**. Every artifact has a `kind` (one of {{kinds}}), a `pillar` (P01-P{{pillars}}), a quality score. Every build passes an 8-function pipeline. Every nucleus is an AI department with its own memory, tools, sub-agents, and a behavioral bias drawn from the seven deadly sins.

**In the box:** {{kinds}} kinds · {{builders}} builders · {{isos}} ISO files · {{tools}} CLI tools · {{nuclei}} nuclei · 4 runtimes ({{runtimes}}, pick per nucleus in YAML).

**Architectural bets that surprised me:**
1. Sycophancy mitigated structurally via cross-provider review (F7c COUNCIL): same artifact judged by 3 providers; divergence > 0.3 blocks publication.
2. Reverse compiler — one source compiles to CLAUDE.md / .cursorrules / CustomGPT JSON.
3. Pre-flight context compression cuts ~70% of tokens before nucleus boot.
4. Locally-fine-tuned `cex-student` (gemma2:9b QLoRA) does intent resolution at zero cost.

MIT. Sovereign by construction — your knowledge stays in your git history.

{{repo_url}}
```

---

## Template 4: Twitter/X Thread (5 tweets)

**Tone**: punchy, one idea/tweet, no hashtags. **Length**: ≤ 280/tweet (URLs=23). **Hook**: tweet 1 stops scroll.

```text
1/5
Most "AI agents" forget everything between sessions.

So I built CEXAI — a typed knowledge layer where every conversation compiles into a permanent, governed asset.

{{kinds}} kinds. {{nuclei}} nuclei. {{pillars}} pillars. One brain.

Open source today.

2/5
The 8-function pipeline:

CONSTRAIN → BECOME → INJECT → REASON → CALL → PRODUCE → GOVERN → COLLABORATE

Every task — research, writing, building — passes through it.

Quality gate blocks anything below 8.0.

3/5
{{nuclei}} nuclei. Each driven by a deadly sin as a behavioral bias.

N01 Analytical Envy → research
N02 Creative Lust → marketing
N03 Inventive Pride → engineering
N06 Strategic Greed → revenue
N07 Orchestrating Sloth → dispatch

4/5
Sovereign by construction.

Runs on {{runtimes}}. One YAML picks providers per nucleus.

Your knowledge lives in your repo. Your git history.

No vendor owns your brain.

5/5
{{tagline}}

{{builders}} builders. {{tools}} tools. {{isos}} ISO files. MIT.

{{repo_url}}
```

---

## Tone Calibration + F7 Gates

| Platform | Voice | Hook | Length | Forbidden |
|----------|-------|------|--------|-----------|
| GitHub | factual, badge-led | feature-list opens | < 4K | adjectives, "revolutionary" |
| Reddit | builder-to-builder | personal frustration | 1.5-3K | "we are excited to announce" |
| HackerNews | technical credibility | architectural claim | < 1.8K | hype, hashtags, emojis |
| Twitter | punchy | scroll-stopping line | ≤ 280/tweet | hashtags, emojis |

**Gates** (all must pass before publishing): G1 hook present · G2 register matches · G3 zero forbidden phrases · G4 one CTA per platform · G5 length within limits · G6 stats sourced from `cex_stats.py` · G7 tagline closes GitHub + Twitter (not Reddit — feels canned in builder-voice).

## Usage

```bash
python _tools/cex_compile.py --template p03_pt_oss_launch_announcements \
  --section reddit --out /tmp/launch_reddit.md
```

Override variables only when a number changes between runs.

## Related

[[personality_n02]] · [[p03_sp_marketing_nucleus]] · [[p05_cg_cexai_showcase]] · [[p01_faq_cex_common_questions]] · [[p08_cm_n02]]
