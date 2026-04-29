---
task: dispatch
mission: CEXAI_INFOPRODUCT
wave: 6
status: WAVE_5_COMPLETE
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
**Resume:** Wave 6 -- Media pipeline batch (audio + slides via cex_media_produce.py).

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

## Wave 1+2: Driver Tier (COMPLETE -- 20 artifacts, ~6,000 lines)

| # | Deliverable | Path | Lines | Status |
|---|-------------|------|------:|--------|
| 1 | Ep 01 roteiro (template) | _courses/video_series/driver/ep01_what_is_cexai.md | 231 | DONE |
| 2 | Ep 02 roteiro | _courses/video_series/driver/ep02_8f_pipeline.md | ~220 | DONE |
| 3 | Ep 03 roteiro | _courses/video_series/driver/ep03_twelve_pillars.md | ~234 | DONE |
| 4 | Ep 04 roteiro | _courses/video_series/driver/ep04_kinds.md | ~304 | DONE |
| 5 | Ep 05 roteiro | _courses/video_series/driver/ep05_nuclei.md | ~235 | DONE |
| 6 | Ep 06 roteiro | _courses/video_series/driver/ep06_cli_tools.md | ~267 | DONE |
| 7 | Ep 07 roteiro | _courses/video_series/driver/ep07_git_intelligence.md | ~325 | DONE |
| 8 | Ep 08 roteiro | _courses/video_series/driver/ep08_exchange.md | ~327 | DONE |
| 9 | Ep 09 roteiro | _courses/video_series/driver/ep09_multi_runtime.md | ~284 | DONE |
| 10 | Ep 10 roteiro | _courses/video_series/driver/ep10_build_jarvis.md | ~337 | DONE |
| 11-20 | 10 companion KCs | _courses/video_series/companion_kc/kc_ep{01-10}_*.md | ~1,500 | DONE |

Commits: a5dfea3 (W0), 6c17f8f (W1 ep02-05 + KCs), da73ca2 (W2 ep06-10), 9b58ff0 (W2 KCs + refinements)

## Wave 3: Storyboards + YouTube Copy + Interviews (COMPLETE -- 30 artifacts, ~2,850 lines)

Commits: 90ede66 (W3 storyboards+youtube), 00ea7c8 (W3b interviews)

## Wave 4: Mechanic Tier Ep 01-10 (COMPLETE -- 10 artifacts, ~2,930 lines)

Commit: e915871

| # | Deliverable | Path | Lines | Status |
|---|-------------|------|------:|--------|
| 1 | Ep 01 mechanic | mechanic/ep01_typed_knowledge_layer.md | 256 | DONE |
| 2 | Ep 02 mechanic | mechanic/ep02_8f_every_time.md | 229 | DONE |
| 3 | Ep 03 mechanic | mechanic/ep03_twelve_pillar_model.md | 262 | DONE |
| 4 | Ep 04 mechanic | mechanic/ep04_typed_artifacts.md | 423 | DONE |
| 5 | Ep 05 mechanic | mechanic/ep05_multi_agent_sin_lenses.md | 385 | DONE |
| 6 | Ep 06 mechanic | mechanic/ep06_cli_commands.md | 351 | DONE |
| 7 | Ep 07 mechanic | mechanic/ep07_commit_persist.md | 273 | DONE |
| 8 | Ep 08 mechanic | mechanic/ep08_marketplace.md | 272 | DONE |
| 9 | Ep 09 mechanic | mechanic/ep09_multi_runtime.md | 312 | DONE |
| 10 | Ep 10 mechanic | mechanic/ep10_zero_to_brain.md | 497 | DONE |

## Wave 5: Architect Tier Ep 01-10 (COMPLETE -- 10 artifacts, ~3,070 lines)

Commit: 26a1df3

| # | Deliverable | Path | Lines | Status |
|---|-------------|------|------:|--------|
| 1 | Ep 01 architect | architect/ep01_governed_ai.md | 288 | DONE |
| 2 | Ep 02 architect | architect/ep02_reasoning_protocol.md | 247 | DONE |
| 3 | Ep 03 architect | architect/ep03_convention_config.md | 296 | DONE |
| 4 | Ep 04 architect | architect/ep04_taxonomy_moat.md | 278 | DONE |
| 5 | Ep 05 architect | architect/ep05_nucleus_architecture.md | 292 | DONE |
| 6 | Ep 06 architect | architect/ep06_tool_composition.md | 298 | DONE |
| 7 | Ep 07 architect | architect/ep07_intelligence_asset.md | 430 | DONE |
| 8 | Ep 08 architect | architect/ep08_collective_cognition.md | 354 | DONE |
| 9 | Ep 09 architect | architect/ep09_runtime_sovereignty.md | 274 | DONE |
| 10 | Ep 10 architect | architect/ep10_enterprise_deployment.md | 366 | DONE |

## Wave 6: Media Pipeline (PARTIAL -- slides compiled, audio needs auth)

Marp slides + text sources generated for 12 concepts via cex_media_produce.py.
Marp HTML compilation complete: 12 slide decks -> 12 HTML files (~116-124KB each).
NotebookLM upload for podcast audio requires manual authentication (`! setup_auth`).
Output: `_output/mentor/{concept}/en/{slides.md,slides.html,content.md}` (36 files).

### Remaining W6 Tasks
1. ~~Compile Marp slides to HTML~~ DONE (12/12 compiled)
2. NotebookLM auth: user runs `! setup_auth` in Chrome
3. Upload interview scripts (int_ep01-10) + Lex style guide -> generate 10 podcast episodes

## Mission: INTELLIGENCE_AS_ASSET (CONSOLIDATED)

Propagate the investment/valuation/exchange thesis across N01, N02, N06 nucleus materials.
8 artifacts total. Commits: 2957e0b (N01+N02), 8ead388 (N06+bonus).

## Prior Mission: WHITEPAPER_ANNEXES (CONSOLIDATED)

All 3 waves complete. Result: 1806 lines, 8 appendices (A-H), all 7 nuclei represented.
