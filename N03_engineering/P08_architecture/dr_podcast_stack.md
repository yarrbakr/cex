---
id: p08_adr_podcast_stack
kind: decision_record
pillar: P08
nucleus: n03
title: "Podcast skill stack -- TTS, Obsidian sync, voice strategy, kind reuse"
status: accepted
context: "Production /podcast must turn interview scripts into voice-narrated episodes with synchronized Obsidian visuals. Six stack choices need formal rationale so future contributors do not re-litigate them."
decision: "edge-tts + Obsidian Advanced URI + heading nav + open voice variables + Windows-only + reuse interactive_demo/prompt_template."
version: 1.0.0
quality: null
created: "2026-04-30"
updated: "2026-04-30"
author: n03_builder
domain: podcast
tags: [decision_record, ADR, podcast, tts, obsidian, advanced-uri, edge-tts]
related:
  - skill_podcast
  - cex_say_show
  - podcast_style_lex_fridman
  - decision_manifest_podcast
---

## Context

CEXAI ships 10 hydrated interview scripts that must become produced episodes (audio + Obsidian visual). A `/tmp/say_show.py` prototype proved the technique. Six stack choices need formal rationale: TTS engine, Obsidian control, in-file nav, voice config, target platform, kind taxonomy.

## D1 -- edge-tts as the TTS engine

**Options:** edge-tts (free, MS voices) | ElevenLabs (premium, paid key) | Coqui/Piper (local, slow setup) | Windows SAPI (robotic).

**Chosen:** edge-tts. Free, no key, multilingual (en-US/en-GB/pt-BR), neural prosody, two-line install. Below ElevenLabs longform; far above SAPI.

**Consequences:** Depends on MS availability; voice catalog can shift (validator runs list-voices on setup). Engine swap is one config key.

## D2 -- Obsidian Advanced URI plugin

**Options:** vanilla `obsidian://open` (file-level) | Advanced URI (filepath/heading/line/cmd/search) | SendKeys/AHK (fragile) | REST API (heavier).

**Chosen:** Advanced URI. Programmatic in-file nav and arbitrary command execution without keystroke fragility. Falls back to vanilla open when missing.

**Consequences:** One required community plugin; setup validator probes `community-plugins.json`. Pinned by docs, not version lock.

## D3 -- Heading navigation over smooth-scroll

**Options:** heading nav (Advanced URI `heading=`) | line-increment smooth-scroll | editor scroll APIs (need REST/extension).

**Chosen:** Heading nav. Line-increment "scroll" feels like jumps anyway (URI clamping + re-render). Heading nav is intentional, semantic, readable in the recording log. `--scroll` retained for back-compat, marked legacy.

**Consequences:** Scripts must be section-headed (already true for interview format). Users wanting literal scroll animation will be unsatisfied.

## D4 -- Open voice variables (DP2 lock)

**Options:** hardcode host/guest | named profiles | open variables with reference table.

**Chosen:** Open variables. Skill ships a voice taxonomy (gender, language, tone, best-for) but NEVER picks. LLM or config selects per context. `DEFAULT_VOICE_FALLBACK` is fallback-only -- used only when flag, env, and config are absent.

**Consequences:** Small cognitive load per call; pays back in flexibility (PT-BR, character voices, A/B). Banned anti-pattern: `VAULT = "cex"` / `DEFAULT_VOICE` as sole source.

## D5 -- Windows-only (DP3 lock)

**Options:** PS `MediaPlayer` (Windows) | cross-platform switch (afplay/aplay/PS) | defer playback (write mp3 only).

**Chosen:** Windows-only. Dev env is Windows; PS `MediaPlayer` blocks reliably on duration. Abstracting now means three untested paths. Port = single function swap behind a `platform` config key.

**Consequences:** Mac/Linux cannot run `/podcast play` today; can still run `list` and `new`. Reversible when first non-Windows user appears.

## D6 -- Reuse interactive_demo + prompt_template (DP4 lock)

**Options:** new kind `podcast_episode` | reuse `prompt_template` (scripts) + `interactive_demo` (produced) | loose markdown.

**Chosen:** Reuse. Scripts are already `prompt_template` (P03). Produced episodes fit `interactive_demo` (P05). /podcast composes these; no new kind.

**Consequences:** Taxonomy stays at 300 kinds. Revisit if podcast-specific fields proliferate.

## Cross-Cutting Consequences

Skill, helper, and config are loosely coupled -- each decision is reversible alone. D1 swap = new TTS adapter; D5 swap = new audio-player function. Validator (N05) enforces D1/D2 deps and D5 platform check. D2+D3+D5 anchor on Windows+Obsidian+Advanced URI; missing any degrades `/podcast play` to audio-only.

## Status

Accepted 2026-04-30. Revisit on DP1-DP6 change in [[decision_manifest_podcast]].

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[skill_podcast]] | downstream (interface defined by these decisions) | 0.85 |
| [[cex_say_show]] | downstream (impl governed by these decisions) | 0.80 |
| [[decision_manifest_podcast]] | upstream (DP1-DP6 lock) | 0.75 |
| [[podcast_style_lex_fridman]] | upstream (format the stack must support) | 0.50 |
