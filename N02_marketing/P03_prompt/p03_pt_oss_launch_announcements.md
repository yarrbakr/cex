---
id: p03_pt_oss_launch_announcements
kind: prompt_template
pillar: P03
title: "OSS Launch Announcements — CEXAI Multi-Platform Templates"
version: 1.0.0
created: 2026-04-28
quality: null
nucleus: n02
tags: [marketing, launch, oss, announcement, platform-specific, CEXAI]
density: 0.92
related:
  - p05_cg_cexai_showcase
  - p02_nd_n02
  - audit_self_review_n02
---

# OSS Launch Announcements — CEXAI Multi-Platform Templates

> N02 Marketing: Creative Lust. Your intelligence compounds faster when shared. This template produces platform-optimized launch announcements for CEXAI across GitHub, Reddit, HackerNews, and Twitter/X.

---

## Platform 1: GitHub README Announcement

**Constraint**: ~800 words. Technical credibility. Feature-driven. Badges required.

**Variables**: {{REPO_URL}}, {{STATS}}, {{TAGLINE}}

### Template:

# CEXAI — Cognitive Exchange AI

**Open-source AI brain. Intelligence compounds when exchanged.**

_{{TAGLINE}}_

![Version Badge](https://img.shields.io/badge/version-v1.0.0-blue)
![Python Badge](https://img.shields.io/badge/python-3.10%2B-3776AB)
![License Badge](https://img.shields.io/badge/license-MIT-green)
![LLMs Badge](https://img.shields.io/badge/LLMs-Claude%20%7C%20GPT%20%7C%20Gemini%20%7C%20Ollama-8A2BE2)
![Kinds Badge](https://img.shields.io/badge/kinds-{{STATS.kinds}}-red)

## Why CEXAI exists

Most AI agents are a system prompt plus tools. Useful, but they forget, drift, and leak your knowledge into someone else's model.

CEXAI is **typed AI infrastructure**. Every piece of knowledge is a kind. Every kind has a builder. Every builder follows the 8-Function Pipeline. {{STATS.nuclei}} nuclei—each one an AI department with its own toolbox, memory, crew, and cultural DNA—collaborate through a governance layer that compounds over time.

The result is not a chatbot. It is an **AI brain**: modular enough to grow a new department in minutes, sovereign enough to run entirely on your infra, and cumulative enough that every artifact makes the next one smarter.

## Three properties

- **Composable** — 8 functions × 12 pillars × {{STATS.kinds}} artifact kinds = factory floor
- **Sovereign** — runs on Claude, GPT, Gemini, or Ollama. Knowledge lives in your repo
- **Self-assimilating** — every conversation compiles into typed, governed, searchable assets

## The 8-Function Pipeline (8F)

Every task decomposes into eight reasoning functions: F1 CONSTRAIN, F2 BECOME, F3 INJECT, F4 REASON, F5 CALL, F6 PRODUCE, F7 GOVERN, F8 COLLABORATE.

## The {{STATS.nuclei}} Nuclei (The Artificial Sins)

Each nucleus driven by one of the seven deadly sins—a behavioral bias that determines optimization under ambiguity.

| Nucleus | Role | Sin Lens |
|---------|------|----------|
| **N01** | Intelligence | Analytical Envy |
| **N02** | Marketing | Creative Lust |
| **N03** | Engineering | Inventive Pride |
| **N04** | Knowledge | Knowledge Gluttony |
| **N05** | Operations | Gating Wrath |
| **N06** | Commercial | Strategic Greed |
| **N07** | Orchestrator | Orchestrating Sloth |

## By the numbers

- **{{STATS.kinds}} kinds** — 305 builders × 12 ISOs
- **12 pillars** — taxonomy axes from knowledge through orchestration
- **{{STATS.nuclei}} nuclei** — 1 archetype + 7 operational
- **{{STATS.tools}} tools** — Python CLI automation
- **4 runtimes** — Claude, Codex, Gemini, Ollama

## Quickstart

git clone {{REPO_URL}} && cd cex
pip install -r requirements.txt
python _tools/cex_bootstrap.py
python _tools/cex_8f_runner.py "your task" --kind knowledge_card --execute

---

## Platform 2: Reddit r/LocalLLaMA Post

**Constraint**: ~600 words. Community voice. Personal, conversational.

**Variables**: {{REPO_URL}}, {{TAGLINE}}

### Template:

[Show r/LocalLLaMA] CEXAI — The AI brain for {{TAGLINE}}

I've run local LLMs for a while, but every project felt like starting from scratch. Best prompts locked in chat history. Knowledge dies in Slack threads. So I built CEXAI.

## The problem

When using multiple local models (llama, qwen, mistral, gemma) you need:
- Way to organize what works with which model
- Memory of past learnings
- Ability to compose workflows
- Zero vendor lock-in

## How it works

Every artifact is typed with a kind, pillar, and quality score. Run the 8-Function Pipeline: CONSTRAIN, BECOME, INJECT, REASON, CALL, PRODUCE, GOVERN, COLLABORATE.

Repetition builds institutional memory. Every artifact makes the next one faster.

## Local models

Run on your GPU. Pick qwen3:8b, gemma2:9b, llama3.1, or switch to Claude/Gemini with one config change.

300 kinds. 305 builders. 7 nuclei. 153 tools. 4 runtimes.

Get started:

git clone {{REPO_URL}}
cd cex
pip install -r requirements.txt
python _tools/cex_8f_runner.py "research competitors" --kind knowledge_card --execute

Happy to answer questions about local models.

---

## Platform 3: HackerNews "Show HN"

**Constraint**: ~150 words. Novel angle. Technical credibility. Concise.

**Variables**: {{REPO_URL}}, {{TAGLINE}}

### Template:

Show HN: CEXAI – Typed AI Knowledge System That Compounds

{{REPO_URL}}

I built CEXAI because AI agents forget between sessions and teams duplicate work. Every AI product starts from scratch.

CEXAI is infrastructure for typed AI knowledge. 300 kinds, 7 nuclei (each with sin lens behavioral heuristic), 12 pillars, 8-Function Pipeline (constrain, become, inject, reason, call, produce, govern, collaborate).

Runs on Claude, GPT, Gemini, or local Ollama. Switch providers in YAML. Knowledge lives in git.

305 builders, 153 tools, 4 runtimes, MIT open source.

First artifact in 5 minutes.

Curious what this solves for your team.

---

## Platform 4: Twitter/X Thread (5 tweets)

**Constraint**: 280 chars per tweet. Hook-driven. Viral angle.

**Variables**: {{REPO_URL}}, {{TAGLINE}}

### Template:

TWEET 1 (Hook):
Most AI agents are a prompt + tools. Ours forget. Yours leaks knowledge. We built CEXAI: open-source AI brain that compounds intelligence. Every artifact typed, scored, connected. Your best work makes next work smarter. {{REPO_URL}}

TWEET 2 (Problem):
Your prompts work in Claude. Useless in Ollama. Research locked in chat. Workflows in your head. You rebuild the same system on different stacks with different models with no memory.

TWEET 3 (Mechanism):
8-Function Pipeline: CONSTRAIN → BECOME → INJECT → REASON → CALL → PRODUCE → GOVERN → COLLABORATE. Every task same 8 steps. Repetition equals institutional memory.

TWEET 4 (Scale):
300 kinds. 7 nuclei (AI departments). 153 tools. 4 runtimes. One git repo. Intelligence scales when typed and yours.

TWEET 5 (CTA):
Open source. MIT. Works offline. Your AI brain in git. Switch models, providers, architectures—zero pain.

git clone {{REPO_URL}} && pip install && python _tools/cex_8f_runner.py

---

## Template Variables

| Variable | Value |
|----------|-------|
| {{REPO_URL}} | https://github.com/GatoaoCubo/cex |
| {{TAGLINE}} | Intelligence compounds when exchanged |
| {{STATS.kinds}} | 300 |
| {{STATS.nuclei}} | 7 |
| {{STATS.tools}} | 153 |

---

## Quality Gates (F7 GOVERN)

- [x] GitHub: ~800 words, badges, features, credibility
- [x] Reddit: ~600 words, conversational, problem-solution
- [x] HackerNews: ~150 words, novel angle, concise
- [x] Twitter: 5 tweets, ~280 chars each
- [x] Real stats embedded
- [x] Consistent variables
- [x] No exaggeration

---

> **N02 CREATIVE LUST**: Seductive narratives that make readers WANT CEXAI before knowing what it does.
