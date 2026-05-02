---
id: kc_podcast_production
kind: knowledge_card
pillar: P01
nucleus: n04
title: "Podcast Production -- Voice + Visual Sync Stack"
version: 1.0.0
created: "2026-04-30"
updated: "2026-04-30"
author: knowledge-card-builder
domain: media_production
course: cexai_video_series
quality: null
tldr: "End-to-end recipe for narrated podcast episodes synchronized with Obsidian visuals: edge-tts audio, Advanced URI navigation, heading-based section anchors, voice-paired narration. Reproduces from scratch with edge-tts + Windows + Obsidian + Advanced URI plugin."
when_to_use: "When recreating the podcast pipeline in another project, debugging a sync failure, picking voices for a new episode, or extending the stack to a different audio engine, language, or visual surface."
keywords: [podcast production, edge-tts, advanced uri, obsidian, voice taxonomy, visual sync, heading navigation, lex fridman style]
long_tails:
  - how to produce a narrated podcast with synchronized obsidian visuals
  - which edge-tts voice should host versus guest in a two-speaker podcast
  - why obsidian advanced uri smooth scroll fails and how to use heading navigation instead
axioms:
  - "ALWAYS pair voices by contrast (gender, locale, or personality tag) so listeners separate speakers in the first 5 seconds."
  - "NEVER rely on Obsidian smooth scroll via line increments -- the URI clamps and the result looks like jumps; use heading navigation."
  - "IF a path lives under a dot-prefix directory (.cex/, .claude/) AND Obsidian default file detection is on, the URI silently fails -- avoid hidden dirs OR enable Detect all file extensions."
linked_artifacts:
  primary: null
  related: [skill_podcast, cex_say_show, dr_podcast_stack, validator_podcast_setup, podcast_config]
density_score: 0.91
data_source: "Direct extraction from say_show.py prototype (Temp/say_show.py), N02 hydration report (PODCAST_HYDRATE_n02_complete.md), live edge-tts 7.2.8 voice catalog (322 voices), and 10 hydrated interview scripts (int_ep01-10)."
tags: [knowledge_card, podcast, video_series, voice, obsidian, advanced_uri, edge_tts, production, companion]
related:
  - skill_podcast
  - cex_say_show
  - podcast_config
  - validator_podcast_setup
  - dr_podcast_stack
  - p04_tts_edge_tts
  - tts-provider-builder
  - p01_kc_elevenlabs_tts
  - mental_model_cex_architecture
  - podcast_style_lex_fridman
---

# Podcast Production -- Voice + Visual Sync Stack

## Quick Reference

```yaml
topic: podcast production with voice + obsidian visual sync
scope: edge-tts audio, Advanced URI visual nav, voice taxonomy, episode structure, pitfalls
owner: n04 (Knowledge) / n03 (cli_tool source) / n05 (validator + config)
criticality: high
platform: Windows + PowerShell + Obsidian (locked per DP3)
input: hydrated podcast script (kind=prompt_template, _courses/video_series/interview/int_ep*.md)
output: mp3 audio + Obsidian navigation state + optional manifest in _courses/video_series/produced/
```

## 1. The Stack

```text
+----------------------------------------------------------+
|  Hydrated script (int_ep*.md)  -- kind=prompt_template   |
|       |                                                  |
|       v                                                  |
|  cex_say_show.py (cli_tool, P04, N03)                    |
|    |                                                     |
|    +-- edge-tts ---> tmp.mp3 ---> System.Windows.Media   |
|    |                              .MediaPlayer (PS)      |
|    |                                                     |
|    +-- Advanced URI -> obsidian://advanced-uri?vault=X   |
|                       &filepath=Y&heading=Z              |
|                       &commandid=app:go-back, etc.       |
|       |                                                  |
|       v                                                  |
|  Output: _courses/video_series/produced/{ep_id}/         |
|    audio.mp3 + manifest.yaml + obsidian_state.log        |
+----------------------------------------------------------+
```

The five moving parts and their contracts:

