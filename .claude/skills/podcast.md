---
name: podcast
description: Produce voice-narrated educational episodes with synchronized Obsidian visuals. Five subcommands -- list, play, practice, new, setup. Built on edge-tts + Obsidian Advanced URI. Lex Fridman deep-conversation format, two-voice host/guest pairing, no hardcoded voices or vault names.
id: skill_podcast
kind: skill
pillar: P12
nucleus: n07
version: 1.0.0
quality: null
created: "2026-04-30"
updated: "2026-04-30"
author: n03_builder
platform: windows
runtime_helper: cex_say_show
density_score: 0.90
tags: [skill, podcast, tts, obsidian, narration, audio, edge-tts, advanced-uri]
related:
  - cex_say_show
  - dr_podcast_stack
  - podcast_style_lex_fridman
  - p01_kc_skill_format_universal
  - tts-provider-builder
---

# /podcast -- Voice-Narrated Episodes with Obsidian Visual Sync

Turn `_courses/video_series/interview/int_ep*.md` scripts into produced episodes:
TTS audio (edge-tts) paired with synchronized Obsidian navigation (Advanced URI
plugin). Lex-Fridman-style two-voice (host + guest) conversation rendering.

> **Platform**: Windows-only (per [[dr_podcast_stack]] DP3). Audio playback uses
> PowerShell `System.Windows.Media.MediaPlayer`. Cross-platform extension is a
> documented future option, not a current commitment.

## Subcommands

| Subcommand | Purpose | Required args | Optional flags |
|------------|---------|---------------|----------------|
| `/podcast list` | List available episode scripts | -- | `--series NAME` |
| `/podcast play <ep_id>` | Render audio + Obsidian visual sync | `ep_id` | `--voice-host`, `--voice-guest`, `--output-dir`, `--skip-visual`, `--config`, `--vault-name` |
| `/podcast practice` | Live free-form Q&A with narration | -- | `--voice`, `--topic`, `--config` |
| `/podcast new <topic>` | Scaffold a new interview script | `topic` | `--episode-num`, `--series`, `--config` |
| `/podcast setup` | Verify dependencies + report fixes | -- | `--fix`, `--config` |

### `/podcast list [--series NAME]`

Walks `_courses/video_series/interview/` and prints episode IDs, titles, tier,
and estimated duration. `--series driver|mechanic|architect|all` filters by tier.

### `/podcast play <ep_id> [flags]`

Renders one episode end-to-end. Resolves `ep_id` to
`_courses/video_series/interview/int_<ep_id>.md`. For each Q&A block:
1. Open the script in Obsidian at the corresponding heading (Advanced URI).
2. Speak the host line (voice = `--voice-host` or config `voices.host`).
3. Speak the guest line (voice = `--voice-guest` or config `voices.guest`).
4. After all blocks, optionally switch to graph view (`--then-graph`).

Output written to `{output_dir}/{ep_id}/`:
- `audio.mp3` -- concatenated TTS render
- `manifest.json` -- voice mapping, durations, Obsidian nav events
- `obsidian_recording.md` -- timestamped log of file/heading transitions

`--skip-visual` runs audio-only (CI / no Obsidian).

### `/podcast play <ep_id> --tour` -- Tour Mode (Wave 5)

When `--tour` is passed, the player auto-loads
`_courses/video_series/manifests/manifest_<ep_id>.yaml` and walks the
listener through companion artifacts in addition to narrating the script.
Each anchor in the manifest pairs a script heading with one or more
companion files (knowledge cards, storyboards, cross-pillar references).
The driver opens the companion at the linked heading, dwells for
`dwell_ms`, then advances. The closing anchor of Ep10 flips Obsidian to
graph view via `go_to_graph: true`.

If the manifest is missing, tour mode falls back to the regular
non-tour playback with a warning. Authors specify the manifest pattern
in `_courses/video_series/manifests/README.md`.

