---
task: dispatch
mission: CEXAI_INFOPRODUCT
wave: 6
status: WAVE_5_COMPLETE_W6_PARTIAL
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
**INDEX:** _courses/video_series/INDEX.md (master production index)
**Resume:** Wave 6 -- podcast audio generation (NotebookLM auth required).

---

## PRODUCTION SUMMARY

### Totals

| Metric | Count |
|--------|------:|
| Content artifacts | 76 |
| Media files (slides + text + HTML) | 36 |
| Total lines (content) | ~12,700 |
| Commits (mission-specific) | 17 |
| 8192B gate compliance | 30/30 roteiros PASS |
| cex_doctor.py | 301 PASS, 0 WARN, 0 FAIL |

### Artifact Inventory

| Category | Count | Lines | Path |
|----------|------:|------:|------|
| Driver roteiros | 10 | 2,304 | _courses/video_series/driver/ep{01-10}_*.md |
| Mechanic roteiros | 10 | 2,346 | _courses/video_series/mechanic/ep{01-10}_*.md |
| Architect roteiros | 10 | 2,179 | _courses/video_series/architect/ep{01-10}_*.md |
| Companion KCs | 10 | 1,498 | _courses/video_series/companion_kc/kc_ep{01-10}_*.md |
| Storyboards | 10 | 1,252 | _courses/video_series/storyboards/sb_ep{01-10}_*.md |
| YouTube SEO copy | 10 | 738 | _courses/video_series/youtube/yt_ep{01-10}_*.md |
| Interview scripts | 10 | 864 | _courses/video_series/interview/int_ep{01-10}_*.md |
| Research reports | 2 | 1,068 | _courses/video_series/research/{competitive,free}_education_landscape.md |
| Curriculum config | 1 | 174 | _courses/video_series/curriculum_video_series.md |
| Deep spec | 1 | 349 | _docs/specs/spec_cexai_infoproduct_video_series.md |
| Podcast style guide | 1 | 169 | _courses/video_series/seeds/podcast_style_lex_fridman.md |
| Production INDEX | 1 | ~115 | _courses/video_series/INDEX.md |
| Marp slide decks | 12 | -- | _output/mentor/{concept}/en/slides.md |
| Marp HTML (compiled) | 12 | -- | _output/mentor/{concept}/en/slides.html |
| Text sources | 12 | -- | _output/mentor/{concept}/en/content.md |

### Byte Gate Status (all 30 roteiros)

| Tier | Range | Tightest | Loosest |
|------|-------|----------|---------|
| Driver | 6552-8185B | ep10 (6552) | ep08 (8185) |
| Mechanic | 8157-8192B | ep02 (8157) | ep01 (8192 exact) |
| Architect | 6415-8190B | ep10 (6415) | ep03/ep06 (8190) |

---

## WAVE-BY-WAVE STATUS

### Wave 0: Infrastructure + Hydration (COMPLETE)

5 artifacts, 1,822 lines. Commit: a5dfea3

| Deliverable | Path | Lines |
|-------------|------|------:|
| Deep spec (97 artifacts, 6 waves) | _docs/specs/spec_cexai_infoproduct_video_series.md | 349 |
| Curriculum config (3-tier x 10-ep) | _courses/video_series/curriculum_video_series.md | 174 |
| Template roteiro (Ep 01 Driver) | _courses/video_series/driver/ep01_what_is_cexai.md | 231 |
| Competitive education landscape | _courses/video_series/research/competitive_education_landscape.md | 636 |
| Free education gap analysis | _courses/video_series/research/free_education_landscape.md | 432 |

**Key findings:** LangChain dominates (900+ courses) but teaches tools not methodology.
7 structural gaps with ZERO competition. Maximum differentiation: Ep04, Ep07, Ep08, Ep02.

### Wave 1+2: Driver Tier (COMPLETE)

20 artifacts, ~5,200 lines. Commits: 6c17f8f, da73ca2, 9b58ff0

- 10 roteiros (ep01-ep10) -- car/bible/game analogies, non-technical
- 10 companion knowledge cards (kc_ep01-10) -- standalone reference cards

### Wave 3: Storyboards + YouTube + Interviews (COMPLETE)

31 artifacts, ~2,860 lines. Commits: 90ede66, 00ea7c8, b11f9eb

- 10 storyboards -- scene-by-scene visual direction for video editor
- 10 YouTube SEO packages -- title, description, tags, thumbnail copy
- 10 interview scripts -- Lex Fridman-style Q&A for NotebookLM podcast
- 1 podcast style guide -- seeds/podcast_style_lex_fridman.md

### Wave 4: Mechanic Tier (COMPLETE)

10 artifacts, 2,346 lines. Commit: e915871

- 10 developer-depth roteiros with real CLI demos
- Analogy set: factory, technical, system_architecture
- Bloom: Apply, Analyze

### Wave 5: Architect Tier (COMPLETE)

10 artifacts, 2,179 lines. Commits: 26a1df3, 33eccab, 069877d, dc29b59

- 10 enterprise/CTO-depth roteiros with ROI models
- Analogy set: enterprise_architecture, governance_framework, investment_thesis
- Bloom: Analyze, Evaluate, Create
- 4 files received late refinement from background agents (ep04, ep05, ep07, ep08)
- 4 files trimmed for gate compliance (ep09: 9838->7548B, ep10: 11380->6415B)
- 2 driver files also trimmed (ep04: 12490->7244B, ep10: 11253->6552B)

### Wave 6: Media Pipeline (PARTIAL)

36 media files. Commit: 324d120