- **Input** -- Hydrated script (kind=`prompt_template`, lives in `_courses/video_series/interview/`). Format: Markdown with `**Gato3:**` and `**N07:**` speaker tags, `### Question N: ...` section headers, plain prose body.
- **Audio engine** -- `edge-tts` Python package (version 7.2.8 confirmed working, no API key, 322 voices across 140 locales, neural quality). Unofficial Microsoft endpoint -- rate-limited at scale; switch to Azure Speech for production volume.
- **Audio player** -- PowerShell `System.Windows.Media.MediaPlayer` from `presentationCore` assembly. Locked to Windows per DP3 (no cross-platform abstraction). Plays the temp `.mp3` and blocks for the natural duration.
- **Visual layer** -- Obsidian (>=1.5) with the `obsidian-advanced-uri` community plugin enabled. The plugin exposes `obsidian://advanced-uri` with filepath, heading, line, commandid query params.
- **Helper** -- [[cex_say_show]] (`_tools/cex_say_show.py`). Single-process orchestrator: parses CLI args, encodes URI safely (PowerShell `[char]38` to escape `&`), launches PS subprocess, blocks on audio, fires Advanced URI commands.
- **Output** -- mp3 audio (transient `tempfile.gettempdir()/n07_say.mp3`) plus, for produced episodes, a frozen copy under `_courses/video_series/produced/{episode_id}/` with manifest recording voice IDs, script path, duration, and Obsidian navigation breadcrumbs.

## 2. Voice Taxonomy (open variable per DP2)

Voices are open variables. The skill exposes a reference table; the calling LLM (or operator) picks based on language, role contrast, and recent-use variety. Override per-call via `--voice-host VOICE_ID` and `--voice-guest VOICE_ID`. Source: live `edge-tts.list_voices()` against package version 7.2.8.

### English (en-US) -- 17 neural voices

| Voice ID | Gender | Personality tags (edge-tts) | Best for |
|----------|--------|----------------------------|----------|
| `en-US-AvaNeural` | Female | Expressive, Caring, Pleasant, Friendly | Host -- warm philosophical interviewer (Lex-style) |
| `en-US-EmmaNeural` | Female | Cheerful, Clear, Conversational | Host -- bright explainer, energetic narrator |
| `en-US-JennyNeural` | Female | Friendly, Considerate, Comfort | Host -- calm long-form interviewer |
| `en-US-AriaNeural` | Female | Positive, Confident | Narrator -- confident voiceover |
| `en-US-MichelleNeural` | Female | Friendly, Pleasant | Secondary host -- light tone |
| `en-US-AvaMultilingualNeural` | Female | Expressive, Caring, Pleasant, Friendly | Host -- when guest may switch language mid-episode |
| `en-US-EmmaMultilingualNeural` | Female | Cheerful, Clear, Conversational | Cross-lingual explainer |
| `en-US-AnaNeural` | Female | Cute | Character -- not for serious interview |
| `en-US-AndrewNeural` | Male | Warm, Confident, Authentic, Honest | Guest -- the canonical N07 voice for deep interviews |
| `en-US-BrianNeural` | Male | Approachable, Casual, Sincere | Guest -- conversational, peer-to-peer feel |
| `en-US-ChristopherNeural` | Male | Reliable, Authority | Narrator -- documentary, formal CTO voice |
| `en-US-EricNeural` | Male | Rational | Guest -- analytical, low-affect technical |
| `en-US-SteffanNeural` | Male | Rational | Guest -- secondary analytical voice |
| `en-US-GuyNeural` | Male | Passion | Energetic guest -- default in `say_show.py`; live podcast WhatsApp default |
| `en-US-RogerNeural` | Male | Lively | Energetic explainer -- bright pace |
| `en-US-AndrewMultilingualNeural` | Male | Warm, Confident, Authentic, Honest | Guest when episode quotes Portuguese or Spanish |
| `en-US-BrianMultilingualNeural` | Male | Approachable, Casual, Sincere | Casual cross-lingual guest |

### Portuguese (pt-BR) -- 3 neural voices

| Voice ID | Gender | Personality tags | Best for |
|----------|--------|-----------------|----------|
| `pt-BR-FranciscaNeural` | Female | Friendly, Positive | Host -- pt-BR podcast (already locked as live podcast fallback) |
| `pt-BR-ThalitaMultilingualNeural` | Female | Friendly, Positive | Host -- pt-BR with English code-switch |
| `pt-BR-AntonioNeural` | Male | Friendly, Positive | Guest -- pt-BR pair to Francisca |

### Voice Selection Rules (for the calling LLM)

