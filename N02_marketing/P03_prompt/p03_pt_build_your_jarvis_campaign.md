---
id: p03_pt_build_your_jarvis_campaign
kind: prompt_template
pillar: P03
title: "Build Your JARVIS -- Multi-Channel Campaign"
version: 1.0.0
created: 2026-04-29
updated: 2026-04-29
author: n02-marketing
quality: null
nucleus: n02
domain: marketing_campaign
variables:
  - {name: repo_url, type: string, required: true, default: "https://github.com/GatoaoCubo/cex", max_len: 120}
  - {name: tagline, type: string, required: true, default: "Intelligence compounds when exchanged.", max_len: 80}
  - {name: jarvis_persona, type: string, required: false, default: "JARVIS", max_len: 40}
  - {name: founder_name, type: string, required: false, default: "", max_len: 60}
  - {name: company, type: string, required: false, default: "", max_len: 60}
  - {name: stats_kinds, type: integer, required: false, default: 301, range: [200, 9999]}
  - {name: stats_runtimes, type: integer, required: false, default: 4, range: [1, 16]}
variable_syntax: mustache
composable: false
8f: F6_produce
density_score: 0.93
tldr: "5 channel-tuned campaigns for the Build Your JARVIS narrative -- founder Twitter thread, LinkedIn founder post, cold email, dev DM, podcast pitch. A/B variants per channel. Frames CEXAI as the AI brain that compounds while every other agent forgets."
tags: [marketing, campaign, jarvis, founder, brand, n02]
keywords: [build your jarvis, ai brain, compounding intelligence, founder messaging, twitter thread, linkedin founder post, cold email, podcast pitch]
related: [p03_pt_oss_launch_announcements, kc_cex_positioning_statement, p01_kc_intelligence_as_asset_thesis, ad_copy_template, brand_voice_templates]
---

## Purpose

Render the **Build Your JARVIS** narrative across 5 channels, each tuned to its
platform's voice, length, and norms. Every sub-template ships with A/B
variants -- A is desire-led (Variant A: aspiration), B is pain-led (Variant B:
loss aversion). The campaign's emotional thesis: every founder wants their own
JARVIS; every chatbot they pay for is the opposite of one.

## Variables Table

| name | type | required | default | description |
|------|------|----------|---------|-------------|
| repo_url | string | true | https://github.com/GatoaoCubo/cex | Canonical or fork URL |
| tagline | string | true | Intelligence compounds when exchanged. | One-line positioning |
| jarvis_persona | string | false | JARVIS | Persona token (JARVIS / FRIDAY / brand-specific) |
| founder_name | string | false |  | First-person attribution for founder posts |
| company | string | false |  | Optional company name for cold email + LinkedIn |
| stats_kinds | int | false | 301 | Typed kinds count |
| stats_runtimes | int | false | 4 | Runtime targets (Claude/Codex/Gemini/Ollama) |

---

## Sub-template 1 -- Twitter / X Founder Thread (7 tweets, <= 280 chars each)

### Variant A -- Aspiration

```
1/7  Tony Stark didn't license JARVIS from a vendor. He built it.

Most "AI assistants" you pay for? They forget you tomorrow. Your work feeds their model. Your edge dies in someone else's chat history.

Built {{JARVIS_PERSONA}} for myself. Open-sourced it.

2/7  It is not an agent. It is an AI brain.

Every conversation compiles into a typed, governed, version-controlled artifact. Your repo IS the brain. Git push trains it. Git pull shares it.

{{STATS_KINDS}} typed kinds. 12 pillars. 7 sin-driven nuclei.

3/7  Sovereign by design.

Same artifact runs on Claude, Codex, Gemini, or local Ollama. Switch providers in one YAML edit. Zero re-platforming. Your knowledge does not get held hostage by whichever model wins next quarter.

{{STATS_RUNTIMES}} runtimes. One brain.

4/7  Compounding, not consumed.

Every artifact you commit makes every future artifact smarter. Knowledge does not decay -- it cross-references. The repo on day 365 is exponentially richer than the repo on day 1.

This is what "AI as asset" actually means.

5/7  No vendor lock. No data leak. No subscription treadmill.

MIT-licensed. Runs on your laptop. Bootstraps to your brand in 2 minutes. The X in CEXAI stands for Exchange -- intelligence is meant to be shared, forked, composed.

6/7  Maturity gap most founders miss:

- Agent = prompt + tools (forgets, dies on provider switch)
- Nucleus = full 12-pillar AI department (sin lens, sub-agents, MCP, memory, scored gates, peer review)

You do not want an agent. You want a brain.

7/7  Build your own {{JARVIS_PERSONA}}. Every commit trains it. Every push shares it.

> {{TAGLINE}}

{{REPO_URL}}
```

### Variant B -- Loss Aversion

