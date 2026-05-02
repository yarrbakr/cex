---
id: p05_id_cex_builder
kind: interactive_demo
8f: F6_produce
pillar: P05
title: "CEXAI Interactive Builder Demo -- From 5 Words to Knowledge Asset"
version: 1.1.0
created: 2026-04-18
updated: 2026-05-02
author: n02_marketing
nucleus: N02
domain: interactive-demo
quality: null
tags: [interactive-demo, cexai, builder-system, onboarding, conversion, show-dont-tell, artificial-sins, exchange]
sin_lens: Creative Lust
target_audience: "Technical founders, AI architects, senior devs evaluating CEX"
format: browser_or_terminal
estimated_completion_minutes: 8
steps: 5
tldr: "5-step interactive demo where the visitor RUNS CEXAI commands and sees real artifacts appear. No screenshots. No videos. The demo IS the product -- every step produces a real file the visitor can keep. Open-source AI brain powered by Artificial Sins."
keywords: [claude, pipeline, iso, frontmatter, artifact, prompt, variant, brand tone]
density_score: 0.87
related:
  - p05_pt_cex
  - kc_pillar_brief_p03_prompt_en
  - kc_pillar_brief_p02_model_en
  - kind-builder
  - sales_playbook_n06
---

# CEXAI Interactive Builder Demo

## Design Principle

The demo is not ABOUT CEXAI. The demo IS CEXAI.

Every step produces a real artifact in the visitor's local repo.
By the end, they have 5 files they didn't have 8 minutes ago.
The demo doesn't convince them -- the files do.

We are not showing a product. We are running an open-source AI brain.

## Prerequisites

```bash
git clone https://github.com/your-org/cex && cd cex
python --version  # 3.10+
pip install -r requirements.txt
```

**Setup time:** 3 minutes on fast internet. The validator tells you if anything is missing:

```bash
python _tools/cex_setup_validator.py
```

Expected: `[OK] 7/7 checks passed. CEXAI ready.`

If any fail, the validator tells you exactly what to install. No guessing.

## Step 1: Your First Artifact (2 minutes)

**What you will do:** Run one command. Get one professional artifact in your repo. Decide whether to keep reading.

**Command:**
```bash
claude --print "create a tagline for my AI infrastructure company"
```

**What happens inside (visible live in your terminal):**
```
F1 CONSTRAIN: kind=tagline, pillar=P03, max=512B
F2 BECOME:    tagline-builder loaded (12 ISOs). Creative Lust lens active.
F3 INJECT:    brand tone + 4 prior tagline examples. Template-First match: 68%
F4 REASON:    plan -- 3 variants (authority / provocation / aspiration)
F6 PRODUCE:   draft -- 512 bytes, 3 named variants
F7 GOVERN:    9.2 / 10. All hard gates passed.
F8:           saved to N02_marketing/P03_prompt/tagline_ai_infra.md
```

**Open the file:**
```bash
cat N02_marketing/P03_prompt/tagline_ai_infra.md
```

**What you see:** Proper YAML frontmatter. Three taglines, each with a different
strategic angle. Quality score. Cross-references to related artifacts. This is
not a chat response you have to remember to copy somewhere. It is a typed file
in your git history that will still be there in 2030.

**The question this step answers:** "Does this thing actually work, or is the
demo polished and the rest of it broken?"

**Answer:** You just ran it on your machine. The file is in your repo. You
decide -- and if the answer is no, the next two minutes save you the rest.

---

## Step 2: Scaling Up (2 minutes)

**What you'll do:** Run the same pipeline on a bigger kind. See the depth.

**Command:**
```bash
claude --print "create a press release announcing my AI platform launch"
```

**What happens:**
- F1 resolves `press_release` (P05) instead of tagline (P03)
- Different builder loads -- press-release-builder (12 ISOs, journalism-trained)
- Different quality gates -- inverted pyramid structure required, newsworthiness score
- Output: full press release (500-800 words) with dateline, quotes, boilerplate

**Open the file:**
```bash
cat N02_marketing/P05_output/press_release_ai_platform_launch.md
```

**What you see:**
```yaml
---
id: p05_pr_ai_platform_launch
kind: press_release
pillar: P05
quality: null
structure: inverted_pyramid
word_count: 623
---

FOR IMMEDIATE RELEASE
[Full press release body...]
```

**The question this step answers:** "Does the output match professional standards?"

**Compare the output to a real press release. It should hold up.**

---

## Step 3: The System Behind the Artifact (1 minute)

**What you'll do:** Peek inside the builder that just ran.

**Command:**
```bash
ls archetypes/builders/press-release-builder/
```

**What you see:**
```
bld_manifest_press_release.md     <- identity + routing
bld_instruction_press_release.md  <- 8F execution steps
bld_system_prompt_press_release.md <- the LLM's persona
bld_schema_press_release.md       <- validation schema
bld_examples_press_release.md     <- golden + anti-examples
bld_architecture_press_release.md <- how it fits in P05
bld_quality_gate_press_release.md <- the 7 hard gates
bld_collaboration_press_release.md <- how it signals completion
bld_config_press_release.md       <- effort, max_turns, permissions
bld_knowledge_card_press_release.md <- domain knowledge
bld_memory_press_release.md       <- what the builder remembers
bld_output_template_press_release.md <- the output structure
bld_tools_press_release.md        <- tools available during build
```