```
/podcast play ep01 --tour                      -- run with default dwell (3000ms)
/podcast play ep01 --tour --dwell-ms 4000      -- slower walkthrough
/podcast play ep01 --tour --dry-run-tour       -- preview the URI sequence (no Obsidian, no TTS)
```

Tour Mode resolves to `cex_say_show.py --manifest-file <path>` plus the
chosen voice and config. Use `--dry-run-tour` in CI to validate manifests
without spawning Obsidian.

### `/podcast practice [flags]`

Live mode: invokes the calling LLM to play "guest" answering host questions on
`--topic`. Each turn is narrated immediately. Useful for rehearsing voice
selection and pacing before committing to a full episode.

### `/podcast new <topic> [flags]`

Generates a draft `int_<id>.md` script using the same prompt template family as
the existing 10 hydrated interviews. Slots into the next free `--episode-num`.
Does NOT auto-narrate -- review the draft, then call `/podcast play`.

### `/podcast setup [flags]`

Probes:
- `edge-tts` Python package importable
- PowerShell available + `System.Windows.Media.MediaPlayer` loadable
- Obsidian process detectable (optional warning if absent)
- `obsidian-advanced-uri` listed in `.obsidian/community-plugins.json`
- `output_dir` writable
- `--vault-name` resolves (env > flag > `.obsidian` parent dir)

`--fix` attempts auto-install: `pip install edge-tts`, prints plugin install URL
for Advanced URI (cannot auto-install Obsidian plugins).

## Voice Taxonomy (open variable -- the calling LLM picks)

This is a **reference**, not a default. Pick by role + language + variety. Override
with `--voice-host` / `--voice-guest`, or set `voices.*` in config.

| Voice ID | Gender | Language | Tone | Best for |
|----------|--------|----------|------|----------|
| `en-US-AriaNeural` | F | en-US | warm, conversational | host (warm interviewer) |
| `en-US-JennyNeural` | F | en-US | friendly, professional | host (clean studio sound) |
| `en-US-EmmaNeural` | F | en-US | bright, expressive | host (energetic openings) |
| `en-US-GuyNeural` | M | en-US | calm, authoritative | guest (default expert) |
| `en-US-DavisNeural` | M | en-US | confident, deep | guest (gravitas, longform) |
| `en-US-AndrewNeural` | M | en-US | warm, narrative | guest (storytelling) |
| `en-GB-RyanNeural` | M | en-GB | refined British | guest (UK accent variety) |
| `pt-BR-FranciscaNeural` | F | pt-BR | natural, warm | host (PT-BR) |
| `pt-BR-AntonioNeural` | M | pt-BR | confident, clear | guest (PT-BR) |

Selection guidance: **host = warm conversational, guest = confident authoritative,
match language to script**. The pairing creates the Lex-Fridman two-voice texture
documented in `_courses/video_series/seeds/podcast_style_lex_fridman.md`.

For a fuller catalog run: `python -c "import asyncio, edge_tts; print(asyncio.run(edge_tts.list_voices()))"`.

## Input / Output Contract

**Input**: episode_id (e.g. `ep01_what_is_cexai`) -> resolves to
`_courses/video_series/interview/int_<ep_id>.md`.

The script must be a `prompt_template` artifact with `template_type:
podcast_interview` and host/guest blocks marked with `**Gato3:**` / `**N07:**`
(or whatever speaker labels the config maps -- never hardcoded).

**Output**: `{output_dir}/{episode_id}/` (default `output_dir`:
`_courses/video_series/produced/`):
- `audio.mp3`
- `manifest.json` (voices, durations, Obsidian events)
- `obsidian_recording.md` (timestamped navigation log)

## Configuration (open variables, not hardcoded)

`/podcast` reads, in priority order: CLI flags > env vars > config file >
fallback defaults. Every operational variable is documented here:

| Variable | Default | Source |
|----------|---------|--------|
| `voices.host` | `en-US-AriaNeural` (fallback) | `--voice-host`, env `CEX_PODCAST_VOICE_HOST`, config |
| `voices.guest` | `en-US-GuyNeural` (fallback) | `--voice-guest`, env `CEX_PODCAST_VOICE_GUEST`, config |
| `vault_name` | parent of `.obsidian/` | `--vault-name`, env `CEX_VAULT_NAME`, config |
| `output_dir` | `_courses/video_series/produced/` | `--output-dir`, config |
| `tts_engine` | `edge-tts` | config (alternatives in [[dr_podcast_stack]]) |
| `audio_player` | PowerShell `MediaPlayer` | locked per DP3 |
| `speaker_labels.host` | `Gato3` | config |
| `speaker_labels.guest` | `N07` | config |

Config file path: `--config FILE` or default `.cex/config/podcast_config.yaml`.

## Failure Modes

| Symptom | Detection | Behaviour |
|---------|-----------|-----------|
| `edge-tts` not installed | ImportError on first speak | Exit 2, print `pip install edge-tts` and `/podcast setup --fix` |
| Obsidian closed | URI fires, no window response | Continue; user reopens; subsequent URIs land |
| Advanced URI plugin missing | Plugin absent from `community-plugins.json` | Fall back to plain `obsidian://open?vault=...&file=...`, warn, lose heading nav |
| Vault not detectable | `.obsidian/` not parent of cwd | Exit 1, prompt for `--vault-name` |
| Episode script missing | `int_<ep_id>.md` not found | Exit 1, list available IDs from `/podcast list` |
| Output dir not writable | `os.access(output_dir, W_OK)` false | Exit 2, print path + permission hint |
| TTS rate-limit / 429 | edge-tts raises | Retry once with 2s backoff, then exit 3 |

## Setup Verification

`/podcast setup` runs the same probes the runtime helper does on each invocation.
Use it BEFORE first run on a new machine, AFTER any Obsidian reinstall, and as
the smoke-test in CI. The validator artifact is delegated to N05 (see plan
`_courses/video_series/.cex/runtime/plans/plan_podcast_skill.md` task 6).

## Runtime Helper

All work is dispatched to [[cex_say_show]] (`_tools/cex_say_show.py`). The skill
is the **interface contract**; the cli_tool is the **implementation**. Calling
`/podcast play <ep_id>` ultimately resolves to a sequence of `cex_say_show.py`
invocations -- one per Q&A block -- with `--show`, `--heading`, and
`--voice` flags computed from the script structure and config.

## Anti-Patterns

| Wrong | Right |
|-------|-------|
| Hardcoding `VAULT = "cex"` | Resolve from `--vault-name`/env/`.obsidian/` parent |
| Hardcoding `DEFAULT_VOICE = "en-US-GuyNeural"` everywhere | Document fallback only; let LLM/config override |
| `obsidian://open` for every nav | Use Advanced URI `heading` for in-file jumps; reserve `open` for cross-file |
| Smooth scroll via `line` increments | Heading nav -- the URI clamping makes line-incr feel like jumps anyway |
| Silent failures (Obsidian closed -> nothing happens) | Surface the warning; continue; let user reopen |
| Stack of synchronous `Start-Sleep` waits | Computed wait based on `MediaPlayer` `NaturalDuration` |

## Boundary

The skill **defines** what `/podcast` does. It does NOT ship implementation
code -- that lives in `_tools/cex_say_show.py`. It does NOT define agent
identity (no system prompt). It does NOT orchestrate multiple agents (no
crew). It is one reusable invocation contract with five subcommands.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[cex_say_show]] | downstream (implementation) | 0.95 |
| [[dr_podcast_stack]] | upstream (rationale) | 0.85 |
| [[podcast_style_lex_fridman]] | upstream (format) | 0.70 |
| [[int_ep01_what_is_cexai]] | input example | 0.55 |
| [[p01_kc_skill_format_universal]] | upstream (skill schema) | 0.30 |