```
1/7  How much have you paid ChatGPT in the last 12 months?

Now: how much of that conversation history can you legally export, fork, version, and run on a different model?

Right. You rented a brain. You did not build one.

2/7  Every prompt you write is training someone else's moat.

Every tool call lives behind their API. Every insight your team produces dies the moment the chat closes or the provider deprecates the model.

This is not infrastructure. This is rented cognition.

3/7  Built CEXAI because that bothered me.

Open-source AI brain. Typed knowledge. Sovereign runtime. {{STATS_KINDS}} kinds. Every artifact lives in git. Every conversation compiles to a typed asset you own.

Your brain. Your repo. Your laws of physics.

4/7  Switch providers in one YAML line. Claude -> Gemini -> Ollama -> back. Same artifacts. Same workflows. Same memory.

If your AI strategy breaks when your vendor changes terms, you do not have a strategy. You have a leash.

5/7  Maturity gap that costs founders the most:

Agent = system prompt + tools. Forgets. Locked in.
Nucleus = AI department. 12 pillars deep. Memory, gates, sub-agents, peer review, sin-driven specialization.

You bought the first one for $20/month. The second one is free.

6/7  Three properties no chatbot offers:

- Composable (8F x 12P x {{STATS_KINDS}}+K)
- Sovereign ({{STATS_RUNTIMES}} runtimes, knowledge in your repo)
- Self-assimilating (every conversation compiles to typed assets)

7/7  Stop renting. Start building.

Your own {{JARVIS_PERSONA}}. MIT. Open. Yours.

> {{TAGLINE}}

{{REPO_URL}}
```

---

## Sub-template 2 -- LinkedIn Founder Post (~250 words, narrative voice)

### Variant A -- Aspiration

```
{{FOUNDER_NAME}} here. Quick story for any founder who has been paying for "AI assistants" and feeling the bill grow without the moat growing.

Tony Stark did not subscribe to JARVIS. He built it. Owned it. Iterated on it for years. By the time anyone else caught up, his AI was an extension of his strategy -- trained on his cases, his decisions, his failures.

That is the founder posture I wanted for {{COMPANY}}.

Here is what I learned: most "AI agents" are a system prompt plus a few tools. They forget. They leak insight into someone else's foundation model. The smartest sentence your team writes today is unrecoverable tomorrow.

So I built CEXAI -- an open-source AI brain. Typed knowledge. {{STATS_KINDS}}+ artifact kinds. 8-step reasoning pipeline on every task. Same workflows run on Claude, Codex, Gemini, or local Ollama -- knowledge lives in *your* git repo, not a vendor's database.

Three properties matter:

1. Composable -- 8 functions x 12 pillars x {{STATS_KINDS}}+ kinds
2. Sovereign -- {{STATS_RUNTIMES}} runtimes, switch in one YAML line
3. Self-assimilating -- every conversation compiles into a typed, governed, peer-scored artifact

Every commit trains it. Every push shares it. Every fork composes with the next.

You will spend the same hours either way. Spend them depositing into a brain you own.

> {{TAGLINE}}

MIT-licensed. {{REPO_URL}}
```

### Variant B -- Loss Aversion

```
A question I ask every founder I meet now:

If your AI vendor doubled their price next quarter, deprecated the model your team relies on, and changed their data terms -- how much of your operational intelligence walks out the door with them?

For most teams, the honest answer is: all of it.

That is what convinced me to stop building on rented cognition and build {{COMPANY}} on a brain we own.

CEXAI is the open-source AI brain we built. Every chat session compiles into a typed, version-controlled artifact. Same workflows run on Claude, Codex, Gemini, or Ollama -- vendor switches are a YAML edit, not a re-platforming project.

The maturity gap most founders pay for without realizing:

- Agent = prompt + tools. Forgets. Vendor-locked.
- Nucleus = full 12-pillar AI department. Memory, scored gates, peer review, sub-agents, sin-driven specialization.

We were buying the first. We needed the second.

{{STATS_KINDS}}+ typed kinds. {{STATS_RUNTIMES}} runtime targets. MIT-licensed. The repository becomes the asset; the AI brain appreciates on the balance sheet instead of on someone else's roadmap.

Stop renting cognition. Start owning a {{JARVIS_PERSONA}}.

> {{TAGLINE}}

{{REPO_URL}}
```

---

## Sub-template 3 -- Cold Founder Email (subject + body, <= 150 words)

### Variant A -- Aspiration

```
Subject: Built our own JARVIS. MIT-licensed. Thought of {{COMPANY}}.

Hi {{FOUNDER_NAME}},

Saw you posting about AI tooling for {{COMPANY}}. Wanted to share something we open-sourced last month: CEXAI -- an AI brain (not an agent) that compounds in your own git repo.

Three things make it different from the chat-shaped products you have probably tried:

1. Same artifact runs on Claude, Gemini, Codex, or Ollama. One YAML line to switch.
2. Every conversation compiles into a typed, governed, peer-scored asset. Knowledge lives in YOUR repo.
3. {{STATS_KINDS}}+ kinds, 12 pillars, 7 sin-driven nuclei. Maturity past "system prompt + tools".

Five-minute clone-to-first-artifact. MIT. No signup.

> {{TAGLINE}}

{{REPO_URL}}

Curious what you would build with it.

-- {{FOUNDER_NAME}} (or sender)
```