1. **Match the script language first.** Locale mismatch yields mispronunciation that sinks credibility in 5 seconds. Detect from script content (heuristic: 2+ pt-BR markers -> pt-BR, else en-US).
2. **Pair by contrast.** Host and guest must SOUND different in the first sentence. Cheapest contrast is gender. Stronger: gender + personality tag (Caring host vs Authority guest).
3. **Match role to tag.** Host carries questions and silence -- prefer Caring/Friendly/Pleasant. Guest carries ideas -- prefer Confident/Authentic/Authority. Avoid `Cute` for serious content; avoid pure `Authority` for warm interviews.
4. **Prefer voices the user has not heard recently.** For a 10-episode series, rotate at least 4 host voices and 4 guest voices to avoid fatigue.
5. **Lock the canonical pair per series.** For the CEXAI Driver series, the canonical pair is `en-US-AvaNeural` (Gato3, Lex-warm host) + `en-US-AndrewNeural` (N07, Warm/Confident guest). Document the canonical pair in [[podcast_config]] so future episodes inherit it.
6. **Use `Multilingual` voices when the script quotes a second language.** Otherwise prefer the non-multilingual variant (slightly more natural in single-language).

## 3. Episode Structure (Lex Fridman adaptation)

Adopted from [[podcast_style_lex_fridman]] and validated against the 10 hydrated scripts. Total spoken length: 8.5-12 min per episode (range observed in N02 hydration report).

| Section | Length | Purpose | Anti-pattern |
|---------|--------|---------|--------------|
| Opening | ~30 s | Cold open: sensory image OR philosophical question OR provocative claim | "Welcome to the show, today we are talking about..." |
| Question 1 | ~2 min | The Problem -- existential framing, why this matters | "Three things are wrong" forced enumeration |
| Question 2 | ~2 min | The Idea -- core concept with primary analogy | Repeating the same metaphor as a sibling episode |
| Question 3 | ~2 min | The Properties -- substantive structure | Bullet-point speaking ("first, second, third") |
| Question 4 | ~2 min | The Audience -- who benefits, listener-direct address | Tutorial language ("step one is...") |
| Question 5 | ~1.5 min | The Synthesis / closing pivot | Product pitch CTA |
| Closing | ~1 min | Single-image punch + bridge to next episode | "Like and subscribe" boilerplate |

### Variation rules (from N02 hydration findings)

- **10 distinct opening forms** across a 10-episode series -- no two share the same first 3 words. Rotate: sensory image, philosophical question, personal story, provocative claim, N07 cold open (breaks format), sound-only opening.
- **5+ rotated closing forms.** Rotate: single-image punch, callback to opening, listener-direct address, open question, provocative quote.
- **Vary N07 answer shape.** Zero "Exactly..." sentence-starters. Forced "Three things..." opener is banned unless the count is content-driven. Mix flowing prose, single-sentence retorts, and content-grounded enumerations -- never the same shape twice in one episode.
- **Lexical budget for non-domain words.** Top 10 non-domain words appear in <= 5 of 10 episodes. Track explicit replacements: `compound -> accruing/accumulation`, `permanent -> durable/audited`, `typed -> labeled/named`, `governed -> audited/validated`, `infrastructure -> substrate/scaffolding`, `professional -> production-quality`, `exactly` never as N07 sentence-starter.
- **One primary analogy per episode, no overlap.** Verified by keyword grep: each anchor metaphor (jazz quartet, cathedral, mise en place, trauma team, master carpenter, library of Alexandria, mycelium, power grid, printing press, road trip) returns exactly one episode.

## 4. Visual Sync Patterns (the discoveries)

What works, what fails, and what to do instead. Each pattern was tested against the live `say_show.py` prototype.

| Pattern | Works? | When to use | Notes |
|---------|--------|-------------|-------|
| Heading-based section navigation | YES | Default for spoken podcast sections | `obsidian://advanced-uri?vault=V&filepath=F&heading=H` lands at heading. Single jump per section feels rhythmic. |
| File cycling (open new file per Q) | YES (between sections) | Acceptable between Q1->Q2 boundaries | Jarring within a single Q. Always close other tabs first via `workspace:close-others`. |
| Heading on open | YES | Combine with file cycling | One URI does both -- file open + heading scroll in a single roundtrip. |
| Local graph view | YES | At episode boundaries / closings | `obsidian://advanced-uri?...&commandid=graph:open-local`. Shows current file as center node. |
| Search overlay | YES | Mid-episode keyword reveal | `obsidian://search?query=Q`. Useful for "the listener can search this term later". |
| `app:go-back` after exploration | YES | Returning from a tangent file | Advanced URI commandid; cleaner than re-opening original. |
| Pre-open command (`cmd-before`) | YES | Cleanup before navigation | Run `workspace:close-others` before each show to prevent tab buildup. |
| Smooth scroll via line increments | NO | -- | URI clamps to discrete jumps, looks like teleport not animation. Implemented in `scroll_during()` but visually broken. |
| Per-line `--line N` navigation | DEGRADED | Only for landmark lines (top, end) | For arbitrary lines the jump is jarring; prefer headings. |
| Percent-based `--pct N` | DEGRADED | Only for top / middle / end markers | Same clamping problem as line-based. |

