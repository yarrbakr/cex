---
id: kc_ep10_build_jarvis
kind: knowledge_card
pillar: P01
nucleus: n04
title: "Build Your JARVIS -- Getting Started Reference"
version: 1.0.0
created: "2026-04-29"
updated: "2026-04-29"
author: knowledge-card-builder
domain: getting_started
course: cexai_video_series
quality: null
tags: [knowledge_card, video_series, companion, cexai, jarvis, quickstart, capstone, getting_started, certification]
tldr: "Three commands, five minutes, first governed artifact. This capstone reference maps all 9 CEXAI building blocks, gives the growth projection from Day 1 to Month 3, and points to the Architect certification path."
when_to_use: "After watching Ep10 -- to execute the quick-start, understand the 9 building blocks summary, and plan your growth trajectory."
keywords: [jarvis, quickstart, getting started, cexai setup, first artifact, 9 building blocks, certification, architect tier, growth projection]
long_tails:
  - how to get started with cexai in 5 minutes
  - what are the 9 building blocks of cexai
  - how to become a cexai architect
axioms:
  - "ALWAYS run the 3-command quickstart first -- the full 8F pipeline fires automatically."
  - "NEVER build from zero -- clone the repo, every builder ISO and validator is already there."
linked_artifacts:
  primary: null
  related: [ep10_driver_build_jarvis, kc_ep01_what_is_cexai, kc_ep02_8f_pipeline, kc_ep09_multi_runtime, p07_cc_video_series]
density_score: null
data_source: "docs/WHITEPAPER.md Section 7.8 + Section 8; curriculum_video_series.md"
related:
  - kc_ep01_what_is_cexai
  - kc_ep02_8f_pipeline
  - kc_ep06_cli_tools
  - kc_ep09_multi_runtime
  - p07_cc_video_series
---

# Build Your JARVIS -- Getting Started Reference

## Quick Reference

```yaml
topic: CEXAI capstone -- from concept to running AI brain
scope: Quickstart checklist, 9 building blocks, growth projection, certification path
owner: n04 (Knowledge)
criticality: critical
episode: Ep10 -- Build Your JARVIS (Capstone)
```

## What JARVIS Means Here

JARVIS is the analogy: a private AI brain that knows your business, talks your language, and compounds with every use. The difference from Stark's JARVIS: you build it from typed, governed, open-source infrastructure. The brain is yours. The providers are interchangeable fuel.

## Quick-Start Checklist

Three commands. Five minutes. First governed artifact:

```bash
# 1. Clone the repo
git clone https://github.com/GatoaoCubo/cex.git && cd cex

# 2. Install dependencies
pip install -r requirements.txt

# 3. Produce your first governed artifact
python _tools/cex_8f_runner.py "create knowledge card about <your topic>" --execute
```

**What command 3 does automatically (the full 8F pipeline fires):**

| Step | Action |
|------|--------|
| F1 CONSTRAIN | Resolves kind=knowledge_card, pillar=P01, schema loaded |
| F2 BECOME | Loads knowledge-card-builder (12 ISO files) |
| F3 INJECT | Retrieves similar artifacts via TF-IDF; assembles context |
| F4 REASON | Plans sections and approach |
| F5 CALL | Tools ready; similar artifacts scanned |
| F6 PRODUCE | Generates artifact with frontmatter + structured body |
| F7 GOVERN | Validates against 6 hard gates; structural score computed |
| F8 COLLABORATE | Saves to correct pillar directory; compiles to YAML; commits to git |

**Validate independently:**

```bash
python _tools/cex_doctor.py <path-to-artifact>
```

No configuration required for the first experience. `cex_bootstrap.py` configures brand identity when ready to customize.

## The 9 Building Blocks

| # | Block | What It Does | Learned In |
|---|-------|-------------|------------|
| 1 | **8F Pipeline** | Mandatory 8-function reasoning on every task | Ep02 |
| 2 | **12 Pillars** | Taxonomy organizing all 300+ artifact kinds by domain | Ep03 |
| 3 | **Kinds (300+)** | Atomic artifact contracts -- the vocabulary of typed knowledge | Ep04 |
| 4 | **Nuclei (7)** | Specialized AI departments, each with a sin lens optimization bias | Ep05 |
| 5 | **CLI Toolchain** | 150+ zero-token tools for validation, compilation, retrieval, scoring | Ep06 |
| 6 | **Git as Intelligence** | Every commit = deposit; repository = balance sheet | Ep07 |
| 7 | **Exchange** | Typed artifacts trade like npm packages; knowledge compounds cross-repo | Ep08 |
| 8 | **Multi-Runtime** | 4 providers, same artifacts, zero lock-in; one YAML line to switch | Ep09 |
| 9 | **Your JARVIS** | The composed system: all 8 blocks working together as your AI brain | Ep10 |

