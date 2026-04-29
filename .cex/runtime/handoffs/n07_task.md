---
task: dispatch
mission: CEXAI_INFOPRODUCT
wave: 1
status: WAVE_0_COMPLETE
created: 2026-04-29
updated: 2026-04-29
related:
  - spec_cexai_infoproduct_video_series
  - p07_cc_video_series
  - ep01_driver_what_is_cexai
  - pitch_deck_intelligence_as_asset
  - p11_cm_cexai_monetization
  - project_monetization_strategy
---

# Task for N07

## ACTIVE MISSION: CEXAI_INFOPRODUCT (educational infoproduct)

**Goal:** 10-episode x 3-tier video series teaching CEXAI methodology universally.
**Spec:** _docs/specs/spec_cexai_infoproduct_video_series.md (97 artifacts, 6 waves)
**Curriculum:** _courses/video_series/curriculum_video_series.md (30 roteiros, Bloom progression)
**Template:** _courses/video_series/driver/ep01_what_is_cexai.md (231 lines, all 29 others follow)
**Resume:** Dispatch Wave 1 -- Driver Ep 02-05 (N04 roteiros + N02 storyboards + companion KCs).

## Wave 0: Infrastructure + Hydration (COMPLETE -- 5 artifacts, 1,822 lines)

| Deliverable | Path | Lines | Status |
|-------------|------|------:|--------|
| Deep spec (97 artifacts, 6 waves) | _docs/specs/spec_cexai_infoproduct_video_series.md | 349 | DONE |
| Curriculum config (3-tier x 10-ep) | _courses/video_series/curriculum_video_series.md | 174 | DONE |
| Template roteiro (Ep 01 Driver) | _courses/video_series/driver/ep01_what_is_cexai.md | 231 | DONE |
| Competitive education landscape | _courses/video_series/research/competitive_education_landscape.md | 636 | DONE |
| Free education gap analysis | _courses/video_series/research/free_education_landscape.md | 432 | DONE |

### Hydration Key Findings
- LangChain dominates (900+ courses) but teaches "how to use tool X" not methodology
- 7 structural gaps where CEXAI has ZERO competition: typed knowledge, 8F protocol, multi-runtime sovereignty, quality governance, intelligence-as-asset economics, 12-pillar architecture, CLI-AI video education
- Maximum differentiation episodes: Ep04 (Kinds), Ep07 (Git=Intelligence), Ep08 (Exchange), Ep02 (8F)
- Counter-positioning: "A second brain is notes. An AI brain is infrastructure."

## Wave 1: Driver Tier Ep 02-05 (NEXT -- 20 artifacts)

| # | Deliverable | Nucleus | Kind | Seed |
|---|-------------|---------|------|------|
| 1-4 | Ep 02-05 roteiros | N04 | course_module (video_10min) | existing PT-BR courses |
| 5-8 | Ep 02-05 companion KCs | N04 | knowledge_card | whitepaper sections |
| 9-12 | Ep 02-05 storyboards | N02 | diagram | roteiro visual cues |
| 13-16 | Ep 02-05 YouTube copy | N02 | prompt_template | episode hooks |
| 17-20 | Internal repo audit (seed data) | N07 | -- | 31,000+ lines mapped |

## Mission: INTELLIGENCE_AS_ASSET

Propagate the investment/valuation/exchange thesis across N01, N02, N06 nucleus materials.
9 artifacts total (3 per nucleus).

## Pre-dispatch: Whitepaper Positioning Seeds (N07 direct, DONE)

5 edits to docs/WHITEPAPER.md (commit 8a2a904):
1. Abstract: "proprietary digital asset that appreciates with every commit"
2. Section 2.3: git-as-intelligence-ops, JARVIS analogy, private vs OSS brains
3. Section 7.7: valuation question, M&A angle, AI investing vs spending
4. Appendix C (N02): "Build your JARVIS" launch messaging hook
5. Appendix G (N06): Exchange vision, collective cognition marketplace

## Wave 1 (CONSOLIDATED -- 3 nuclei, 8 artifacts, 2,046 lines)

| Nucleus | Deliverable | Actual Path | Lines | Status |
|---------|-------------|-------------|------:|--------|
| N01 | Intelligence as Digital Asset KC | N01_intelligence/P01_knowledge/kc_intelligence_as_digital_asset.md | 134 | DONE |
| N01 | Collective Cognition Exchange KC | N01_intelligence/P01_knowledge/kc_collective_cognition_exchange.md | 129 | DONE |
| N01 | AI Investment Thesis KC | N01_intelligence/P01_knowledge/kc_ai_investment_thesis.md | 138 | DONE |
| N02 | Build Your JARVIS Campaign PT | N02_marketing/P03_prompt/p03_pt_build_your_jarvis_campaign.md | 352 | DONE |
| N02 | Intelligence as Asset Thesis KC | N02_marketing/P01_knowledge/p01_kc_intelligence_as_asset_thesis.md | 293 | DONE |
| N06 | Intelligence as Asset KC | N06_commercial/P01_knowledge/kc_intelligence_as_asset.md | 273 | DONE |
| N06 | Exchange Marketplace CM | N06_commercial/P11_feedback/p11_cm_exchange_marketplace.md | 329 | DONE |
| N06 | Investor Pitch Deck (BONUS) | N06_commercial/P05_output/pitch_deck_intelligence_as_asset.md | 398 | DONE |

Commits: 2957e0b (N01+N02), 8ead388 (N06+bonus). Pushed to public: 8ead388.
All processes killed (12 total). All artifacts quality 9.0.

## Prior Mission: WHITEPAPER_ANNEXES (CONSOLIDATED)

All 3 waves complete. Result: 1806 lines, 8 appendices (A-H), all 7 nuclei represented.
Commits: dfdd2bd, f9bc207, a8d0943, 53c1491, cf44a82, 81fa7a4, 6b29baa, d3b7f20, fdf9c1f, 8a2a904
