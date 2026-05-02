---
id: podcast
kind: instruction
pillar: P12
description: "Voice-narrated episodes with Obsidian visual sync. Usage: /podcast list | play <ep_id> | practice | new <topic> | setup"
quality: null
title: "Podcast"
version: "1.0.0"
author: n07_orchestrator
tags: [podcast, tts, obsidian, edge-tts, skill]
tldr: "Produce or practice podcast episodes: TTS audio + Obsidian section navigation. Lex Fridman two-voice format."
domain: "infoproduct"
created: "2026-04-30"
updated: "2026-05-02"
density_score: 0.90
related:
  - bld_collaboration_episodic_memory
  - p01_kc_skill_references
  - tpl_content_distribution_plan
  - tts-provider-builder
  - bld_knowledge_card_episodic_memory
  - p01_kc_agentskills_spec
  - p01_kc_episodic_memory
  - bld_config_tts_provider
---

# /podcast -- Voice-Narrated Episodes

Load and execute the full skill spec from `.claude/skills/podcast.md`.

## First-time setup

Before the first `/podcast play`, run three one-time steps:

1. `pip install edge-tts pyyaml` -- TTS engine + manifest parser
2. Open Obsidian, point it at this repo as a vault, install the
   **Advanced URI** community plugin (Settings -> Community plugins ->
   Browse -> "Advanced URI"). Required for `obsidian://advanced-uri?heading=`
   deep-links.
3. `python _tools/cex_podcast_setup.py --fix` -- validates edge-tts,
   Obsidian binary (cross-OS via `cex_obsidian_util`), Advanced URI
   plugin, vault resolution, output directory, voice catalog, and
   PowerShell MediaPlayer (Windows). Auto-installs missing pip deps and
   creates the output directory.

Full walkthrough with troubleshooting + voice customization:
`examples/07_podcast_walkthrough/README.md`. Update mechanics across
versions: `_docs/UPGRADING.md`.

## Subcommands

| Sub | What it does |
|-----|-------------|
| `list` | List available episode scripts from `_courses/video_series/interview/` |
| `play <ep_id>` | Render TTS audio + Obsidian visual sync for one episode |
| `play <ep_id> --tour` | Tour Mode -- script + companion KCs/storyboards (manifest-driven) |
| `practice` | Live free-form Q&A with narration (LLM as guest) |
| `new <topic>` | Scaffold a new interview script |
| `setup` | Verify deps (edge-tts, Obsidian, Advanced URI) and report fixes |

`--tour` auto-loads `_courses/video_series/manifests/manifest_<ep_id>.yaml`
and surfaces companion artifacts as the narration progresses. Add
`--dry-run-tour` to preview the URI sequence without spawning Obsidian.

## Execution

1. Read `.claude/skills/podcast.md` for full contract
2. Read `.cex/config/podcast_config.yaml` for voice/vault/output config
3. Episode scripts live at `_courses/video_series/interview/int_<ep_id>.md`
4. Runtime helper: `_tools/cex_say_show.py`

## Quick start

```
/podcast list              -- see available episodes
/podcast play ep01         -- render episode 01 with TTS + Obsidian nav
/podcast practice --topic "8F pipeline"  -- live Q&A mode
/podcast setup             -- check dependencies
```

User arg: $ARGUMENTS

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_collaboration_episodic_memory]] | related | 0.20 |
| [[p01_kc_skill_references]] | upstream | 0.18 |
| [[tpl_content_distribution_plan]] | upstream | 0.18 |
| [[tts-provider-builder]] | upstream | 0.17 |
| [[bld_knowledge_card_episodic_memory]] | upstream | 0.16 |
| [[p01_kc_agentskills_spec]] | upstream | 0.16 |
| [[p01_kc_episodic_memory]] | upstream | 0.16 |
| [[bld_config_tts_provider]] | upstream | 0.15 |
