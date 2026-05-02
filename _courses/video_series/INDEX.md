---
id: index_cexai_video_series
kind: context_doc
pillar: P05
nucleus: n07
title: "CEXAI Video Series -- Production Index"
version: 2.0.0
quality: null
created: "2026-04-29"
updated: "2026-05-02"
author: n07_orchestrator
tldr: "Master index for the 10-episode x 3-tier CEXAI educational video series. 97 planned artifacts across 6 waves. Driver podcast v2 (2026-05-02): redundancy cut + 7 universal LLM mastery topics added."
tags: [index, video_series, infoproduct, course_module, cexai]
related:
  - "[[spec_cexai_infoproduct_video_series]]"
  - "[[curriculum_video_series]]"
  - "[[ep01_driver_what_is_cexai]]"
  - "[[kc_universal_llm_techniques]]"
---

## Series Architecture

**Format:** 10 episodes x 3 tiers = 30 roteiros (10-minute video scripts)
**Target:** Non-technical entrepreneurs (Driver), developers (Mechanic), CTOs (Architect)
**Monetization:** Driver = FREE (YouTube lead magnet), Mechanic = $49-99, Architect = $299-999

## Episode Map

| Ep | Core Concept | Driver | Mechanic | Architect |
|----|-------------|--------|----------|-----------|
| 01 | What is CEXAI | Your AI Brain | Typed Knowledge Layer | Infrastructure for Governed AI |
| 02 | 8F Pipeline | How AI Thinks For You | 8 Functions, Every Time | Mandatory Reasoning Protocol |
| 03 | 12 Pillars | 12 Drawers for Everything | 12-Pillar Domain Model | Convention Over Configuration |
| 04 | Kinds (300+) | Labels That Make AI Smart | Typed Artifacts at Scale | The Taxonomy Moat |
| 05 | Nuclei (7 Sins) | 7 Experts, 7 Personalities | Multi-Agent Sin Lenses | Nucleus Architecture |
| 06 | CLI Tools | Talk to Your Brain | 150+ CLI Commands | Tool Composition Pipeline |
| 07 | Git = Intelligence | Every Save Makes You Smarter | Commit = Persist Knowledge | Intelligence-as-Asset Thesis |
| 08 | Exchange (the X) | Trade Your AI's Knowledge | Marketplace for Typed Artifacts | Collective Cognition Protocol |
| 09 | Multi-Runtime | Works Everywhere | Claude/GPT/Gemini/Ollama | Runtime Sovereignty |
| 10 | Build Your JARVIS | Your AI, Your Rules | From Zero to AI Brain | Enterprise Deployment |

## Folder Structure

```
_courses/video_series/
  INDEX.md                     <-- this file
  curriculum_video_series.md   <-- 3-tier x 10-episode curriculum config
  driver/                      <-- Driver tier roteiros (FREE, car/bible/game analogies)
    ep01_what_is_cexai.md      ... ep10_build_jarvis.md (10 files, DONE)
  mechanic/                    <-- Mechanic tier roteiros (developer depth, CLI demos)
    ep01_typed_knowledge_layer.md ... ep10_zero_to_brain.md (10 files, DONE)
  architect/                   <-- Architect tier roteiros (enterprise, ROI, certification)
    ep01_governed_ai.md ... ep10_enterprise_deployment.md (10 files, DONE)
  companion_kc/                <-- Reference-card knowledge cards (linked from video descriptions)
    kc_ep01_what_is_cexai.md   ... kc_ep10_build_jarvis.md (10 files, DONE)
  storyboards/                 <-- Visual direction for video editor (scene-by-scene)
    sb_ep01_what_is_cexai.md   ... sb_ep10_build_jarvis.md (10 files, DONE)
  youtube/                     <-- YouTube SEO: title, description, thumbnail copy, tags
    yt_ep01_what_is_cexai.md   ... yt_ep10_build_jarvis.md (10 files, DONE)
  interview/                   <-- Podcast Q&A scripts for NotebookLM (Gato3 interviews N07)
    int_ep01_what_is_cexai.md  ... int_ep10_build_jarvis.md (10 files, IN PROGRESS)
  research/                    <-- Competitive + free education landscape analysis
    competitive_education_landscape.md (636L)
    free_education_landscape.md (432L)
  seeds/                       <-- Source material (PT-BR originals + specs, read-only reference)
    01_structured_thinking.md  (PT-BR seed for Ep02)
    02_seven_sins.md           (PT-BR seed for Ep05)
    03_twelve_pillars.md       (PT-BR seed for Ep03)
    04_naming_things.md        (PT-BR seed for Ep04)
    spec_cexai_infoproduct_video_series.md (master spec, 97 artifacts)
    spec_infoproduct_media_scale.md (media pipeline spec)
    spec_courses_driver_tier.md (audience + Bloom levels)
  compiled/                    <-- Auto-generated YAML (gitignored)
```

## Production Status

