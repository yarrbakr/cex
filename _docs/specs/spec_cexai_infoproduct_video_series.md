---
id: spec_cexai_infoproduct_video_series
kind: constraint_spec
pillar: P06
title: "Spec -- CEXAI Infoproduct Video Series (30 Roteiros, 97 Artifacts, 6 Waves)"
version: 2.0.0
created: "2026-04-29"
updated: "2026-04-29"
author: n07_orchestrator
domain: infoproduct
quality_target: 9.0
status: SPEC
scope: n04 + n02 + n06 + n03 + n01 + n05
depends_on:
  - spec_courses_driver_tier
  - spec_infoproduct_media_scale
  - p11_cm_cexai_monetization
tags: [spec, infoproduct, video, roteiro, course, monetization, youtube, education]
tldr: "30 video roteiros (10 ep x 3 tiers), 97 artifacts, 6 waves. Atomic unit = 10-min script."
density_score: 0.95
related:
  - kc_cex_positioning_statement
  - spec_cexai_rebrand
  - p01_kc_cex_as_digital_asset
  - spec_courses_driver_tier
  - kc_cex_positioning_analysis
  - mental_model_cex_architecture
  - p05_pt_cex
  - tpl_outreach_messages
  - kc_pillar_brief_p04_tools_en
  - p05_id_cex_builder
---

# CEXAI Infoproduct Video Series

## Problem

CEXAI has 300+ kinds, 8F pipeline, 12 pillars, 7 nuclei, 150+ tools, a whitepaper, and full documentation. Zero video content exists. The monetization strategy (Phase 2: $358K Y1 from infoproducts) depends on visual educational content. The whitepaper (`docs/WHITEPAPER.md`) proves the system works and supplies the intellectual foundation -- video teaches people to use it.

Gaps: no video scripts, no visual storyboards, no curriculum map, no EN-first video content, existing PT-BR driver modules cannot be filmed directly.

## Vision

30 roteiros (10 episodes x 3 audience tiers). Each a 10-minute self-contained video script. Per episode: roteiro + storyboard + companion KC + YouTube copy = 4 artifacts. 97 total artifacts across 6 waves.

## Source of Truth

The **WHITEPAPER** (`docs/WHITEPAPER.md`, 1806 lines, 8 sections + 8 appendices) is the intellectual backbone. Every roteiro draws from it:

| Episode | WHITEPAPER Section | Appendix |
|---------|-------------------|----------|
| Ep01 What is CEXAI | Section 1 (Introduction) + Section 2 (Architecture) | A (Statistics) |
| Ep02 8F Pipeline | Section 3 (8F Protocol) | D (Technical Architecture) |
| Ep03 12 Pillars | Section 4 (12 Pillars) | D (Technical Architecture) |
| Ep04 Kinds | Section 5 (Kind System) | E (Glossary & FAQ) |
| Ep05 Nuclei | Section 2.2 (Nucleus Architecture) | C (N02 Messaging) |
| Ep06 CLI Tools | Section 6 (Toolchain) | D (CLI Transcripts) |
| Ep07 Git = Intelligence | Section 7.7 (Exchange Vision) | G (Business Case) |
| Ep08 Exchange | Section 7.7-7.8 | G (Business Case) |
| Ep09 Multi-Runtime | Section 7.1 (Runtime Sovereignty) | F (Reproducibility) |
| Ep10 Build Your JARVIS | Section 8 (Conclusion) | H (Orchestration) |

Additional sources: `pitch_deck_intelligence_as_asset.md` (talk tracks), `kc_intelligence_as_asset.md` (valuation), `p11_cm_exchange_marketplace.md` (marketplace economics).

## Decisions (senior dev defaults)

| Decision | Value | Rationale |
|----------|-------|-----------|
| Language | EN primary | Global audience, repo is EN |
| Format | video_10min (course_module variant) | No new kind (taxonomy hygiene) |
| Monetization | Driver=FREE, Mechanic=$49-99, Architect=$299-999 | p11_cm_cexai_monetization tiers |
| Analogy set | Driver: car/bible/game; Mechanic: factory/technical; Architect: enterprise/city | Existing lens KCs |
| Duration | 10 min strict (~1,500 words) | YouTube optimal |
| Platform | YouTube primary, NotebookLM audio, Marp slides | Proven pipeline |

## Episode Map