**The question this step answers:** "If I need to customize this, where do I go?"

**Answer:** 13 files. Each has one job. Open any of them and the role is clear.

```bash
cat archetypes/builders/press-release-builder/bld_quality_gate_press_release.md
```

You'll see exactly why your artifact passed or failed -- and what to change.

---

## Step 4: The Multi-Nucleus Moment (2 minutes)

**What you'll do:** Run a task that routes to a different nucleus. See the sin lens shift.

**Command:**
```bash
claude --print "analyze competitor pricing for enterprise AI platforms"
```

**What happens:**
- N07 receives, transmutes: kind=[[p01_kc_knowledge_card]], pillar=P01, nucleus=N01
- N01 (Analytical Envy) loads -- obsessive detail, source rigor, competitive hunger
- Output: structured research artifact, NOT marketing copy

**Compare the output to Step 1 (tagline) and Step 2 (press release):**

| Attribute | Step 1 (Tagline) | Step 2 (Press Release) | Step 4 (Research) |
|-----------|-----------------|----------------------|------------------|
| Nucleus | N02 (Creative Lust) | N02 (Creative Lust) | N01 (Analytical Envy) |
| Tone | Seductive | Journalistic | Rigorous |
| Output | 3 short variants | 600-word document | Structured data tables |
| Quality gate | Hook score >= 8 | Newsworthiness >= 7 | Source citation required |

**The question this step answers:** "Does this thing know the difference between marketing and research?"

**Answer:** Different sin. Different output. Same pipeline. You saw it run.

---

## Step 5: Making It Yours (1 minute)

**What you'll do:** Configure CEXAI for your brand. See personalization in action.

**Command:**
```bash
/init
```

**The system asks 6 questions:**
1. Company/brand name?
2. What do you do in one sentence?
3. Three core values?
4. Brand personality (formal/casual? technical/friendly)?
5. Ideal customer?
6. Revenue model?

**Your answers become brand_config.yaml.** From this moment, every artifact N02 generates
uses your voice, your values, your audience. Not a placeholder. Your actual brand.

**Test it:**
```bash
claude --print "create a tagline for my company"
```

**Compare to Step 1.** The tone shifts. The vocabulary shifts. The examples shift.
Same pipeline. Different brand. Your knowledge, your style, your repo.

---

## After the Demo

**What you now have:**
- 3 typed artifacts in your local repo (tagline, press release, research KC)
- Understanding of the 8F pipeline from watching it run
- Your brand configured and active
- A git history of your first CEXAI session

**What to do next:**

| If you want... | Run this |
|----------------|---------|
| Your first marketing campaign | `/build create campaign brief for [product]` |
| To understand the full system | `/mentor` |
| To deploy multiple artifacts at once | `/grid` |
| To plan a complex project | `/mission [goal]` |
| To see all 300 kinds | `python _tools/cex_query.py [term]` |

**The decision is simple:**

Your team is generating valuable AI knowledge every week. That knowledge either:
- **A)** evaporates after each conversation, every quarter, until the engineer who wrote the good prompts leaves and you start over;
- **B)** compounds in a typed, versioned, searchable AI brain that lives in your repo and gets sharper every time someone uses it.

CEXAI is option B. Open source. MIT-licensed. The demo just ran on your machine. The artifacts are already in your repo. The brand voice you set up is already encoded.

Intelligence compounds when exchanged. The only remaining question is: do you want it to keep happening, or do you want to come back next quarter and start over?

```bash
git add . && git commit -m "first CEXAI session -- $(date)"
```

That commit is the first entry in your AI brain. The next one happens the next time someone on your team types `/build`. Twelve months from now, this commit is the one you wish you had made twelve months earlier.

---

## Demo Quality Gates

| Gate | Standard |
|------|---------|
| Every step produces a real file | No step ends without a visible artifact |
| No external dependencies during steps 1-4 | Demo works offline after clone |
| Step 5 customization is immediate | /init output is visible in the next build |
| Failure states are handled | If a command fails, error message is clear |
| Total runtime <= 8 minutes | A visitor who runs all 5 steps in 8 minutes or less |

## Anti-Patterns (Blocked)

- Any step that ends without a visible artifact
- Explaining CEXAI architecture without running a command
- Screenshots of output instead of live terminal
- Steps that require network calls after initial setup
- Any "wait while this downloads..." longer than 10 seconds

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p05_pt_cex]] | related | 0.37 |
| [[kc_pillar_brief_p03_prompt_en]] | upstream | 0.34 |
| [[kc_pillar_brief_p02_model_en]] | upstream | 0.30 |
| [[kind-builder]] | downstream | 0.28 |
| [[sales_playbook_n06]] | upstream | 0.27 |
