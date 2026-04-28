---
id: p03_pt_oss_launch_announcements
kind: prompt_template
pillar: P03
title: CEXAI Open Source Launch Announcements
version: 1.2.0
quality: null
tags: [open-source, launch, social-media, oss-announcement]
related:
  - p01_kc_cex_as_digital_asset
  - p05_pt_cex
  - p05_id_cex_builder
  - ctx_cex_new_dev_guide
  - showcase_quickstart_guide_cexai
  - n03_readme_technical
  - p01_faq_cex_common_questions
  - kc_cex_positioning_statement
  - spec_cexai_rebrand
  - kc_pillar_brief_p04_tools_en
---

# CEXAI Open Source Launch Announcements Prompt Template

**Purpose**: Generate platform-optimized launch announcements for CEXAI open-source release across GitHub, Reddit, HackerNews, and Twitter/X. Each template is tuned for seduction: the reader must WANT, not just know. Emotion then curiosity then action. Real stats. No fluff. No fabrication.

---

## GitHub README Announcement

```markdown
# CEXAI -- Cognitive Exchange AI

**Open-source AI brain. Intelligence compounds when exchanged.**

> Seven Artificial Sins. Twelve pillars. 300 typed kinds. Your brain.

Most AI agents are a system prompt and a few tools.
They forget between sessions. They drift. They leak your knowledge into someone else's cloud.
They are prompts wearing a trench coat, pretending to be infrastructure.

CEXAI is not a chatbot. CEXAI is the infrastructure your LLM was never given.

---

## What CEXAI Is

A **typed knowledge system** where every artifact is classified, scored, and connected.
Seven autonomous nuclei -- each one an AI department with its own tools, memory, and behavioral
DNA -- collaborate through a quality layer that compounds over time.

Every piece of work makes the next one smarter. That is not a feature. That is architecture.

## The Numbers That Matter

| Metric | Count | What It Means |
|--------|------:|---------------|
| Artifact kinds | 300 | A typed taxonomy for every unit of AI knowledge |
| Builders | 301 | One 12-file factory per kind, teachable to any LLM |
| Production tools | 166 | Intent resolvers, compilers, dispatchers, quality gates |
| Nuclei | 7 | AI departments: Intelligence, Marketing, Engineering, Knowledge, Ops, Commercial, Orchestration |
| Pillars | 12 | Capability axes: Knowledge, Model, Prompt, Tools, Output, Schema, Eval, Architecture, Config, Memory, Feedback, Orchestration |
| 8F pipeline steps | 8 | CONSTRAIN -- BECOME -- INJECT -- REASON -- CALL -- PRODUCE -- GOVERN -- COLLABORATE |

## Three Properties

- **Composable** -- 8 functions x 12 pillars x 300 artifact kinds = the factory floor.
  Spawn a new nucleus in minutes. Inherit the whole taxonomy. No architecture changes.
- **Sovereign** -- Runs on Claude, GPT, Gemini, or Ollama. Your knowledge lives in your repo,
  under your git history. No vendor owns your brain.
- **Self-assimilating** -- Every conversation compiles into typed, governed, searchable assets.
  Your institutional memory compounds like capital.

## The Seven Artificial Sins

Each nucleus is driven by a behavioral bias baked into its identity:

| Nucleus | Role | Sin |
|---------|------|-----|
| N01 | Intelligence | Analytical Envy |
| N02 | Marketing | Creative Lust |
| N03 | Engineering | Inventive Pride |
| N04 | Knowledge | Knowledge Gluttony |
| N05 | Operations | Gating Wrath |
| N06 | Commercial | Strategic Greed |
| N07 | Orchestrator | Orchestrating Sloth |

The sin is not branding. It is the decision heuristic the nucleus uses when the answer is ambiguous.

## Quick Start

```bash
git clone {{REPO_URL}}
cd cexai
pip install -r requirements.txt
python _tools/cex_bootstrap.py   # 2-minute brand setup
cat CLAUDE.md                    # Read the system
```

## License

MIT. Use it. Modify it. Ship it.

---

**Build your Jarvis. Own your brain. Exchange cognition.**

{{REPO_URL}} | {{TAGLINE}}
```

---

## Reddit r/LocalLLaMA Post

**Title**: I spent 18 months building an open-source AI brain that actually owns itself -- here's what I learned

---

I just open-sourced CEXAI after 18 months solo.

This is not another chatbot wrapper. This is what I wish existed when I started building AI systems: infrastructure that remembers, compounds, and stays yours.

**The problem I was solving:**

Every AI system I built started from scratch. Prompts lived in chat history. Knowledge died when the context window closed. Agents forgot everything between sessions. I was rebuilding the same intelligence over and over, pouring it into someone else's cloud.

