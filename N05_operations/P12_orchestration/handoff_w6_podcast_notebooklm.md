---
id: handoff_w6_podcast_notebooklm
kind: handoff
pillar: P12
nucleus: n05
title: "W6 Podcast - NotebookLM Notebook Tracker"
version: 1.0.0
quality: null
created: "2026-04-30"
updated: "2026-04-30"
author: n05_operations
mission: CEXAI_INFOPRODUCT_W6
runtime: claude_code_playwright_mcp_chrome_cdp
account: financeiro@gatoaocubo3.com (NotebookLM Pro)
tags: [handoff, w6, podcast, notebooklm, browser_automation, cdp, playwright]
tldr: "Browser-automated NotebookLM batch creation: 10 notebooks (ep01-ep10), each loaded with interview script + Lex Fridman style guide, 3 Studio outputs triggered per notebook (Audio + Slides + Infographic). Notebook IDs recorded for download retrieval."
related:
  - p01_kc_notebooklm_integration
  - p04_browser_notebooklm_ui
  - spec_notebooklm_chrome_cdp
  - p12_wf_notebooklm_pipeline
  - mentor_media_catalog
---

# W6 Podcast - NotebookLM Browser Automation Run

## Summary

10 NotebookLM notebooks created and 30 Studio generations triggered (3 per notebook).
Audio + Slides + Infographic per episode for synced visualization in podcast publishing.

## Notebook IDs

| Ep | Topic | NotebookLM URL |
|----|-------|----------------|
| 01 | What is CEXAI | https://notebooklm.google.com/notebook/3b3458f5-4c93-4355-9eaa-0c21c1233b3f |
| 02 | 8F Pipeline | https://notebooklm.google.com/notebook/0da9915f-7014-4514-8729-806093d954ef |
| 03 | 12 Pillars | https://notebooklm.google.com/notebook/e620f1dd-624a-4fba-a1d6-7c267c114578 |
| 04 | Kinds (300+) | https://notebooklm.google.com/notebook/52a4e5ff-47ce-448f-aa4f-4c8c18c805f6 |
| 05 | Nuclei + Sins | https://notebooklm.google.com/notebook/a6b88341-eeb4-4cba-8bf2-dcaf4b4d9cb1 |
| 06 | CLI Tools | https://notebooklm.google.com/notebook/6bc88bc6-23c2-43f6-a160-26311c8d4629 |
| 07 | Git=Intelligence | https://notebooklm.google.com/notebook/d83c1491-8fef-45ab-95be-73e7d9755ff2 |
| 08 | Exchange | https://notebooklm.google.com/notebook/e924c2ad-9500-4d1a-83ef-61d0bab62e7c |
| 09 | Multi-Runtime | https://notebooklm.google.com/notebook/50314bcc-d1c4-424b-82a6-188bcaa1c5ec |
| 10 | Build Your JARVIS | https://notebooklm.google.com/notebook/cf18215b-4a1c-4ffc-86f0-7c5a0cab1983 |

## Sources Uploaded (per notebook)

1. `_courses/video_series/interview/int_ep{NN}_*.md`
2. `_courses/video_series/seeds/podcast_style_lex_fridman.md`

## Studio Outputs Triggered (per notebook)

| Output | Settings | Purpose |
|--------|---------|---------|
| Resumo em Áudio | Análise detalhada (Deep Dive), PT-BR, Padrão duration, custom focus prompt | 2-host podcast in Lex Fridman style |
| Apresentação de slides | Default | Visual deck synced with podcast theme |
| Infográfico | Default | Single-image PNG visualization for podcast cover/social |

## Pipeline Used

```
boot/chrome_cdp.ps1                 (Chrome CDP on :9222 with user profile)
    |
    v
Playwright MCP (--cdp-endpoint http://localhost:9222)
    |
    v
Per notebook:
  1. browser_navigate https://notebooklm.google.com/
  2. click "Criar novo notebook"
  3. click "Enviar arquivos"
  4. browser_file_upload [interview, style_guide]
  5. wait 5s for indexing
  6. click "Personalizar Resumo em Áudio"
  7. browser_evaluate to fill focus prompt textarea
  8. click "Gerar"
  9. click "Apresentação de slides" (default)
 10. click "Infográfico" (default)
```

## Known Issues

- Ep01 Audio failed once (NotebookLM internal error). Retried successfully with default settings (no custom focus prompt). Slides + Infographic for ep01 generated normally.
- All other 9 episodes triggered without retry.

## Manual Download Required

NotebookLM has no download API. Per spec_notebooklm_chrome_cdp.md "Future" section, download must be done manually from the UI:

- **Audio**: notebook -> audio card -> 3-dot menu -> "Fazer download" (.mp3)
- **Slides**: notebook -> slides card -> open viewer -> export
- **Infographic**: notebook -> image -> right-click "Save image as..."

Suggested filenames:
- `_output/podcast/ep{NN}_audio.mp3`
- `_output/podcast/ep{NN}_slides.pptx` (or .pdf)
- `_output/podcast/ep{NN}_infographic.png`

## Reproduction

If any output fails:

```bash
# 1. Ensure Chrome CDP is running
.\boot\chrome_cdp.ps1

# 2. In Claude Code session:
mcp__playwright__browser_navigate -> notebook URL
mcp__playwright__browser_click on "Excluir" if there's a failed card
mcp__playwright__browser_click on the output button (Resumo em Áudio / Slides / Infográfico)
```

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_notebooklm_integration]] | upstream | 0.45 |
| [[p04_browser_notebooklm_ui]] | upstream | 0.40 |
| [[spec_notebooklm_chrome_cdp]] | upstream | 0.38 |
| [[p12_wf_notebooklm_pipeline]] | sibling | 0.32 |
| [[mentor_media_catalog]] | downstream | 0.28 |
