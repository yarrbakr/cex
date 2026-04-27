---
name: preflight-external-context
description: Pre-compile external context via cex_preflight_mcp for kinds that declare requires_external_context so non-Claude runtimes never need live MCP credentials.
when:
  - The resolved kind has `requires_external_context: true` in `.cex/kinds_meta.json`.
  - The dispatch target is a non-Claude runtime (Codex, Gemini, Ollama) that lacks live MCP access.
  - Knowledge_card, competitive matrix, benchmark, or landing_page kinds need fresh web context.
kind: skill
pillar: P04
nucleus: n04
quality: null
version: 1.0.0
created: 2026-04-27
updated: 2026-04-27
multi_runtime: true
runtimes: [claude, codex, gemini, ollama]
density_score: 0.87
tags: [skill, autofire, preflight, mcp, external_context, autowire, layer3]
related:
  - cex_preflight_mcp
  - dispatch-depth
  - spec_mcp_security_policy
  - preflight_sources
  - n07-orchestrator
---

# Preflight External Context

## When this fires
- F1 CONSTRAIN resolves a kind whose `requires_external_context` flag is true.
- The wave dispatches to Codex, Gemini, or Ollama (no live MCP credentials at the worker).
- The kind belongs to the ~73 external-context kinds (knowledge_card, competitive_matrix, benchmark, landing_page, faq_entry, ...).

## What to do
1. BEFORE writing the handoff to `.cex/runtime/handoffs/`, run:
   `python _tools/cex_preflight_mcp.py --kind <kind> --task "<task>" --budget 8192 --timeout 60`.
2. The tool gathers context via fetch + github + markitdown providers (configured in `.cex/config/preflight_sources.yaml`).
3. Insert the returned bundle as an `## External Context (pre-compiled by N07 via MCP)` section in the handoff (see `dispatch-depth.md` format).
4. Always include source citations: provider, query, retrieval timestamp, token cost.
5. NEVER pass live MCP credentials to non-Claude runtimes; N07 is the sole MCP gateway.
6. For live-MCP-only kinds (browser_tool, mcp_server, interactive_demo, computer_use, db_connector) hard-route the work to Claude instead of preflighting.
7. Audit trail is mandatory; check `.cex/cache/preflight/<hash>_audit.json` exists after each call.

## Example
- N07 dispatches a knowledge_card about prompt caching to Ollama. Skill fires `cex_preflight_mcp --kind knowledge_card --task "..." --budget 8192`. Tool returns 6 web sources + 2 GitHub snippets, total 5,800 tokens. N07 inlines the bundle in the handoff. Ollama produces the artifact without ever holding API keys.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[cex_preflight_mcp]] | downstream | 0.90 |
| [[dispatch-depth]] | upstream | 0.80 |
| [[spec_mcp_security_policy]] | upstream | 0.75 |
| [[preflight_sources]] | sibling | 0.65 |
| [[n07-orchestrator]] | upstream | 0.55 |