| Deliverable | Status | Path |
|-------------|--------|------|
| 12 Marp slide decks (.md) | DONE | _output/mentor/{concept}/en/slides.md |
| 12 Marp HTML (compiled) | DONE | _output/mentor/{concept}/en/slides.html |
| 12 text sources | DONE | _output/mentor/{concept}/en/content.md |
| 10 podcast audio episodes | BLOCKED | Needs NotebookLM auth |

**Concepts covered (12):** 8f, builder, crews, dispatch, gdp, kinds, memory,
nuclei, pillars, signals, sin_lens, structured_thinking

**Remaining W6 Tasks:**
1. NotebookLM auth: user runs `! setup_auth` in Chrome
2. Upload 10 interview scripts (int_ep01-10) + podcast style guide to NotebookLM
3. Generate 10 podcast audio episodes via NotebookLM

---

## COMMIT HISTORY (mission-specific, chronological)

| Hash | Message |
|------|---------|
| a5dfea3 | W0: spec + curriculum + template + hydration research |
| 6c17f8f | W1: Driver Ep02-05 roteiros + 5 companion KCs |
| da73ca2 | W2: Driver Ep06-10 roteiros (complete Driver tier) |
| 9b58ff0 | W2: 5 companion KCs (ep06-10) + roteiro refinements |
| aa56070 | organize video series folder structure |
| 90ede66 | W3: 10 storyboards + 10 YouTube copy + mechanic seed map |
| 00ea7c8 | W3b: 10 podcast interview scripts + INDEX update |
| 508e233 | update handoff: Wave 3+3b complete |
| b11f9eb | W3b: Lex Fridman podcast style guide seed |
| e915871 | W4: 10 Mechanic tier roteiros (developer depth) |
| 789300b | W4 consolidate: Mechanic tier complete |
| 26a1df3 | W5: 10 Architect tier roteiros (enterprise/CTO depth) |
| 2e65b20 | W5 consolidate: Architect tier complete |
| 33eccab | W4+W5 refinement: 22 files tightened by agent F7 gates |
| 324d120 | W6 partial: 24 media files (slides + text) |
| 069877d | W5 late refinement: 4 architect files tightened |
| dc29b59 | W5 gate compliance: 4 roteiros trimmed to 8192B |

---

## QUALITY GATES

| Gate | Check | Result |
|------|-------|--------|
| H_M1 | Word count 1,350-1,650 (guidance) | PASS (byte gate overrides) |
| H_M2 | 8-section timing structure | PASS (all 30) |
| H_M3 | [VISUAL:] tags >= 5 | PASS (all 30) |
| H_M4 | [Speaker note:] tags >= 2 | PASS (all 30) |
| H_M5 | Bloom alignment | PASS (LO verbs match tier) |
| H_M6 | Analogy density | PASS (car+bible+game for Driver) |
| H_M7 | CTA presence | PASS (GitHub link + next ep teaser) |
| H_M8 | Accessibility | PASS (WCAG 2.2 AA notes) |
| H_M9 | Kirkpatrick | PASS (L1-L4 evaluation table) |
| H_M10 | Related artifacts >= 2 wikilinks | PASS (all 30) |
| SIZE | <= 8192 bytes | PASS (30/30) |
| DOCTOR | cex_doctor.py | 301 PASS, 0 FAIL |

---

## RELATED MISSIONS (CONSOLIDATED, for context)

### INTELLIGENCE_AS_ASSET (complete)
8 artifacts across N01, N02, N06. Investment/valuation/exchange thesis.
Feeds into video series Ep07-08. Commits: 2957e0b, 8ead388.

### WHITEPAPER_ANNEXES (complete)
1,806 lines, 8 appendices (A-H), all 7 nuclei represented.

---

## FOLDER STRUCTURE

```
_courses/video_series/
  INDEX.md                     <-- master production index
  curriculum_video_series.md   <-- 3-tier x 10-episode curriculum config
  driver/                      <-- 10 roteiros (FREE, car/bible/game)
  mechanic/                    <-- 10 roteiros (developer, CLI demos)
  architect/                   <-- 10 roteiros (enterprise, ROI, cert)
  companion_kc/                <-- 10 reference cards (linked from YouTube)
  storyboards/                 <-- 10 visual direction scripts
  youtube/                     <-- 10 YouTube SEO packages
  interview/                   <-- 10 podcast Q&A scripts
  research/                    <-- 2 competitive landscape reports
  seeds/                       <-- 9 source materials (PT-BR + specs + style guide)
  compiled/                    <-- auto-generated YAML (gitignored)

_output/mentor/                <-- 36 media files (gitignored)
  {concept}/en/slides.md       <-- 12 Marp slide decks
  {concept}/en/slides.html     <-- 12 compiled HTML
  {concept}/en/content.md      <-- 12 text sources
```

---

## NEXT STEPS (for tomorrow's session)

### Option A: Complete W6 (podcast audio)
1. User authenticates NotebookLM: `! setup_auth`
2. Upload interview scripts + style guide
3. Generate 10 podcast episodes
4. Mission COMPLETE

### Option B: New mission (if W6 audio deferred)
Possible next missions:
- **OPEN_SOURCE_LAUNCH** -- README accuracy, EN sweep, brand clean
- **QUALITY_SWEEP** -- evolve artifacts below 9.0 across the repo
- **PLATFORM_SIGNUP** -- manual platform registrations for monetization
- **V2_FEATURES** -- new tools, kinds, or nucleus capabilities

### Option C: Monetization pipeline
- Gumroad/Teachable/Podia setup for Mechanic ($49-99) and Architect ($299-999) tiers
- Driver tier -> YouTube (free lead magnet)
- Landing page for course sales
