---
id: agent_card_n07_pointer
kind: context_doc
title: "N07 Agent Card -- Pointer"
pillar: P01
nucleus: N07
version: 1.1.0
quality: null
created: 2026-04-07
updated: 2026-05-02
redirect_to: N07_admin/P08_architecture/agent_card_n07.md
8f: F3_inject
keywords: [pointer, redirect, agent_card, orchestrator, n07]
density_score: 1.0
related:
  - p01_kc_cex_project_overview
  - p02_agent_admin_orchestrator
---

# N07 Agent Card -- moved

The canonical N07 agent card now lives at `N07_admin/P08_architecture/agent_card_n07.md`
(canonical `kind: agent_card` per CEX taxonomy: agent cards belong in P08).

This file remains as a redirect pointer for back-compat with stale references.
Boot scripts (`boot/cex.ps1`, `boot/n07.ps1`) have been updated to load the P08 path
via `--append-system-prompt`.

## Why this moved

- `agent_card` is a P08 (Architecture) kind in the CEX 301-kind taxonomy
- Canonical naming: `N07_admin/P08_architecture/agent_card_n07.md`
- All N0X nuclei now have their agent_card under `P08_architecture/`
- Self-audit (`python _tools/cex_n07_self_audit.py`) checks the canonical P08 path

## Related Artifacts

| Artifact | Relationship | Score |
|----------|--------------|-------|
| [[p01_kc_cex_project_overview]] | related | 0.40 |
| [[p02_agent_admin_orchestrator]] | downstream | 0.40 |
