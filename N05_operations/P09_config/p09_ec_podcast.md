---
id: p09_ec_podcast
kind: env_config
pillar: P09
nucleus: n05
title: "Podcast Runtime Config -- voices, vault, paths, obsidian"
version: 1.0.0
quality: null
created: "2026-04-30"
updated: "2026-04-30"
author: n05_builder
domain: podcast_runtime
runtime_file: .cex/config/podcast_config.yaml
8f: F1_constrain
llm_function: GOVERN
density_score: 0.90
tags: [env_config, podcast, edge-tts, obsidian, voices, runtime-config]
related:
  - skill_podcast
  - cex_say_show
  - dr_podcast_stack
  - p06_val_podcast_setup
---

## Purpose

Schema for `.cex/config/podcast_config.yaml` -- the runtime config that
`cex_say_show.py` and `/podcast` consume. Open variables (DP2): every key is
overridable; this file documents defaults + resolution order.

## Resolution Order

`CLI flag` > `env var` > `this YAML` > `built-in fallback`. Built-in fallback
for `voices.default` is `en-US-GuyNeural`; other keys have YAML-level defaults.

## Schema

| Section | Key | Type | Default | Override |
|---------|-----|------|---------|----------|
| voices | default | str | en-US-GuyNeural | --voice, CEX_PODCAST_VOICE |
| voices | host | str | en-US-AriaNeural | --voice-host, CEX_PODCAST_VOICE_HOST |
| voices | guest | str | en-US-GuyNeural | --voice-guest, CEX_PODCAST_VOICE_GUEST |
| voices | fallback_pt | str | pt-BR-FranciscaNeural | config |
| speaker_labels | host | str | Gato3 | config |
| speaker_labels | guest | str | N07 | config |
| -- | vault_name | str | "" (auto-detect) | --vault-name, CEX_VAULT_NAME |
| -- | output_dir | path | _courses/video_series/produced | --output-dir |
| -- | interview_dir | path | _courses/video_series/interview | config |
| -- | scaffold_dir | path | _courses/video_series/interview | config |
| -- | tts_engine | str | edge-tts | locked DP1 |
| -- | audio_player | str | powershell_mediaplayer | locked DP3 |
| -- | platform | str | windows | locked DP3 |
| obsidian | vault_root | path | . | config |
| obsidian | community_plugins_file | path | .obsidian/community-plugins.json | config |
| obsidian | required_plugins | list | [obsidian-advanced-uri] | config |
| obsidian | optional_plugins | list | [] | config |
| runtime | tts_retry_count | int | 1 | config |
| runtime | tts_retry_delay_seconds | int | 2 | config |
| runtime | obsidian_settle_ms | int | 400 | config |
| runtime | speak_pace_wpm | int | 150 | config |

## Voice Pairing

| Role | Tone bias | Default |
|------|-----------|---------|
| host | warm, conversational, mid-pitch | en-US-AriaNeural |
| guest | confident, authoritative, lower-pitch | en-US-GuyNeural |
| pt-BR | matched language | pt-BR-FranciscaNeural |

Anti-pattern: same voice for host and guest -- breaks the two-voice texture.

## Vault Detection

`vault_name: ""` triggers `cex_say_show.detect_vault_name()`: walks up 8 levels
from repo root for `.obsidian/`. Parent dir name = vault.

## Locked (DP1, DP3)

`tts_engine`, `audio_player`, `platform` exist for documentation -- changing
them is a code change in `cex_say_show.py`, not a config edit.

## Why a Typed Artifact

`env_config` (P09, max 4096B) gives the YAML a peer-reviewable contract: the
schema table above is what `cex_podcast_setup` enforces. New YAML keys without
a row here are invisible to the validator -- the contract is the gate.

## Failure Modes

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| `vault not resolvable` | `.obsidian/` not under repo, `vault_name` empty | set `vault_name` or run from vault dir |
| `Advanced URI missing` | plugin removed from community-plugins.json | reinstall, re-run `/podcast setup` |
| TTS retries exhausted | edge-tts hiccup / rate-limit | wait, raise `tts_retry_count`, swap voice |
| Output dir not writable | path resolves to read-only mount | override `--output-dir` |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[skill_podcast]] | downstream | 0.85 |
| [[cex_say_show]] | downstream | 0.85 |
| [[p06_val_podcast_setup]] | downstream | 0.80 |
| [[dr_podcast_stack]] | upstream | 0.70 |