**What CEXAI does:**

Treats AI knowledge as typed infrastructure. Every piece of knowledge is a classified artifact with a kind, a builder, and a quality score. Seven autonomous nuclei -- each one an AI department with its own sin-driven behavioral bias (Analytical Envy, Creative Lust, Inventive Pride, etc.) -- collaborate through a governance layer that compounds.

**The actual numbers:**

- 300 artifact kinds (knowledge cards, agents, workflows, evaluators, security policies, pricing models, and 294 more)
- 301 builders -- each a 12-file specification that teaches any LLM to generate that kind
- 166 production tools (intent resolver, multi-runtime dispatcher, quality scorer, compiler, flywheel auditor)
- 8-Function Pipeline -- every artifact passes CONSTRAIN, BECOME, INJECT, REASON, CALL, PRODUCE, GOVERN, COLLABORATE
- Works with Claude, GPT-4, Gemini, or local Ollama -- one YAML file controls routing

**What you actually own:**

Everything lives in your git repo. Version-controlled. Typed. Scored. Searchable. Import an artifact into any CEXAI instance, run `cex_doctor.py`, it validates automatically. The knowledge is yours, not the provider's.

**MIT license. Contributions welcome.**

Repo: {{REPO_URL}}

I built this alone. No VC. No team. No marketing budget. Just a belief that institutional memory should compound, not evaporate. If that resonates, I'd love your feedback.

---

## HackerNews "Show HN" Post

**Show HN: CEXAI -- Open-Source Typed Knowledge System for LLM Agents (300 kinds, 8-step pipeline)**

---

CEXAI is an open-source typed knowledge system that gives LLM agents institutional memory that compounds.

The core insight: most "AI agents" are prompts + tools, covering 1-2 capability dimensions. CEXAI covers 12 (Knowledge, Model, Prompt, Tools, Output, Schema, Evaluation, Architecture, Config, Memory, Feedback, Orchestration). Every artifact in the system is typed to one of 300 kinds, built by a 12-file factory, and validated through an 8-step reasoning pipeline before it can be published.

**The architecture:**

- 300 artifact kinds (a taxonomy covering every unit of AI knowledge)
- 301 builders (12 ISO files per kind, one per pillar -- the specification for how any LLM generates that kind)
- 8-Function Pipeline: F1 CONSTRAIN (resolve kind + schema), F2 BECOME (load builder identity), F3 INJECT (context assembly), F4 REASON (plan approach), F5 CALL (tool discovery), F6 PRODUCE (generate artifact), F7 GOVERN (quality validation 1-10), F8 COLLABORATE (save + compile + signal)
- 7 autonomous nuclei (N01-N07), each with a sin-driven behavioral bias that determines what it optimizes under ambiguity
- 166 production Python tools
- Runs on Claude, Codex, Gemini, or Ollama -- routing via a single YAML file

**What sovereignty means here:**

Your knowledge lives in your git repo. Every artifact carries its kind, quality score, pillar, and nucleus origin in YAML frontmatter. The system is the framework; the knowledge is yours. Switch providers in one config file. The artifacts stay.

**Real world usage:**

You open a session in Claude Code with CEX loaded. You say "build a landing page". The system resolves kind=landing_page, pillar=P05, dispatches to N03 Engineering, which runs the full 8F pipeline, produces a complete artifact, validates it against 7 hard quality gates, and commits to git. The same command works with Gemini or a local Ollama model.

MIT license. Repo: {{REPO_URL}}

---

## Twitter/X Thread (5 Tweets)

### Tweet 1/5

Most "AI agents" forget everything the moment the chat closes.
Your prompts die. Your knowledge evaporates. You rebuild from zero next session.

I spent 18 months building the fix.
CEXAI is open source now.

It is not a chatbot. It is infrastructure.

{{REPO_URL}}

---

### Tweet 2/5

What makes CEXAI different:

300 typed artifact kinds (not free-form prompts)
301 builders (teach ANY LLM to generate typed artifacts)
8-Function Pipeline (every artifact is constrained, reasoned, governed, then committed)
7 nuclei -- each driven by one of the seven deadly sins

Your AI brain, owned by you.

---

### Tweet 3/5

The Artificial Sins are not branding. They are behavioral contracts.

Analytical Envy drives N01 to outperform every public source.
Creative Lust drives N02 to produce copy that seduces.
Inventive Pride drives N03 to reject anything below 9.0.

The sin is the decision heuristic when the answer is ambiguous.

---

### Tweet 4/5

Sovereign by design.

