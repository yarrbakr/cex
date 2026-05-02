---
id: p04_tool_kc_validator
kind: cli_tool
8f: F5_call
pillar: P04
title: "KC Validator -- Knowledge Card Quality Gate"
version: 1.1.0
created: 2026-04-07
updated: "2026-05-02"
author: n04_knowledge
domain: knowledge-quality
quality: null
tags: [tool, n04, kc-validator, quality, frontmatter, density, validation]
tldr: "CLI tool to validate knowledge cards: frontmatter completeness, density scoring, size limits, cross-ref verification, structural compliance. Pre-commit + CI-pipeline gate."
keywords: [kc validator, knowledge card quality gate, frontmatter completeness, density scoring, size limits, cross-ref verification, structural compliance, tool, kc-validator, quality, anti-pattern, filler-detection]
density_score: null
related:
  - p11_qg_knowledge
  - validate
  - p03_sp_kc_auditor
  - p05_cg_cex
  - p11_fb_path_config
  - kc_structure_contract
  - taxonomy_contract
  - freshness_contract
  - quality_gate_knowledge
  - scoring_rubric_knowledge
---

# KC Validator Tool

## Purpose

Validates knowledge cards against the KC Structure Contract before they enter the knowledge graph. Catches defects at creation time, not during audits.

## Usage

```bash
# Validate single KC
python _tools/kc_validator.py validate path/to/kc.md

# Validate all KCs in a directory
python _tools/kc_validator.py validate P01_knowledge/library/kind/ --recursive

# Density-only check (fast)
python _tools/kc_validator.py density path/to/kc.md

# Generate validation report
python _tools/kc_validator.py report --output N04_knowledge/P05_output/kc_validation_report.md
```

## Checks Performed

| Check | Rule | Severity |
|-------|------|----------|
| **Frontmatter completeness** | All 14 required fields present | Critical |
| **Kind validity** | `kind` exists in `.cex/kinds_meta.json` | Critical |
| **Pillar validity** | `pillar` matches `P{01-12}` pattern | Critical |
| **Tag format** | `lowercase-kebab-case`, 3-10 tags | Major |
| **Size limit** | ≤2KB focused, ≤4KB comprehensive | Major |
| **Section order** | H1 → Core → Tables → CEX Integration | Minor |
| **Density score** | ≥0.8 (filler ratio < 20%) | Major |
| **Cross-ref validity** | All `see:` and `related:` links resolve | Major |
| **Code syntax** | Code blocks parse without errors | Minor |
| **quality: null** | New KCs must have `quality: null` | Critical |

## Filler Detection Patterns

| Pattern | Category |
|---------|----------|
| `In this KC we will discuss...` | Meta-commentary |
| `As mentioned above...` | Self-reference |
| `It is important to note that...` | Hedging |
| `This powerful/amazing/great...` | Self-promotion |
| `Let's take a look at...` | Conversational filler |
| Repeated adjectives | Redundancy |

## Output Format

```
[PASS] path/to/good_kc.md (density: 0.93, size: 1.8KB)
[FAIL] path/to/bad_kc.md
  [X] CRITICAL: missing frontmatter field 'tldr'
  [X] MAJOR: density 0.71 (below 0.80 threshold)
  [X] MINOR: section order violation (Tables before Core)

Summary: 45/50 PASS, 5 FAIL (3 critical, 4 major, 2 minor)
```

## Severity Mapping

| Severity | Doctor state | Effect | Examples |
|----------|--------------|--------|----------|
| CRITICAL | FAIL (BLOCKING) | Halt build; no publication | missing kind, broken YAML, quality not null |
| MAJOR | FAIL (HIGH) | Block + retry F6 once | density < 0.80, broken wikilink |
| MINOR | WARN (MEDIUM) | Log + proceed | section order, missing optional field |
| INFO | PASS (OBSERVATION) | Style suggestion | could be denser |

Mapping rule: aligns with `.claude/rules/8f-reasoning.md` Severity Matrix.

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | All KCs passed |
| 1 | One or more CRITICAL failures (blocks commit / CI) |
| 2 | One or more MAJOR failures (gates publish) |
| 3 | Only MINOR failures (warning, non-blocking) |

