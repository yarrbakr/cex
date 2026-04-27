---
name: evolve-on-low-quality
description: Suggest cex_evolve when an artifact scores below the 8.0 quality floor instead of silently shipping or auto-mutating user work.
when:
  - F7 GOVERN reports a quality score below 8.0 on a freshly produced artifact.
  - Doctor or score sweep identifies an existing artifact below the floor.
  - User asks to "fix the artifacts that turned out bad" or similar evolve-style intent.
kind: skill
pillar: P04
nucleus: n04
quality: null
version: 1.0.0
created: 2026-04-27
updated: 2026-04-27
multi_runtime: true
runtimes: [claude, codex, gemini, ollama]
density_score: 0.85
tags: [skill, autofire, evolve, quality, autowire, layer5]
related:
  - cex_evolve
  - cex_score
  - 8f-reasoning
  - quality_gate
  - revision_loop_policy
---

# Evolve on Low Quality

## When this fires
- F7 GOVERN reports a within-model or council score below 8.0.
- A doctor or score sweep flags an artifact at quality < 8.0.
- The user expresses evolve-style intent (`fix the bad ones`, `melhore os artefatos ruins`).

## What to do
1. SUGGEST `python _tools/cex_evolve.py --target <path>` to the user; do NOT auto-fire on user-authored content without consent.
2. For build outputs from the current 8F run, allow at most 2 retry rounds inside F6 PRODUCE before suggesting evolve.
3. If the user accepts, run `cex_evolve` with sensible defaults: `--max-rounds 2 --target 9.0 --mode heuristic` (heuristic is free; agent mode burns tokens).
4. Capture before/after scores in `.cex/learning_records/` so quality trends are visible later.
5. NEVER mutate the original artifact in place without saving a `.bak` copy.
6. If three consecutive evolve rounds fail to clear 8.0, escalate to the user with the dissent rationales.

## Example
- N03 builds a prompt_template. F7 returns 7.4. Skill surfaces the score and suggests `cex_evolve --target P03/.../prompt_x.md --max-rounds 2`. User accepts. Round 1 reaches 8.6 (passes floor); change is committed.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[cex_evolve]] | downstream | 0.90 |
| [[cex_score]] | sibling | 0.70 |
| [[8f-reasoning]] | upstream | 0.65 |
| [[quality_gate]] | upstream | 0.60 |
| [[revision_loop_policy]] | sibling | 0.55 |