### Failure modes and fixes

| Symptom | Cause | Fix |
|---------|-------|-----|
| URI fires but Obsidian shows previous file | Window has not focused yet | Insert `time.sleep(0.4)` after the `Start-Process` URI launch before any audio. |
| File silently fails to open | Path is under `.cex/` or `.claude/` (dot-prefix dir, hidden by Obsidian default) | Enable Obsidian setting "Files & Links -> Detect all file extensions" OR move file outside hidden dirs. |
| YAML file silently fails to open | Default Obsidian only handles `.md` | Same setting as above OR convert to `.md`. |
| `&` in the URI breaks shell | bash/cmd interpret `&` as command separator | In PowerShell build the URI with `[char]38` (= `&`); in bash quote the entire URI in single quotes. |
| Audio + visual desync | Estimated audio duration mismatches actual TTS timing | Use heading nav (single jump per section) instead of scroll-during-narration. The `scroll_during()` task in `say_show.py` is best left disabled. |
| Workspace clutter after several opens | Multiple opens stack new tabs | Always pre-fire `commandid=workspace:close-others` before the next show. |
| Helper reads "underscore courses" instead of "courses" | CLI args parser treated the path as text | The arg parser must be multi-pass: first separate flags from positional, then join positionals as text. The current `say_show.py` does this correctly via the `text_parts` accumulator. |

## 5. Audio Patterns

| Parameter | Value | Why |
|-----------|-------|-----|
| Pacing | ~150 wpm | Lex Fridman target, comfortable for unhurried intellectual content. |
| Turn length | 5-30 s typical, hard cap 60 s | Listener fatigue rises sharply past 60 s of single-voice monologue. |
| Voice contrast | Female host + male guest (or vice versa); same gender requires personality contrast | Listeners need 5 s to lock onto "two speakers". |
| SSML | Off (plain text) | edge-tts supports SSML for rate/pitch/volume but plain text is sufficient for podcast tone; avoids brittle markup. |
| Output format | mp3 (temp file) | PowerShell MediaPlayer plays mp3 natively; for WhatsApp pivot use ogg-opus instead. |
| Silence between turns | None inserted | edge-tts inter-sentence pacing is already natural; artificial pauses sound robotic. |

## 6. Common Pitfalls (compact)

| Pitfall | Cause | Fix |
|---------|-------|-----|
| Audio plays but Obsidian visual lags | URI fires before Obsidian focuses | Add 0.4 s sleep after URI launch |
| File did not open | Path uses dot-prefix dir | Avoid hidden dirs OR enable Detect all file extensions |
| YAML did not open | Default Obsidian handles only `.md` | Same setting OR convert to `.md` |
| `&` in URI breaks shell | bash/cmd interpret `&` as separator | PowerShell `[char]38`; bash single-quote whole URI |
| Audio + visual desync | Estimated duration mismatches actual | Use heading nav (single jump per section) not scroll |
| Workspace clutter | Multiple opens stack tabs | `workspace:close-others` before each show |
| Script reads "underscore courses" | Args parser mixed text with flags | Multi-pass arg parser separating flags from positional |
| Same voice on host and guest | LLM picked single default | Enforce contrast rule in voice picker; fail validation if locales/genders identical |
| edge-tts 429 / rate limit | Unofficial endpoint throttled | Retry once at +2 s; for sustained use switch to Azure Speech provider |

## 7. Setup Requirements

Validated by [[validator_podcast_setup]] (`/podcast setup`).

| Requirement | Check | Fix command |
|-------------|-------|-------------|
| Python 3.10+ | `python --version` | Install Python 3.10+ from python.org |
| edge-tts package | `python -c "import edge_tts; print(edge_tts.__version__)"` | `pip install edge-tts` (>= 7.0) |
| Windows + PowerShell | platform check | Locked per DP3; document non-portability |
| Obsidian (>= 1.5) | reading `obsidian.json` for installed version | Install from obsidian.md |
| Advanced URI plugin enabled | check `community-plugins.json` includes `obsidian-advanced-uri` | Install + enable in Obsidian Community Plugins |
| Vault registered | parse `obsidian.json` for vault list, auto-pick the active one | User opens the vault once in Obsidian |
| "Detect all file extensions" ON | check Obsidian settings | Enable in Files & Links settings (recommended) |
| Audio output device | PowerShell MediaPlayer test tone | System sound settings |