| Ep | Core Concept | Driver Title | Mechanic Title | Architect Title |
|----|-------------|-------------|----------------|-----------------|
| 01 | What is CEXAI | "Your AI Brain" | "Typed Knowledge Layer" | "Infrastructure for Governed AI" |
| 02 | 8F Pipeline | "How AI Thinks For You" | "8 Functions, Every Time" | "Mandatory Reasoning Protocol" |
| 03 | 12 Pillars | "12 Drawers for Everything" | "12-Pillar Domain Model" | "Convention Over Configuration" |
| 04 | Kinds (300+) | "Labels That Make AI Smart" | "Typed Artifacts at Scale" | "The Taxonomy Moat" |
| 05 | Nuclei (7 Sins) | "7 Experts, 7 Personalities" | "Multi-Agent Sin Lenses" | "Nucleus Architecture" |
| 06 | CLI Tools | "Talk to Your Brain" | "150+ CLI Commands" | "Tool Composition Pipeline" |
| 07 | Git = Intelligence | "Every Save Makes You Smarter" | "Commit = Persist Knowledge" | "Intelligence-as-Asset Thesis" |
| 08 | Exchange (X) | "Trade Your AI's Knowledge" | "Marketplace for Typed Artifacts" | "Collective Cognition Protocol" |
| 09 | Multi-Runtime | "Works Everywhere" | "Claude/GPT/Gemini/Ollama" | "Runtime Sovereignty" |
| 10 | Build Your JARVIS | "Your AI, Your Rules" | "From Zero to AI Brain" | "Enterprise Deployment" |

## Roteiro Template (timing structure)

```
[0:00-0:30]  HOOK         -- "What if..." + emotional pain point       (~75w)
[0:30-1:30]  PROBLEM      -- Failure mode + cost without this concept  (~200w)
[1:30-3:00]  CONCEPT      -- Core idea via tier-appropriate analogy    (~250w)
[3:00-5:00]  DEMO         -- Terminal / diagram / before-after         (~300w)
[5:00-7:00]  DEEP DIVE    -- Connection to CEXAI system + cross-ep     (~300w)
[7:00-8:30]  EXERCISE     -- "Try this now" (1 command / 1 insight)    (~200w)
[8:30-9:30]  RECAP        -- 3 bullets: learned / matters / next       (~100w)
[9:30-10:00] CTA          -- Subscribe + next ep + repo link           (~75w)
```

Total: ~1,500 words. Tolerance: 1,350-1,650.

---

## Artifacts

### Wave 0: Infrastructure (N07, 3 artifacts)

| # | Action | Path | Kind | Size | Notes |
|---|--------|------|------|------|-------|
| 1 | CREATE | `_courses/video_series/curriculum_video_series.md` | curriculum_config | 9KB | DONE (builder completed) |
| 2 | CREATE | `_docs/specs/spec_cexai_infoproduct_video_series.md` | constraint_spec | 12KB | THIS FILE |
| 3 | CREATE | `_courses/video_series/driver/ep01_what_is_cexai.md` | course_module | 5KB | Template-setting roteiro (building) |

### Wave 1: Driver Tier Ep 01-05 (N04 + N02, 20 artifacts)

**N04: 5 roteiros + 5 companion KCs**

| # | Action | Path | Kind | Size | Seed |
|---|--------|------|------|------|------|
| 4 | VERIFY | `_courses/video_series/driver/ep01_what_is_cexai.md` | course_module | 5KB | W0 output |
| 5 | CREATE | `_courses/video_series/driver/ep02_8f_pipeline.md` | course_module | 5KB | `_courses/driver/01_structured_thinking.md` |
| 6 | CREATE | `_courses/video_series/driver/ep03_twelve_pillars.md` | course_module | 5KB | `_courses/driver/03_twelve_pillars.md` |
| 7 | CREATE | `_courses/video_series/driver/ep04_kinds.md` | course_module | 5KB | `_courses/driver/04_naming_things.md` |
| 8 | CREATE | `_courses/video_series/driver/ep05_nuclei.md` | course_module | 5KB | `_courses/driver/02_seven_sins.md` |
| 9 | CREATE | `_courses/video_series/companion_kc/kc_ep01_what_is_cexai.md` | knowledge_card | 3KB | WHITEPAPER S1-S2 |
| 10 | CREATE | `_courses/video_series/companion_kc/kc_ep02_8f_pipeline.md` | knowledge_card | 3KB | WHITEPAPER S3 |
| 11 | CREATE | `_courses/video_series/companion_kc/kc_ep03_twelve_pillars.md` | knowledge_card | 3KB | WHITEPAPER S4 |
| 12 | CREATE | `_courses/video_series/companion_kc/kc_ep04_kinds.md` | knowledge_card | 3KB | WHITEPAPER S5 |
| 13 | CREATE | `_courses/video_series/companion_kc/kc_ep05_nuclei.md` | knowledge_card | 3KB | WHITEPAPER S2.2 |