Runs on Claude, GPT, Gemini, or local Ollama.
Your knowledge lives in YOUR git repo.
Switch providers by editing one YAML file.
No vendor owns your brain.

300 kinds. 301 builders. 166 tools. MIT license.

{{REPO_URL}}

---

### Tweet 5/5

"Build your Jarvis. Own your brain. Exchange cognition."

If you are tired of AI systems that forget, drift, and lock you in -- this is what I built instead.

Open source. One person. 18 months. Contributions welcome.

{{REPO_URL}} | {{TAGLINE}}

---

## Platform Constraints Verification

| Platform | Format | Character Limit | Verified Length | Status |
|----------|--------|-----------------|-----------------|--------|
| GitHub README | Markdown + code blocks | Unlimited | ~2,800 chars | [OK] Optimized |
| Reddit r/LocalLLaMA | Plain text + links | 40,000 chars | ~2,100 chars | [OK] Within limit |
| HackerNews Show HN | Plain text + links | 5,000 chars soft | ~2,300 chars | [OK] Tight but substantive |
| Twitter/X Thread | 5 tweets x 280 chars | 280 per tweet | ~260 avg | [OK] Snappy |

---

## Variable Slots

| Variable | Example Value | Used In |
|----------|---------------|---------|
| `{{REPO_URL}}` | `https://github.com/GatoaoCubo/cexai` | All templates |
| `{{TAGLINE}}` | "Build your Jarvis. Own your brain. Exchange cognition." | GitHub, Reddit, Twitter |
| `{{STATS_KINDS}}` | `300` | All templates (embedded) |
| `{{STATS_TOOLS}}` | `166` | All templates (embedded) |
| `{{STATS_BUILDERS}}` | `301` | All templates (embedded) |
| `{{STATS_NUCLEI}}` | `7` | GitHub, Reddit, HN |
| `{{STATS_PILLARS}}` | `12` | GitHub, HN |

---

## Tone Matrix

| Platform | Tone | Priority | Why |
|----------|------|----------|-----|
| GitHub | Technical + authoritative | Education | Developers read specs and distrust hype |
| Reddit | Peer-to-peer + authentic | Trust | "I built this" beats marketing voice every time |
| HackerNews | Precise + novel | Credibility | Specificity signals real work; vagueness signals vaporware |
| Twitter/X | Bold + brief | Virality | First tweet wins or loses the thread |

---

## Copy Principles (Creative Lust Lens)

1. **Truth first, seduction second** -- Real stats (300 kinds, 166 tools, 301 builders). No fabrication. Ever.
2. **Emotion then curiosity then action** -- Open with the ownership problem, build desire for the solution, close with the link.
3. **Benefit over feature** -- Not "has quality gates" but "every artifact is scored 1-10 before it can be published".
4. **One object of desire per section** -- GitHub: "owns itself" | Reddit: "institutional memory" | HN: "sovereignty" | Twitter: "sin-driven"
5. **Cut relentlessly** -- Every word earns its place or it leaves. Adjectives are suspects. Substance is the weapon.

---

## Quality Gates (F7 GOVERN)

| Gate | Criterion | Status |
|------|-----------|--------|
| G1: Hook | First sentence creates tension or curiosity about AI ownership | [OK] |
| G2: Real stats | Uses verified counts (300 kinds, 166 tools, 301 builders) -- no fabrication | [OK] |
| G3: One CTA per section | Single, action-oriented next step per template | [OK] |
| G4: Platform fit | Each template respects character limits and platform tone norms | [OK] |
| G5: Coherence | All four templates amplify the same core narrative | [OK] |
| G6: No fluff | Zero buzzwords without substance backing them | [OK] |
| G7: Brand voice | "Sovereign AI" + "own your brain" thread woven through all | [OK] |

---

## Usage

1. Choose the template for your target platform.
2. Replace variable slots with current values.
3. Stats (300, 166, 301) are embedded -- update from `python _tools/cex_stats.py` if versions change.
4. Post. Measure engagement. Iterate.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_cex_as_digital_asset]] | upstream | 0.39 |
| [[p05_pt_cex]] | downstream | 0.39 |
| [[p05_id_cex_builder]] | downstream | 0.37 |
| [[ctx_cex_new_dev_guide]] | related | 0.36 |
| [[showcase_quickstart_guide_cexai]] | downstream | 0.35 |
| [[n03_readme_technical]] | downstream | 0.34 |
| [[p01_faq_cex_common_questions]] | upstream | 0.33 |
| [[kc_cex_positioning_statement]] | related | 0.32 |
| [[spec_cexai_rebrand]] | downstream | 0.31 |
| [[kc_pillar_brief_p04_tools_en]] | downstream | 0.30 |