## 8. Reuse and Extension

Document how someone re-applies this stack to a different context. The skill must keep open variables open per DP2 -- never hardcode.

### Reuse cases

| Target | Change | Where |
|--------|--------|-------|
| Different course / podcast | Drop new `int_ep*.md` scripts in the interview folder | `_courses/video_series/interview/` |
| Different language | Swap voice IDs to target locale (e.g. pt-BR pair) | `--voice-host` / `--voice-guest` flags or `podcast_config.yaml` |
| Different visual stack (VS Code) | Replace `obsidian://advanced-uri` URIs with VS Code URI scheme `vscode://file/...` | `cex_say_show.py` URI builder; abstract via a `--visual-engine` flag |
| Different audio engine (ElevenLabs) | Swap `edge-tts.Communicate()` call for ElevenLabs API client; output format and sample rate kept identical | `cex_say_show.py` `speak()` function |
| Cross-platform (mac/Linux audio) | Replace PowerShell MediaPlayer with `ffplay` or `afplay`; lift DP3 lock | `cex_say_show.py` audio launcher subprocess |
| Production volume (>1k requests/day) | Migrate edge-tts to Azure Speech (same voices, paid, official endpoint) | swap provider in [[p04_tts_edge_tts]] reference; voice IDs portable |

### Source-of-truth chain

A reader can recreate the system from scratch by walking: this KC -> [[skill_podcast]] (the slash-command spec) -> [[cex_say_show]] (the canonical helper script) -> [[podcast_config]] (open variables and defaults) -> [[validator_podcast_setup]] (dependency checker) -> [[dr_podcast_stack]] (architectural decisions and DP rationales). No conversation with the original author should be required.

## 9. Tour Mode (Wave 5 -- Manifest-Driven Companion Navigation)

Tour Mode upgrades the player from "narrate the script" to "walk the listener
through the supporting repo composition". Each episode gains a YAML manifest
under `_courses/video_series/manifests/manifest_ep<NN>.yaml` whose contract
lives in `_courses/video_series/manifests/_schema.yaml` (kind=`data_contract`).

Anchors map every script heading to 1-3 companion files (knowledge cards,
storyboards, cross-pillar KCs from `N00_genesis/`). The driver
(`cex_say_show.py --manifest-file PATH`) jumps to each script heading,
fires the linked companion URIs, dwells `dwell_ms`, and advances. Optional
`go_to_graph: true` on a closing anchor flips Obsidian to graph view (used
by Ep10 finale). `--dry-run-tour` prints the planned URI sequence without
spawning Obsidian -- ideal for CI and manifest review.

Validation runs in `_tools/cex_doctor.py`: every `script_heading` and
companion `heading` must exist verbatim in the target file, and every `file`
path must resolve. Invariant: at least 3 anchors per manifest, 2+ distinct
companion files. The full author guide lives at
`_courses/video_series/manifests/README.md`.

## Unknowns Flagged for N07 Review

- **Live `_tools/cex_say_show.py`**: the canonical version (vs. the prototype at `Temp/say_show.py`) is N03's deliverable for this same mission. This KC describes the prototype; if N03 promotes flags or renames functions, update Section 4 accordingly.
- **`podcast_feedback.md`**: planned at `.cex/runtime/podcast_feedback.md` but absent at KC creation time. Findings from concurrent N07 practice runs (Ep04..Ep10) should be folded into Section 6 once captured.
- **Actual CEXAI canonical voice pair lock**: this KC proposes `en-US-AvaNeural + en-US-AndrewNeural` based on personality-tag fit. The lock decision belongs in [[podcast_config]] (N05 deliverable).

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[skill_podcast]] | downstream | 0.55 |
| [[cex_say_show]] | downstream | 0.55 |
| [[podcast_config]] | downstream | 0.50 |
| [[validator_podcast_setup]] | downstream | 0.45 |
| [[dr_podcast_stack]] | downstream | 0.45 |
| [[p04_tts_edge_tts]] | sibling | 0.42 |
| [[podcast_style_lex_fridman]] | upstream | 0.40 |
| [[tts-provider-builder]] | upstream | 0.35 |
| [[mental_model_cex_architecture]] | related | 0.28 |
| [[p01_kc_elevenlabs_tts]] | sibling | 0.25 |
