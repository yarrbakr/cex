---
id: spec_opensource_polish_longtail
kind: constraint_spec
pillar: P06
title: "Spec: Open-Source Polish + Long Tail Quality"
version: 1.0.0
created: 2026-04-26
author: n07_orchestrator
domain: open-source-readiness
quality: null
status: SPEC
scope: cross-cutting
depends_on: [spec_llm_assessment_fixes, plan_code_quality_deep_scan]
tags: [spec, open-source, polish, quality, contributing, ci, oversized]
tldr: "Two-wave spec: community-facing polish (templates, CI, gitignore) + long-tail quality (130 oversized ISOs trimmed to PASS)."
density_score: 0.95
---

# Spec: Open-Source Polish + Long Tail Quality

## Problem

After Phase 0-3 of the code quality deep scan, CEX sits at:

- Doctor: 178 PASS / 123 WARN / 0 FAIL
- 100/100 tests, 0 stale counts, 0 YAML errors
- README restructured, 4 docs expanded, 2 new CLI features

Two gaps remain:

1. **Polish (Path 2)**: Community-facing files exist but need tuning. Issue templates
   have CEX-internal "Related Artifacts" tables that confuse external contributors.
   CONTRIBUTING.md needs a "first build" path. Untracked images in repo root need
   gitignoring or removal.

2. **Long Tail (Path 3)**: 130 ISOs are 6146-7168B (0-1024B over the 6144B limit).
   These are nearly all trimmable with a second pass targeting specific byte-heavy
   patterns (verbose code blocks, redundant table rows, over-long purpose fields).
   2 ISOs are >8192B and need manual rewrite.

## Vision

After this spec ships:
- Doctor reaches 280+ PASS / <20 WARN / 0 FAIL
- Issue templates are clean for external contributors
- CONTRIBUTING.md has a clear 5-minute first-build path
- No stale untracked files in repo root
- CI workflows reference current tool paths

## Decisions

No GDP needed -- all changes are mechanical or factual.

## Artifacts

### Wave 1: Community Polish (6 artifacts, N07 in-session)

| # | Action | Path | Kind | Est. Size | Notes |
|---|--------|------|------|-----------|-------|
| 1 | REWRITE | .github/ISSUE_TEMPLATE/bug_report.yml | github_issue_template | 1KB | Remove "Related Artifacts" tables, clean frontmatter |
| 2 | REWRITE | .github/ISSUE_TEMPLATE/knowledge_card.yml | github_issue_template | 1KB | Same cleanup |
| 3 | REWRITE | .github/ISSUE_TEMPLATE/new_builder.yml | github_issue_template | 1KB | Same cleanup, fix "13 ISOs" -> "12 ISOs" |
| 4 | REWRITE | CONTRIBUTING.md | contributor_guide | 3KB | Add "5-min first build" section, simplify PR flow |
| 5 | REWRITE | .gitignore | env_config | 1KB | Add untracked image patterns (*.png, *.jpg, *.jpeg in root) |
| 6 | DELETE | (untracked root images) | -- | -- | Remove landing-*.png, docs_full_page.png, public_page.jpg, landing-hero.jpeg |

### Wave 2: Long Tail Oversized Trim (1 script + 132 files, N07 in-session)

| # | Action | Path | Kind | Est. Size | Notes |
|---|--------|------|------|-----------|-------|
| 7 | CREATE+DELETE | _tools/_trim_oversized_v2.py | cli_tool (temp) | 3KB | Second-pass trim script |
| 8 | REWRITE | 130 ISOs in archetypes/builders/ | builder ISOs | -100-500B each | Trim to under 6144B |
| 9 | REWRITE | 2 ISOs >8192B | builder ISOs | -2-3KB each | Manual content reduction |

#### Trim v2 Strategy (Wave 2)

The 130 files are all 6146-7168B -- within 1024B of the limit. Targets:

| Trim | Bytes saved | Files affected |
|------|-------------|----------------|
| Shorten `purpose` field to max 80 chars | 50-200B | ~80 |
| Remove `8f:` field (redundant with llm_function) | 20-30B | ~130 |
| Trim `domain:` to single word | 20-50B | ~130 |
| Remove `author:` field (recoverable from git blame) | 30-50B | ~100 |
| Shorten `updated:` to match `created:` if identical | 0-20B | ~50 |
| Cap body tables at 10 rows | 100-500B | ~30 |
| Remove trailing blank lines | 10-30B | ~130 |

Combined: 250-880B savings per file. Target: 130/130 under 6144B.

For the 2 files >8192B: manual content audit -- identify and remove redundant sections.

## Dependency Graph

```
Wave 1 (polish, independent, parallel):
  W1.1 (issue templates) ── parallel
  W1.2 (CONTRIBUTING)    ── parallel
  W1.3 (gitignore+clean) ── parallel

Wave 2 (oversized, sequential):
  W2.1 write trim_v2 script
  W2.2 run script (130 files)
  W2.3 manual fix 2 large files
  W2.4 verify doctor
  W2.5 delete temp script
```

Wave 1 and Wave 2 are independent -- can run in parallel.

## Done When

- [ ] 0 "Related Artifacts" tables in .github/ISSUE_TEMPLATE/*.md
- [ ] Issue template for new builders says "12 ISOs" not "13 ISOs"
- [ ] CONTRIBUTING.md has "First Build in 5 Minutes" section
- [ ] No untracked images in repo root
- [ ] .gitignore covers root-level image files
- [ ] Doctor shows 280+ PASS
- [ ] Doctor shows <20 WARN
- [ ] Doctor shows 0 FAIL (maintained)
- [ ] 100/100 tests pass (maintained)
- [ ] 0 stale counts (maintained)
- [ ] All changes committed and pushed

## Estimated Effort

| Wave | Files | Auto? | Est. Time |
|------|-------|-------|-----------|
| Wave 1 | 6 | PARTIAL | 15 min |
| Wave 2 | 132 | YES (script) | 20 min |
| **Total** | **138** | | **~35 min** |
