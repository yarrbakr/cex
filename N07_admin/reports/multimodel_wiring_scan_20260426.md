---
id: multimodel_wiring_scan_20260426
kind: knowledge_card
pillar: P01
title: "Multi-Model Repo Wiring Scan Report"
version: 1.0.0
author: n07_orchestrator
created: "2026-04-26"
updated: "2026-04-26"
quality: null
tags: [scan, wiring, multi-model, open-source, quality]
tldr: "4-model scan (Claude+cex-student+llama+qwen) found 28 issues; 5 CRITICAL, 6 HIGH, 17 LOW."
domain: open-source-readiness
density_score: 0.92
related:
  - self_audit_n03_builder_20260408
  - output_sdk_validation_audit
  - spec_infinite_bootstrap_loop
  - kc_cex_distribution_model
  - spec_claude_native_hardening
---

# Multi-Model Repo Wiring Scan Report

**Date**: 2026-04-26
**Models**: Claude Opus 4.6 (tool-equipped), cex-student (gemma2:9b QLoRA), llama3.1:8b, qwen2.5-coder:7b
**Method**: Same 16KB context dump sent to all 4 models for independent analysis.

## Model Effectiveness

| Model | Depth | Actionable Findings | Unique Findings | Grade |
|-------|-------|---------------------|-----------------|-------|
| Claude Opus 4.6 | Deep (tool-equipped, grep/glob) | 28 | 25 | A |
| cex-student (gemma2:9b FT) | Medium (context-only) | 7 | 3 | B |
| llama3.1:8b | Surface (inventory) | 0 | 0 | D |
| qwen2.5-coder:7b | Surface (overview) | 0 | 0 | D |

**Verdict**: For repo wiring scans, tool-equipped Claude is irreplaceable. cex-student (our fine-tune) added genuine value by finding crew/handoff gaps that Claude's scan de-prioritized. The two generic 7-8B models provided no actionable findings -- they describe what they see but cannot reason about what is missing or broken.

## Consolidated Findings (Deduplicated, Prioritized)

### CRITICAL (5) -- Must fix before open-source release

| # | Issue | Source | Impact |
|---|-------|--------|--------|
| C1 | 73% phantom cross-references: 2,110 of 2,885 `related:` entries in builder ISOs point to non-existent files (old ISO naming from pre-12P refactor) | Claude | Broken knowledge graph; contributors follow dead links |
| C2 | CLAUDE.md model routing table claims "2 Opus + 5 Sonnet" but nucleus_models.yaml has ALL nuclei on opus-4-6 | Claude | Misleading documentation; contributors configure wrong |
| C3 | ISO count math wrong: README/CLAUDE.md say 3,647 but 301x12=3,612 | Claude | Credibility gap in top-level docs |
| C4 | CONTRIBUTING.md kinds_meta.json example format doesn't match actual schema | Claude | Contributor onboarding friction |
| C5 | 3 tools lack `__main__` guards: execute side effects on import/help (cex_wave_autofix_final.py confirmed to modify 80 files on --help) | Claude | Data corruption risk |

### HIGH (6) -- Should fix for quality

| # | Issue | Source | Impact |
|---|-------|--------|--------|
| H1 | Missing crew templates: `p12_ct_cex_full_grid.md` referenced in composable-crew.md but does not exist | cex-student | Grid orchestration is documented but has no template artifact |
| H2 | Missing handoff template manifests: `bld_manifest_crew_template.md`, `bld_manifest_handoff.md` | cex-student | Handoff protocol lacks builder ISO backing |
| H3 | Missing referenced file: `.claude/rules/n07-technical-authority.md` (referenced in CLAUDE.md Pointers table) | Claude | Broken reference in root config |
| H4 | Wikilinks (`[[...]]`) in docs/ break on GitHub | Claude | Docs unreadable on GitHub |
| H5 | 12 tools lack argparse (`--help` returns nothing useful) | Claude | Poor contributor DX |
| H6 | 6 SDK import mismatches (guarded by try/except but technically broken) | Claude | SDK unusable without workarounds |

### LOW (17) -- Nice to have

- Doctor still has ~20 WARNs (density below 0.78 on some ISOs)
- Some docs reference internal wikilinks
- Boot scripts have hardcoded paths
- README could better explain the 300-kind taxonomy
- SDK README mentions "80 real/20 scaffold" -- scaffold modules should be marked
- 2 tools print non-ASCII on Windows terminals
- Several nucleus vocab KCs are stubs
- Compiled/ directory not documented
- No SECURITY.md or CODEOWNERS file
- No GitHub Actions CI wiring for doctor checks
- Missing PR template
- License file exists but not referenced from README
- .gitignore could be more comprehensive
- No CHANGELOG.md
- Package.json/pyproject.toml not configured for pip install
- No pre-commit hook documentation in CONTRIBUTING.md
- Obsidian config files tracked in git (not relevant to open-source consumers)

## Cross-Model Agreement

| Finding | Claude | cex-student | llama | qwen |
|---------|--------|-------------|-------|------|
| Cross-reference phantom links | YES (quantified: 73%) | YES (spotted examples) | no | no |
| Missing crew templates | mentioned | YES (primary finding) | no | no |
| Model routing doc drift | YES | no | no | no |
| Tool safety (__main__ guards) | YES | no | no | no |
| Good directory structure | YES | YES | YES | YES |
| Rich builder ISOs (12 per kind) | YES | YES | YES | YES |

**Cross-model consensus**: The repo has excellent structural foundations (directory hierarchy, builder coverage, CLI tools) but suffers from documentation drift and phantom internal references. All models agreed on strengths; only Claude and cex-student found weaknesses.

## Recommended Fix Order

1. **C5 first** (dangerous tools) -- 10 min, prevents data corruption
2. **C1 next** (phantom refs) -- scripted, ~30 min, biggest quality win
3. **C2 + C3** (doc accuracy) -- 5 min each, credibility fix
4. **C4** (contributing format) -- 5 min, onboarding fix
5. **H1 + H2** (crew/handoff templates) -- 20 min, structural gap
6. **H3** (missing rule file) -- 5 min, broken pointer
7. **H4 + H5** (wikilinks + argparse) -- 30 min combined
8. **H6** (SDK imports) -- 15 min

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[self_audit_n03_builder_20260408]] | sibling | 0.33 |
| [[output_sdk_validation_audit]] | related | 0.31 |
| [[spec_infinite_bootstrap_loop]] | related | 0.30 |
| [[kc_cex_distribution_model]] | sibling | 0.27 |
| [[spec_claude_native_hardening]] | related | 0.27 |