**N02: 5 storyboards + 5 YouTube copy sets**

| # | Action | Path | Kind | Size | Notes |
|---|--------|------|------|------|-------|
| 14 | CREATE | `_courses/video_series/storyboards/sb_ep01_what_is_cexai.md` | diagram | 3KB | Visual direction |
| 15 | CREATE | `_courses/video_series/storyboards/sb_ep02_8f_pipeline.md` | diagram | 3KB | 8F flow animation |
| 16 | CREATE | `_courses/video_series/storyboards/sb_ep03_twelve_pillars.md` | diagram | 3KB | 12-pillar grid |
| 17 | CREATE | `_courses/video_series/storyboards/sb_ep04_kinds.md` | diagram | 3KB | Taxonomy tree |
| 18 | CREATE | `_courses/video_series/storyboards/sb_ep05_nuclei.md` | diagram | 3KB | 7 sins wheel |
| 19 | CREATE | `_courses/video_series/youtube/yt_ep01_what_is_cexai.md` | prompt_template | 2KB | Title/desc/tags/thumbnail |
| 20 | CREATE | `_courses/video_series/youtube/yt_ep02_8f_pipeline.md` | prompt_template | 2KB | SEO copy |
| 21 | CREATE | `_courses/video_series/youtube/yt_ep03_twelve_pillars.md` | prompt_template | 2KB | SEO copy |
| 22 | CREATE | `_courses/video_series/youtube/yt_ep04_kinds.md` | prompt_template | 2KB | SEO copy |
| 23 | CREATE | `_courses/video_series/youtube/yt_ep05_nuclei.md` | prompt_template | 2KB | SEO copy |

### Wave 2: Driver Tier Ep 06-10 (N04 + N02 + N06, 20 artifacts)

**N04: 5 roteiros + 5 companion KCs**

| # | Action | Path | Kind | Size | Seed |
|---|--------|------|------|------|------|
| 24 | CREATE | `_courses/video_series/driver/ep06_cli_tools.md` | course_module | 5KB | WHITEPAPER S6 |
| 25 | CREATE | `_courses/video_series/driver/ep07_git_intelligence.md` | course_module | 5KB | `pitch_deck_*.md` slide 5 |
| 26 | CREATE | `_courses/video_series/driver/ep08_exchange.md` | course_module | 5KB | `pitch_deck_*.md` slide 6 |
| 27 | CREATE | `_courses/video_series/driver/ep09_multi_runtime.md` | course_module | 5KB | WHITEPAPER S7.1 |
| 28 | CREATE | `_courses/video_series/driver/ep10_build_jarvis.md` | course_module | 5KB | WHITEPAPER S8 |
| 29 | CREATE | `_courses/video_series/companion_kc/kc_ep06_cli_tools.md` | knowledge_card | 3KB | WHITEPAPER S6 |
| 30 | CREATE | `_courses/video_series/companion_kc/kc_ep07_git_intelligence.md` | knowledge_card | 3KB | `kc_intelligence_as_asset.md` |
| 31 | CREATE | `_courses/video_series/companion_kc/kc_ep08_exchange.md` | knowledge_card | 3KB | `p11_cm_exchange_marketplace.md` |
| 32 | CREATE | `_courses/video_series/companion_kc/kc_ep09_multi_runtime.md` | knowledge_card | 3KB | WHITEPAPER App F |
| 33 | CREATE | `_courses/video_series/companion_kc/kc_ep10_build_jarvis.md` | knowledge_card | 3KB | QUICKSTART.md |

**N02: 5 storyboards + 5 YouTube copy sets**