## Integration

| Hook | Trigger | Action |
|------|---------|--------|
| Pre-commit | `git add *.md` | Auto-validate staged KCs |
| 8F F7 gate | `cex_score.py --pre-check` | Block publish below threshold |
| CI pipeline | PR merge to main | Validate all changed KCs |
| Batch audit | `cex_evolve.py` loop | Feed defects to AutoResearch |
| Daily cron | overnight evolve | Refresh stale + low-density KCs |

## Configuration

Default config can be overridden via `--config` flag or `.cex/kc_validator.yaml`:

```yaml
density_min: 0.80
density_target: 0.85
size_focused_max_kb: 2
size_comprehensive_max_kb: 4
size_hard_cap_kb: 8
required_fields:
  - id
  - kind
  - pillar
  - title
  - version
  - created
  - author
  - domain
  - quality
  - tags
  - tldr
  - keywords
filler_patterns:
  - "in this kc"
  - "as mentioned"
  - "it is important"
  - "let's take a look"
sectioning:
  enforce_h1_match_title: true
  enforce_section_order: true
```

## Anti-Patterns Detected

| Anti-pattern | Severity | Auto-fixable? |
|--------------|----------|----------------|
| `quality: 8.5` on creation | CRITICAL | YES (set to null) |
| Two `quality:` keys in frontmatter | CRITICAL | YES (collapse to null) |
| Missing `tldr` | CRITICAL | NO (manual write) |
| Density < 0.80 | MAJOR | NO (manual rewrite) |
| Tag duplicates kind/pillar | MINOR | YES (auto-strip) |
| Section ordering | MINOR | NO (manual move) |
| Wikilink target missing | MAJOR | NO (manual fix or `cex_index.py` proposal) |
| Non-ASCII in code blocks | MAJOR | YES (`cex_sanitize.py --fix`) |

## Cross-Pillar References

| Pillar | Artifact | Why it matters |
|--------|----------|----------------|
| P06 | [[kc_structure_contract]] | Structural rules this tool enforces |
| P06 | [[freshness_contract]] | Freshness / lifecycle rules (optional `--freshness`) |
| P06 | [[taxonomy_contract]] | Kind / pillar validation source-of-truth |
| P07 | [[scoring_rubric_knowledge]] | Rubric this tool feeds |
| P11 | [[quality_gate_knowledge]] | Quality gate consuming validator output |

## Severity Mapping

| Severity | Doctor state | Effect | Examples |
|----------|--------------|--------|----------|
| CRITICAL | FAIL (BLOCKING) | Halt build; no publication | missing kind, broken YAML, quality not null |
| MAJOR | FAIL (HIGH) | Block + retry F6 once | density < 0.80, broken wikilink |
| MINOR | WARN (MEDIUM) | Log + proceed | section order, missing optional field |
| INFO | PASS (OBSERVATION) | Style suggestion | could be denser |

Mapping rule: aligns with `.claude/rules/8f-reasoning.md` Severity Matrix.

## Cross-Pillar References

| Pillar | Artifact | Why it matters |
|--------|----------|----------------|
| P06 | [[kc_structure_contract]] | Structural rules this tool enforces |
| P06 | [[freshness_contract]] | Freshness / lifecycle rules (optional `--freshness`) |
| P06 | [[taxonomy_contract]] | Kind / pillar validation source-of-truth |
| P07 | [[scoring_rubric_knowledge]] | Rubric this tool feeds |
| P11 | [[quality_gate_knowledge]] | Quality gate consuming validator output |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_knowledge]] | downstream | 0.32 |
| [[validate]] | downstream | 0.28 |
| [[p03_sp_kc_auditor]] | upstream | 0.28 |
| [[p05_cg_cex]] | downstream | 0.25 |
| [[p11_fb_path_config]] | downstream | 0.22 |
| [[kc_structure_contract]] | upstream | 0.50 |
| [[taxonomy_contract]] | upstream | 0.40 |
| [[freshness_contract]] | upstream | 0.32 |
| [[quality_gate_knowledge]] | downstream | 0.40 |
| [[scoring_rubric_knowledge]] | downstream | 0.32 |
