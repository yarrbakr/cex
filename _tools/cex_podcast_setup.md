---
id: cex_podcast_setup
kind: validator
pillar: P07
nucleus: n05
title: cex_podcast_setup -- preflight validator for /podcast skill stack
version: 1.0.0
quality: null
created: "2026-04-30"
updated: "2026-04-30"
author: n05_operations
runtime: python
output_format: text
max_bytes: 1024
platform: windows
domain: podcast_setup
8f: F7_govern
tags: [validator, podcast, setup, preflight, edge-tts, obsidian]
related:
  - skill_podcast
  - cex_say_show
  - p06_val_podcast_setup
  - p09_ec_podcast
  - kc_podcast_production
---

## Command: cex_podcast_setup

Usage: `python _tools/cex_podcast_setup.py [flags]`

Preflight check for the [[skill_podcast]] runtime stack. Probes 10 dependencies in deterministic order, reports OK / WARN / FAIL per check, and exits non-zero on any FAIL. Powers `/podcast setup` per [[skill_podcast]].

Flags:
  --json             machine-readable output
  --fix              auto-install missing pip packages (NOT plugins)
  --config PATH      YAML config (default: .cex/config/podcast_config.yaml)
  --verbose          full per-check details

Checks (10):
  1. edge-tts importable
  2. cex_say_show.py present at expected path
  3. podcast_config.yaml parses as valid YAML
  4. Advanced URI plugin enabled in vault
  5. Vault resolved (auto-detect from .obsidian or config)
  6. Output directory writable
  7. Interview scripts present (>= 1 match for episode_pattern)
  8. Platform = Windows (per DP3 lock)
  9. PowerShell + System.Windows.Media.MediaPlayer reachable
  10. edge-tts voice catalog returns >= 100 voices

Output format:
```
[CHECK] edge-tts                   OK (v6.x.x)
[CHECK] cex_say_show               OK
...
[RESULT] X/10 PASS, Y WARN, Z FAIL
```

Exit codes:
  0 -- all PASS or only WARN
  1 -- one or more FAIL
  2 -- validator crashed (uncaught exception)

Canonical typed artifact: [[p06_val_podcast_setup]] (lives in N05_operations/P06_schema/).
Companion config: [[p09_ec_podcast]] + .cex/config/podcast_config.yaml.

See [[dr_podcast_stack]] for stack rationale.
