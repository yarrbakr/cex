---
id: nucleus_def_n00
kind: nucleus_def
pillar: P02
nucleus: N00
title: "N00 Genesis -- Nucleus Definition"
version: "1.0.0"
created: "2026-04-27"
quality: null
density_score: 0.92
domain: "archetype"
sin_lens: null  # archetype, no sin
related:
  - agent_card_n00
  - n07-orchestrator
tags:
  - nucleus_def
  - n00
  - identity
---

# N00 Genesis -- Nucleus Definition

Machine-readable identity contract for N00 GENESIS. Loaded by `cex_router.py`,
`cex_dispatch`, and per-nucleus boot scripts. Maps a nucleus's role to its
operational scope, sin lens, and quality contract.

## Identity

| Field | Value |
|-------|-------|
| **Nucleus ID** | `n00` |
| **Full name** | N00 Genesis |
| **Domain** | archetype |
| **Sin lens** | Pre-sin archetype |
| **Pillar (definition)** | P02 (Model) |

## Sin Lens

N00 has no sin. It is the pre-sin archetype: the structural template from which all sin-driven nuclei (N01-N07) inherit. Never instantiated for production work; serves as source-of-truth for pillar schemas, kind library, and 12-ISO builders.

## Operational Scope

This nucleus owns work in the **archetype** domain. Tasks routed here when:

- Bootstrap workflow needs the archetype template
- A new community vertical (N08+) is being scaffolded
- 8F structural defaults need to be referenced

## Quality Contract

| Aspect | Value |
|--------|-------|
| Min score to publish | 8.0 |
| Target score | 9.0+ |
| Self-scoring | NEVER (peer review only) |
| 8F mandatory | YES |

## Related Files

- **Agent card**: [N00_genesis/agent_card_n00.md](../agent_card_n00.md)
- **Boot script (Windows)**: `boot/n00.ps1`
- **Boot script (cross-platform)**: `boot/cex_nucleus.sh n00`
- **Per-nucleus rule**: `.claude/rules/n00-*.md` (N07: `n07-orchestrator.md`)

## Routing Hints

This nucleus answers when the user intent maps to:
- **Used as**: archetype reference (not direct dispatch)

See `.claude/rules/n07-input-transmutation.md` for the full verb-to-nucleus mapping.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[agent_card_n00]] | sibling | 0.95 |
| [[n07-orchestrator]] | upstream | 0.85 |
| [[nucleus_def_n00]] | upstream | 0.80 |