| Wave | Content | Artifacts | Lines | Status |
|------|---------|----------:|------:|--------|
| W0 | Infrastructure + hydration | 5 | 1,822 | DONE |
| W1-2 | Driver roteiros + companion KCs | 20 | ~5,200 | DONE |
| W3 | Storyboards + YouTube copy | 20 | ~1,990 | DONE |
| W3b | Podcast interview scripts + style guide | 11 | ~1,030 | DONE |
| W4 | Mechanic tier roteiros | 10 | ~2,930 | DONE |
| W5 | Architect tier roteiros | 10 | ~3,070 | DONE |
| W6 | Media pipeline: slides (compiled to HTML) + text sources | 36 | -- | DONE (Marp slides) |
| W6b | NotebookLM podcast generation: 10 notebooks x 3 outputs each (audio + slides + infographic) | 30 | -- | TRIGGERED via Playwright MCP + Chrome CDP. See `_output/podcast/notebook_tracker.md` for IDs. Async generation in NotebookLM Pro account. User downloads files from UI when each artifact finishes. |

## Related Nucleus Artifacts

These artifacts were produced as part of the INTELLIGENCE_AS_ASSET mission and feed into episodes 07-08:

| Artifact | Path | Feeds |
|----------|------|-------|
| Intelligence as Digital Asset KC | N01_intelligence/P01_knowledge/kc_intelligence_as_digital_asset.md | Ep07 |
| Collective Cognition Exchange KC | N01_intelligence/P01_knowledge/kc_collective_cognition_exchange.md | Ep08 |
| AI Investment Thesis KC | N01_intelligence/P01_knowledge/kc_ai_investment_thesis.md | Ep07 |
| Build Your JARVIS Campaign | N02_marketing/P03_prompt/p03_pt_build_your_jarvis_campaign.md | Ep10 |
| Intelligence as Asset Thesis | N02_marketing/P01_knowledge/p01_kc_intelligence_as_asset_thesis.md | Ep07 |
| Investor Pitch Deck | N06_commercial/P05_output/pitch_deck_intelligence_as_asset.md | Ep07-08 |
| Exchange Marketplace | N06_commercial/P11_feedback/p11_cm_exchange_marketplace.md | Ep08 |

## Quality Gates (from spec)

| Gate | Check | Threshold |
|------|-------|-----------|
| H_M1 | Word count | 1,350-1,650 (guidance, byte limit overrides) |
| H_M2 | 8-section timing structure | MUST have all 8 |
| H_M3 | [VISUAL:] tags | >= 5 per episode |
| H_M4 | [Speaker note:] tags | >= 2 per episode |
| H_M5 | Bloom alignment | LO verb matches assessment level |
| H_M6 | Analogy density | Car+Bible+Game for Driver tier |
| H_M7 | CTA presence | GitHub link + next episode teaser |
| H_M8 | Accessibility | WCAG 2.2 AA notes |
| H_M9 | Kirkpatrick | L1-L4 evaluation table |
| H_M10 | Related artifacts | >= 2 wikilinks |

## Driver Podcast v2 -- Redundancy Cut Policy (2026-05-02)

The Driver-tier podcast (`interview/int_ep*.md`) was rewritten under
[[spec_podcast_oss_v2_decompose_dispatch]] Wave 4 to cut ~3,450 words of
cross-episode redundancy and replace them with a layer of **universal LLM
mastery techniques** that apply far beyond CEXAI. Episode 1 stays as the
canonical anchor. Episodes 2-10 each carry one universal technique grounded
in a real CEXAI artifact.

**Policy** (enforced going forward, gate `H_M11` for the interview series):

1. **Anchor preservation.** Episode 1 is immutable. All concepts originate
   there. Subsequent episodes may reference Ep01 but never re-explain it.
2. **No phrase appears in more than 2 episodes.** Audit via
   `grep -c "Mode A vs Mode B" interview/*.md` -- result MUST be <= 2.
3. **Each episode owns one universal technique.** See
   [[kc_universal_llm_techniques]] for the canonical list of nine
   techniques (seven canonical + two extension topics).
4. **Each universal technique MUST ground in a concrete CEXAI artifact**
   (path, file, or registry entry) -- never abstract description alone.
5. **Unique metaphors are preserved.** Each episode's anchor metaphor
   (jazz quartet, cathedral, kitchen, trauma team, carpenter, Library of
   Alexandria, mycelium, electrical grid, Gutenberg press) is the local
   pedagogical scaffold. The universal technique is the global takeaway.
6. **Speaker labels and heading structure are stable.** `**Gato3:**` /
   `**N07:**` are config-mapped (see `.cex/config/podcast_config.yaml`).
   Heading shape (Opening / Question 1-5 / Closing) is referenced by W5
   manifests for synchronized Obsidian navigation.

The seven canonical universal techniques (one per affected episode):

| Episode | Technique | Concrete CEXAI Example |
|---------|-----------|--------------------------|
| Ep02 | Open Variables | `.cex/config/podcast_config.yaml` -- `voices.host` |
| Ep03 | Meta-Construction | 12-pillar fractal repeating at four scales |
| Ep04 | Reusable Templates | `archetypes/builders/agent-builder/` (12 ISOs) |
| Ep05 | Prompt Engineering Lenses | `.cex/config/nucleus_sins.yaml` (7 lenses) |
| Ep06 | Zero-Token Automation | `_tools/cex_doctor.py` + `cex_compile.py` |
| Ep07 | Persistence Architecture | git + frontmatter contract + `cex_retriever.py` |
| Ep08 | Composability Contracts | schema + version + quality on every artifact |
| Ep09 | Runtime-Agnostic Prompt Design | `tpl_prompt_package.md` portable bridge |
| Ep10 | Bootstrap From Convention | `.cex/kinds_meta.json` typed registry |

Reference card: [[kc_universal_llm_techniques]] (linked from the `related:`
field of all nine affected episodes).
