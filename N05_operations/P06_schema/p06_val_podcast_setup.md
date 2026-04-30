---
id: p06_val_podcast_setup
kind: validator
pillar: P06
nucleus: n05
title: "Podcast Setup Validator -- edge-tts + Obsidian Advanced URI preflight"
version: 1.0.0
quality: null
created: "2026-04-30"
updated: "2026-04-30"
author: n05_builder
domain: podcast_setup
runtime_tool: _tools/cex_podcast_setup.py
8f: F7_govern
llm_function: GOVERN
density_score: 0.90
tags: [validator, podcast, setup, edge-tts, obsidian, preflight]
related:
  - skill_podcast
  - cex_say_show
  - p09_ec_podcast
  - dr_podcast_stack
---

## Rule

Pre-flight for the `/podcast` stack: TTS importable, playback path live,
Obsidian + Advanced URI present, vault resolvable, config parseable, output
dir writable, scripts discoverable. Drives `/podcast setup`; exits non-zero
on error-severity fail.

## Conditions

| # | Check | Severity | Auto-fix |
|---|-------|----------|----------|
| 1 | `import edge_tts` succeeds | error | `pip install edge-tts` |
| 2 | `_tools/cex_say_show.py` exists | error | none |
| 3 | `.cex/config/podcast_config.yaml` exists + parses | error | re-create |
| 4 | `obsidian-advanced-uri` in community-plugins.json | warning | manual install |
| 5 | `vault_name` resolvable | error | set `CEX_VAULT_NAME` |
| 6 | `output_dir` writable | error | mkdir |
| 7 | `interview_dir` has >= 1 `int_ep*.md` | warning | `/podcast new` |
| 8 | platform == windows | warning | info only |
| 9 | PowerShell MediaPlayer loadable | error | reinstall PS/.NET |
| 10 | edge-tts voice list reachable | warning | network/MS |

## Severity Mapping

- error -> exit 1; `/podcast play` will fail; user MUST fix
- warning -> exit 0; feature degraded but skill still loads
- info -> exit 0; transparency only

## Implementation

Source: `_tools/cex_podcast_setup.py` (standalone). Invoked by:

```
python _tools/cex_podcast_setup.py            # human
python _tools/cex_podcast_setup.py --json      # machine
python _tools/cex_podcast_setup.py --fix       # auto-fix
```

Also surfaced as `/podcast setup`. The skill delegates here -- this artifact
is the contract; the Python script is the implementation.

## Auto-fix Policy

Only idempotent actions auto-apply: `pip install edge-tts`, `mkdir -p` for
`output_dir`. Plugin install is NEVER auto-attempted (Obsidian plugins need
user interaction). Failed auto-fix prints the exact manual command.

## Bypass

None. Advisory validator -- does not block commits, only blocks `/podcast play`
until errors are resolved. CI may pipe `--json | jq '.exit_code'` to route
warnings differently from errors.

## Logging

Stdout: human-readable per check. Stderr: failures + hints. JSON mode emits
`{category, name, status, detail, fix_cmd}` per check. No persistent log.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[cex_say_show]] | governs | 0.90 |
| [[skill_podcast]] | upstream | 0.85 |
| [[p09_ec_podcast]] | upstream | 0.80 |
| [[dr_podcast_stack]] | upstream | 0.65 |
