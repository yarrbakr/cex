---
id: cex_say_show
kind: cli_tool
pillar: P04
nucleus: n03
title: cex_say_show -- TTS + Obsidian Advanced URI helper
version: 1.0.0
quality: null
created: "2026-04-30"
updated: "2026-04-30"
author: n03_builder
runtime: python
output_format: text
max_bytes: 1024
platform: windows
domain: podcast_runtime
tags: [cli_tool, tts, edge-tts, obsidian, advanced-uri, podcast]
related:
  - skill_podcast
  - dr_podcast_stack
---

## Command: speak (default)

Usage: `python _tools/cex_say_show.py [TEXT] [flags]`

Speaks TEXT via edge-tts and/or fires Obsidian navigation. Powers [[skill_podcast]].

Flags:
  --voice ID         voice (env CEX_PODCAST_VOICE > config > fallback)
  --show PATH        open file in Obsidian
  --heading TEXT     jump to heading (Advanced URI)
  --line N | --pct N | --end    jump position inside --show
  --scroll           smooth-scroll during narration (legacy)
  --graph | --then-graph        graph view (now / after)
  --cmd-before ID | --cmd-after ID    Obsidian command around narration
  --search QUERY     open Obsidian search panel
  --silent           navigation only, no TTS
  --config PATH      YAML config (default: .cex/config/podcast_config.yaml)
  --vault-name NAME  vault (env CEX_VAULT_NAME > .obsidian parent)
  --output-dir PATH  audio output (default: %TEMP%)

Stdout: silent on success. Warnings/errors on stderr.

Exit: 0 ok | 1 user error | 2 dep missing | 3 TTS fail.

See [[dr_podcast_stack]].