## Growth Projection

```
Day 1    |  1 artifact  -- First knowledge card produced
Week 1   | 20 artifacts -- First nucleus taking shape
Month 1  | 100 artifacts -- Cross-pillar references emerging
Month 3  | 500 artifacts -- Context-aware; system knows your business
```

At 500 artifacts:
- Cross-reference density begins compounding (each new artifact enriches all prior context)
- Retrieval becomes meaningful (TF-IDF finds highly relevant prior work)
- The brain "knows" your business better than a new hire
- Exchange liquidity: enough volume to list bundles with real buyer value

## Key Commands Reference

| Command | What It Does |
|---------|-------------|
| `python _tools/cex_8f_runner.py "intent" --execute` | Run full 8F pipeline to produce 1 artifact |
| `python _tools/cex_doctor.py <path>` | Validate artifact against all gates |
| `python _tools/cex_compile.py <path>` | Compile .md to .yaml, update index |
| `python _tools/cex_retriever.py "query"` | Find similar artifacts (TF-IDF) |
| `python _tools/cex_evolve.py --sweep` | Batch-improve all artifacts (0 tokens) |
| `python _tools/cex_bootstrap.py` | Configure brand identity (2 min) |
| `bash _spawn/dispatch.sh solo n03 "task"` | Dispatch 1 nucleus for a task |
| `bash _spawn/dispatch.sh grid MISSION` | Dispatch up to 6 nuclei in parallel |

## Certification Path (Architect Tier)

| Step | Requirement | Tool |
|------|-------------|------|
| 1. Complete all 10 episodes | 100% watch + checkpoint pass | Platform tracker |
| 2. Submit capstone artifact | kind=agent + 8F trace visible | cex_compile.py |
| 3. Peer review pass | 2 Architect peers, rubric >= 8.0 | cex_score.py |
| 4. Council review (optional) | Cross-provider consensus >= 8.5 | F7c COUNCIL |
| 5. Certificate issued | Signed artifact + git tag | cex_compile.py --certify |

Certification is version-locked to CEXAI v1.x. Re-certification required on major version bump.

## What JARVIS Looks Like at Month 3

- 500+ typed artifacts in git, organized across 12 pillars
- Nuclei (N01-N07) producing specialized work in their domains
- Autonomous overnight improvement running (`overnight.ps1`)
- Exchange-ready bundles listed for your vertical
- Quality gate enforcing >= 8.0 on every artifact automatically
- Zero vendor lock-in: swap providers by editing one YAML file

## Key Terms

| Term | Meaning |
|------|---------|
| JARVIS | Your private typed AI brain -- proprietary, governed, appreciating |
| 8F pipeline | Mandatory 8-function reasoning on every task (F1 CONSTRAIN -> F8 COLLABORATE) |
| capstone | Ep10 exercise: wire 8F + nuclei + multi-runtime end-to-end |
| Architect tier | Highest curriculum tier; requires peer review + council; earns certificate |
| cex_bootstrap.py | Brand configuration tool; runs in 2 minutes; personalizes all nucleus output |
| kind=agent | The capstone artifact type; proves ability to define a governed AI role |

## Further Reading

| Artifact | Why |
|----------|-----|
| [[ep10_driver_build_jarvis]] | Full Ep10 roteiro with capstone exercise script |
| [[p07_cc_video_series]] | Full curriculum map with all gates and certification steps |
| [[kc_ep01_what_is_cexai]] | Return to the frame: what you are building and why |
| [[kc_ep02_8f_pipeline]] | The pipeline you just used -- understand it deeply |

Repo: https://github.com/GatoaoCubo/cex

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[kc_ep01_what_is_cexai]] | sibling (capstone closes loop) | 0.45 |
| [[kc_ep02_8f_pipeline]] | upstream | 0.42 |
| [[p07_cc_video_series]] | upstream | 0.40 |
| [[kc_ep06_cli_tools]] | related | 0.35 |
| [[kc_ep09_multi_runtime]] | related | 0.33 |