### Variant B -- Loss Aversion

```
Subject: Your AI moat is in someone else's database.

Hi {{FOUNDER_NAME}},

Quick gut-check question: if your team's most-used AI vendor pivoted, doubled price, or changed data terms -- how much operational knowledge would {{COMPANY}} actually keep?

We hit that wall last year. Built CEXAI in response: MIT-licensed AI brain that lives in your git repo. Every conversation compiles to a typed artifact. Same workflows run on {{STATS_RUNTIMES}} runtimes -- Claude, Codex, Gemini, Ollama.

You stop renting cognition. The repo becomes the asset; vendor switches become non-events.

> {{TAGLINE}}

{{REPO_URL}}

Worth 5 minutes if you have ever exported a chat history and felt how thin it is.

-- {{FOUNDER_NAME}}
```

---

## Sub-template 4 -- Dev Community DM (Discord / Slack, <= 80 words)

### Variant A -- Aspiration

```
yo -- if you have ever wanted Stark-level JARVIS for your own stack:

CEXAI. Open-source AI brain. {{STATS_KINDS}}+ typed kinds. 8-Function Pipeline on every task. Runs on Claude / Codex / Gemini / Ollama -- swap in one YAML line.

Every commit trains it. Every push shares it. MIT.

{{REPO_URL}}

(Build, do not rent.)
```

### Variant B -- Loss Aversion

```
hot take: every "AI agent" library you have pip-installed will be deprecated within 18 months.

CEXAI is the typed-knowledge layer above all of them. {{STATS_KINDS}}+ kinds. Runs on {{STATS_RUNTIMES}} runtimes. Knowledge stays in your git repo, not a vendor DB.

Worth 5 mins. MIT.

{{REPO_URL}}
```

---

## Sub-template 5 -- Podcast / YouTube Pitch Hook (~100 words)

### Variant A -- Aspiration

```
Pitch:
"Most founders I meet are paying $200-$2,000/month for AI assistants that forget them every morning. Tony Stark did not rent JARVIS -- he built it. So we built the open-source version. CEXAI is an AI brain, not an agent. {{STATS_KINDS}}+ typed artifact kinds compile inside your own git repo. Same workflows run on Claude, Codex, Gemini, or local Ollama -- swap providers in a single YAML line. MIT-licensed, sovereign, compounding. The repo becomes the asset; the AI appreciates on your balance sheet, not someone else's. {{REPO_URL}}."

Bumper line: "{{TAGLINE}}"
```

### Variant B -- Loss Aversion

```
Pitch:
"Every conversation your team has with ChatGPT, Claude, or Gemini is training a model you do not own. The insights die when the chat closes. The vendor decides when your moat expires. We built CEXAI because that bothered us. It is an open-source AI brain -- typed knowledge, MIT-licensed, runs on {{STATS_RUNTIMES}} runtimes. Every conversation compiles into a peer-scored, version-controlled artifact in your own repo. Vendor switches become a YAML edit, not a migration project. {{REPO_URL}}."

Bumper line: "{{TAGLINE}}"
```

---

## CTA Bank (one CTA per channel; reuse for retargeting / paid)

| Channel | Primary CTA | Secondary CTA |
|---------|-------------|---------------|
| Twitter / X | `git clone {{REPO_URL}}` | "Star if you have ever lost a chat" |
| LinkedIn | "Read the whitepaper -- {{REPO_URL}}/blob/main/docs/WHITEPAPER.md" | "DM me if your stack feels rented" |
| Cold email | "Five minutes to first artifact -- reply if you want a walkthrough" | "Forward to your CTO" |
| Dev DM | "{{REPO_URL}}" | "ping me, will pair on first nucleus" |
| Podcast | "{{REPO_URL}} -- bring your own brain" | "MIT, no signup, no waitlist" |

---

## Brand Voice Constraints (N02 enforcement)

1. Every sub-template ends with exactly ONE CTA per unit (G4 gate).
2. Variant A leads with desire / aspiration; Variant B leads with pain / loss aversion (G5 gate).
3. Hook (first sentence) must create tension or curiosity within 12 words (G1 gate).
4. Forbidden phrases: "revolutionary", "next-generation", "unleash", "synergize", "leverage AI" (G3 gate).
5. Stats are conservative defaults; forks override via mustache vars.
6. JARVIS persona token is replaceable -- bootstrapped instances should swap in their own AI persona name without rewriting copy.

## Invocation Example

```bash
python _tools/cex_compile.py N02_marketing/P03_prompt/p03_pt_build_your_jarvis_campaign.md
# Then render with vars:
python _tools/cex_run.py render \
  --template p03_pt_build_your_jarvis_campaign \
  --var founder_name="Gato3" \
  --var company="GatoaoCubo3" \
  --var jarvis_persona="JARVIS" \
  --var repo_url="https://github.com/GatoaoCubo/cex"
```

## Companion Artifact

The investment thesis underneath this campaign lives in
`p01_kc_intelligence_as_asset_thesis.md`. Use that KC for objection handling
when a founder asks "but is this actually an asset?".