| # | Action | Path | Kind | Size |
|---|--------|------|------|------|
| 34 | CREATE | `_courses/video_series/storyboards/sb_ep06_cli_tools.md` | diagram | 3KB |
| 35 | CREATE | `_courses/video_series/storyboards/sb_ep07_git_intelligence.md` | diagram | 3KB |
| 36 | CREATE | `_courses/video_series/storyboards/sb_ep08_exchange.md` | diagram | 3KB |
| 37 | CREATE | `_courses/video_series/storyboards/sb_ep09_multi_runtime.md` | diagram | 3KB |
| 38 | CREATE | `_courses/video_series/storyboards/sb_ep10_build_jarvis.md` | diagram | 3KB |
| 39 | CREATE | `_courses/video_series/youtube/yt_ep06_cli_tools.md` | prompt_template | 2KB |
| 40 | CREATE | `_courses/video_series/youtube/yt_ep07_git_intelligence.md` | prompt_template | 2KB |
| 41 | CREATE | `_courses/video_series/youtube/yt_ep08_exchange.md` | prompt_template | 2KB |
| 42 | CREATE | `_courses/video_series/youtube/yt_ep09_multi_runtime.md` | prompt_template | 2KB |
| 43 | CREATE | `_courses/video_series/youtube/yt_ep10_build_jarvis.md` | prompt_template | 2KB |

### Wave 3: Mechanic Tier Ep 01-10 (N03 + N04, 20 artifacts)

**N04: 10 developer-depth roteiros**

| # | Action | Path | Kind | Size | Notes |
|---|--------|------|------|------|-------|
| 44 | CREATE | `_courses/video_series/mechanic/ep01_what_is_cexai.md` | course_module | 6KB | Schema + kinds_meta.json |
| 45 | CREATE | `_courses/video_series/mechanic/ep02_8f_pipeline.md` | course_module | 6KB | F1-F8 code walkthrough |
| 46 | CREATE | `_courses/video_series/mechanic/ep03_twelve_pillars.md` | course_module | 6KB | _schema.yaml anatomy |
| 47 | CREATE | `_courses/video_series/mechanic/ep04_kinds.md` | course_module | 6KB | Builder ISOs deep dive |
| 48 | CREATE | `_courses/video_series/mechanic/ep05_nuclei.md` | course_module | 6KB | nucleus_def + boot |
| 49 | CREATE | `_courses/video_series/mechanic/ep06_cli_tools.md` | course_module | 6KB | doctor + compile + run |
| 50 | CREATE | `_courses/video_series/mechanic/ep07_git_intelligence.md` | course_module | 6KB | cex_evolve.py + hooks |
| 51 | CREATE | `_courses/video_series/mechanic/ep08_exchange.md` | course_module | 6KB | Marketplace API flow |
| 52 | CREATE | `_courses/video_series/mechanic/ep09_multi_runtime.md` | course_module | 6KB | nucleus_models.yaml + router |
| 53 | CREATE | `_courses/video_series/mechanic/ep10_build_jarvis.md` | course_module | 6KB | /mission end-to-end |

**N03: 10 CLI demo scripts**

| # | Action | Path | Kind | Size | Notes |
|---|--------|------|------|------|-------|
| 54 | CREATE | `_courses/video_series/demos/demo_ep01_intro.md` | few_shot_example | 3KB | cex_doctor + git log |
| 55 | CREATE | `_courses/video_series/demos/demo_ep02_8f.md` | few_shot_example | 3KB | cex_8f_runner.py |
| 56 | CREATE | `_courses/video_series/demos/demo_ep03_pillars.md` | few_shot_example | 3KB | ls P{01-12}*/ |
| 57 | CREATE | `_courses/video_series/demos/demo_ep04_kinds.md` | few_shot_example | 3KB | cex_run.py discover |
| 58 | CREATE | `_courses/video_series/demos/demo_ep05_nuclei.md` | few_shot_example | 3KB | dispatch.sh solo |
| 59 | CREATE | `_courses/video_series/demos/demo_ep06_cli.md` | few_shot_example | 3KB | 5 tools chained |
| 60 | CREATE | `_courses/video_series/demos/demo_ep07_git.md` | few_shot_example | 3KB | cex_evolve.py sweep |
| 61 | CREATE | `_courses/video_series/demos/demo_ep08_exchange.md` | few_shot_example | 3KB | exchange list mock |
| 62 | CREATE | `_courses/video_series/demos/demo_ep09_runtime.md` | few_shot_example | 3KB | --model swap |
| 63 | CREATE | `_courses/video_series/demos/demo_ep10_jarvis.md` | few_shot_example | 3KB | Full /mission |

### Wave 4: Architect Tier Ep 01-10 (N01 + N04 + N06, 30 artifacts)

**N04: 10 CTO-depth roteiros**

