---
id: p09_bc_podcast_cexai
kind: batch_config
8f: F1_constrain
pillar: P09
nucleus: n05
version: "1.0.0"
created: "2026-04-30"
updated: "2026-04-30"
author: "n05_operations"
provider: "notebooklm_pro_browser"
endpoint: "localhost:9222 -> notebooklm.google.com"
batch_size: 10
max_concurrent_batches: 1
max_requests: 30
retry_attempts: 1
timeout_per_item_ms: 900000
output_format: "mp3+pptx+png"
input_format: "markdown_uploads"
quality: null
tags: [batch_config, podcast, notebooklm, browser_automation, p09, n05]
tldr: "10-episode CEXAI podcast production: NotebookLM Pro creates one notebook per episode and triggers 3 Studio outputs (audio + slides + infographic) via Playwright MCP over Chrome CDP. Manual download (no API)."
description: "Reusable batch config for podcast generation via NotebookLM Pro browser automation. Series-specific data lives in podcast_config.yaml."
keywords: [podcast, notebooklm, browser_automation, chrome_cdp, playwright_mcp]
density_score: 0.92
related:
  - p09_bc_n05_ops
  - handoff_w6_podcast_notebooklm
  - p04_browser_notebooklm_ui
  - spec_notebooklm_chrome_cdp
  - p01_kc_notebooklm_integration
---

## Overview

Bulk podcast production via NotebookLM Pro. Single-session, browser-driven, async. Each notebook ingests an interview script + style guide and generates three Studio outputs (Audio Deep Dive PT-BR, Slides, Infographic). Run-state: `_output/podcast/notebook_tracker.md`. Series knobs: `podcast_config.yaml`.

## Job Parameters

| Parameter | Value | Note |
|-----------|-------|------|
| provider | notebooklm_pro_browser | Driven via Playwright MCP over Chrome CDP |
| endpoint | localhost:9222 -> notebooklm.google.com | Chrome debug port |
| batch_size | 10 | One episode per notebook |
| max_concurrent_batches | 1 | NotebookLM UI is single-session |
| max_requests | 30 | 10 notebooks x 3 Studio outputs |
| timeout_per_item_ms | 900000 | 15 min ceiling per Studio generation |
| cost_cap_usd | 0.00 | NotebookLM Pro subscription, no API spend |

## Pipeline (per episode)

1. `boot/chrome_cdp.ps1` launches Chrome with remote-debugging-port=9222
2. Enable `playwright` server in `.mcp.json` (set `disabled: false`)
3. `browser_navigate` to NotebookLM, create new notebook
4. Upload `int_ep{NN}_*.md` + `podcast_style_lex_fridman.md`, wait 5s for indexing
5. Trigger Audio (custom focus prompt), Slides (default), Infographic (default)
6. Record notebook URL in `_output/podcast/notebook_tracker.md`
7. Operator downloads each artifact when card flips to "Pronto"

## Retry and Error Policy

| Setting | Value |
|---------|-------|
| max_retries | 1 (manual retry with default settings, no custom focus prompt) |
| partial_failure | continue (other 2 outputs still trigger if one fails) |
| dead_letter | Known Issues section in `notebook_tracker.md` |
| progress_signal | per-episode update of tracker |

## Input/Output

- Inputs per notebook:
  - `_courses/video_series/interview/int_ep{NN}_*.md` (script, 8-10 KB)
  - `_courses/video_series/seeds/podcast_style_lex_fridman.md` (style guide)
- Outputs per notebook (manual download):
  - `_output/podcast/ep{NN}_audio.mp3`
  - `_output/podcast/ep{NN}_slides.pptx`
  - `_output/podcast/ep{NN}_infographic.png`

## Preconditions (validated by `cex_setup_validator.py --category podcast`)

- `boot/chrome_cdp.ps1` exists; Chrome binary discoverable
- `.mcp.json` has a `playwright` server entry
- `_output/podcast/` writable (auto-created on demand)
- 10 interview scripts in `_courses/video_series/interview/`
- `podcast_style_lex_fridman.md` in `_courses/video_series/seeds/`
- `podcast_config.yaml` in `N05_operations/P09_config/`

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[handoff_w6_podcast_notebooklm]] | downstream | 0.55 |
| [[p09_bc_n05_ops]] | sibling | 0.40 |
| [[p04_browser_notebooklm_ui]] | upstream | 0.38 |
| [[spec_notebooklm_chrome_cdp]] | upstream | 0.34 |
| [[p01_kc_notebooklm_integration]] | upstream | 0.32 |