| # | Action | Path | Kind | Size |
|---|--------|------|------|------|
| 64 | CREATE | `_courses/video_series/architect/ep01_what_is_cexai.md` | course_module | 7KB |
| 65 | CREATE | `_courses/video_series/architect/ep02_8f_pipeline.md` | course_module | 7KB |
| 66 | CREATE | `_courses/video_series/architect/ep03_twelve_pillars.md` | course_module | 7KB |
| 67 | CREATE | `_courses/video_series/architect/ep04_kinds.md` | course_module | 7KB |
| 68 | CREATE | `_courses/video_series/architect/ep05_nuclei.md` | course_module | 7KB |
| 69 | CREATE | `_courses/video_series/architect/ep06_cli_tools.md` | course_module | 7KB |
| 70 | CREATE | `_courses/video_series/architect/ep07_git_intelligence.md` | course_module | 7KB |
| 71 | CREATE | `_courses/video_series/architect/ep08_exchange.md` | course_module | 7KB |
| 72 | CREATE | `_courses/video_series/architect/ep09_multi_runtime.md` | course_module | 7KB |
| 73 | CREATE | `_courses/video_series/architect/ep10_build_jarvis.md` | course_module | 7KB |

**N01: 10 competitive positioning briefs**

| # | Action | Path | Kind | Size | Notes |
|---|--------|------|------|------|-------|
| 74 | CREATE | `_courses/video_series/research/r_ep01_landscape.md` | knowledge_card | 3KB | vs ChatGPT/Notion/Obsidian |
| 75 | CREATE | `_courses/video_series/research/r_ep02_pipeline.md` | knowledge_card | 3KB | vs DSPy/LangGraph/CrewAI |
| 76 | CREATE | `_courses/video_series/research/r_ep03_architecture.md` | knowledge_card | 3KB | vs monolithic frameworks |
| 77 | CREATE | `_courses/video_series/research/r_ep04_taxonomy.md` | knowledge_card | 3KB | 300+ kinds = 3yr moat |
| 78 | CREATE | `_courses/video_series/research/r_ep05_agents.md` | knowledge_card | 3KB | Sin lens vs role prompts |
| 79 | CREATE | `_courses/video_series/research/r_ep06_tooling.md` | knowledge_card | 3KB | CLI vs GUI paradigms |
| 80 | CREATE | `_courses/video_series/research/r_ep07_asset.md` | knowledge_card | 3KB | AI brain valuation |
| 81 | CREATE | `_courses/video_series/research/r_ep08_markets.md` | knowledge_card | 3KB | npm/HuggingFace comp |
| 82 | CREATE | `_courses/video_series/research/r_ep09_lock_in.md` | knowledge_card | 3KB | Migration cost analysis |
| 83 | CREATE | `_courses/video_series/research/r_ep10_enterprise.md` | knowledge_card | 3KB | Enterprise AI cases |

**N06: 10 commercial CTAs**

| # | Action | Path | Kind | Size | Notes |
|---|--------|------|------|------|-------|
| 84 | CREATE | `_courses/video_series/commercial/cta_ep01.md` | prompt_template | 2KB | free -> starter |
| 85 | CREATE | `_courses/video_series/commercial/cta_ep02.md` | prompt_template | 2KB | 8F course $199 |
| 86 | CREATE | `_courses/video_series/commercial/cta_ep03.md` | prompt_template | 2KB | 12P course $299 |
| 87 | CREATE | `_courses/video_series/commercial/cta_ep04.md` | prompt_template | 2KB | Taxonomy mastery |
| 88 | CREATE | `_courses/video_series/commercial/cta_ep05.md` | prompt_template | 2KB | Nucleus workshop $499 |
| 89 | CREATE | `_courses/video_series/commercial/cta_ep06.md` | prompt_template | 2KB | CLI certification |
| 90 | CREATE | `_courses/video_series/commercial/cta_ep07.md` | prompt_template | 2KB | Consulting hook |
| 91 | CREATE | `_courses/video_series/commercial/cta_ep08.md` | prompt_template | 2KB | Exchange early access |
| 92 | CREATE | `_courses/video_series/commercial/cta_ep09.md` | prompt_template | 2KB | Migration service |
| 93 | CREATE | `_courses/video_series/commercial/cta_ep10.md` | prompt_template | 2KB | Bootcamp $799 |

### Wave 5: Media Pipeline (N05, batch)

| # | Action | Path | Kind | Notes |
|---|--------|------|------|-------|
| 94 | RUN | `cex_media_produce.py --format audio` x 30 | compiled | NotebookLM sources |
| 95 | RUN | `cex_media_produce.py --format ppt` x 30 | compiled | Marp slide decks |
| 96 | RUN | NotebookLM batch upload (10 notebooks) | external | 3 tiers per notebook |
| 97 | CREATE | `_courses/video_series/distribution_checklist.md` | checklist | 2KB |

## Summary

| Wave | Count | Nuclei | Depends On |
|------|------:|--------|-----------|
| W0 | 3 | N07 | None |
| W1 | 20 | N04 (10) + N02 (10) | W0 |
| W2 | 20 | N04 (10) + N02 (10) | W1 |
| W3 | 20 | N04 (10) + N03 (10) | W2 |
| W4 | 30 | N04 (10) + N01 (10) + N06 (10) | W3 |
| W5 | 4 | N05 | W4 |
| **Total** | **97** | **6 nuclei** | |

## Quality Gates

| Gate | Check | Threshold |
|------|-------|-----------|
| H_M1 | Word count | 1,350-1,650 words |
| H_M2 | 8 timing sections present | 8/8 required |
| H_M3 | [VISUAL:] tags in DEMO | >= 3 cues |
| H_M4 | Zero undefined jargon (Driver) | 0 violations |
| H_M5 | CLI codeblock in DEMO (Mechanic) | >= 1 block |
| H_M6 | ROI/competitive data (Architect) | >= 1 table |
| H_M7 | Cross-episode tease | >= 1 forward ref |
| H_M8 | CTA references next episode | exact match |
| H_M9 | Companion KC exists | valid path |
| H_M10 | Frontmatter: format: video_10min | present |

## Content Reuse Map

| Existing Asset | Ep | How |
|----------------|-----|-----|
| `_courses/driver/01_structured_thinking.md` | 02 | 8-step analogy seed |
| `_courses/driver/02_seven_sins.md` | 05 | Sin personality seed |
| `_courses/driver/03_twelve_pillars.md` | 03 | 12-drawer analogy seed |
| `_courses/driver/04_naming_things.md` | 04 | Taxonomy = findability |
| `docs/WHITEPAPER.md` | ALL | Intellectual backbone (see table above) |
| `pitch_deck_intelligence_as_asset.md` | 07-08 | Talk tracks + valuation |
| `kc_intelligence_as_asset.md` | 07 | ASC 350 / IAS 38 |
| `p11_cm_exchange_marketplace.md` | 08 | Take rates, royalties |
| `N00_genesis/boot/mentor_context.md` | ALL | 257K vocabulary reference |
| `spec_infoproduct_media_scale.md` | W5 | Media pipeline commands |

## Revenue Alignment

| Tier | Infoproduct (from p11_cm) | Price | Y1 Target |
|------|--------------------------|------:|:---------:|
| Driver (FREE) | YouTube lead magnet | $0 | 70K views |
| Mechanic | 8F Fundamentals + Nucleus Engineering | $199-499 | 500 units |
| Architect | 12P Architecture + Certified Architect | $299-1,999 | 230 units |

## Done When

- [ ] 30 roteiros pass cex_doctor.py
- [ ] 30 roteiros within 1,350-1,650 word range
- [ ] 10 companion KCs published
- [ ] 10 storyboards published (Driver)
- [ ] 10 YouTube copy sets published
- [ ] 10 CLI demos published (Mechanic)
- [ ] 10 competitive briefs published (Architect)
- [ ] 10 commercial CTAs published (Architect)
- [ ] Curriculum config maps all 30 episodes
- [ ] Media pipeline produces audio + slides for all 30
- [ ] All artifacts compile successfully
- [ ] Quality >= 9.0 on scored artifacts


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[kc_cex_positioning_statement]] | upstream | 0.26 |
| [[spec_cexai_rebrand]] | sibling | 0.25 |
| [[p01_kc_cex_as_digital_asset]] | upstream | 0.24 |
| [[spec_courses_driver_tier]] | sibling | 0.23 |
| [[kc_cex_positioning_analysis]] | upstream | 0.23 |
| [[mental_model_cex_architecture]] | upstream | 0.23 |
| [[p05_pt_cex]] | upstream | 0.22 |
| [[tpl_outreach_messages]] | upstream | 0.22 |
| [[kc_pillar_brief_p04_tools_en]] | upstream | 0.21 |
| [[p05_id_cex_builder]] | upstream | 0.21 |
