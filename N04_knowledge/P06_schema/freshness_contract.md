---
id: p06_schema_freshness
kind: schema
8f: F1_constrain
pillar: P06
title: "Freshness Contract"
version: 1.1.0
created: 2026-03-31
updated: "2026-05-02"
author: n07_orchestrator
domain: knowledge-management
quality: null
tags: [schema, n04, freshness, staleness, monitoring, lifecycle]
tldr: "Staleness rules: 30/60/90 day thresholds by KC type. Auto-flag, review triggers, deprecation policy. ASCII status tags for code-safe rendering."
keywords: [freshness contract, staleness rules, review triggers, deprecation policy, schema, freshness, staleness, monitoring, git log --since, implementation guide, freshness score formula, lifecycle rule]
density_score: null
<<<<<<< HEAD
updated: "2026-05-02"
=======
>>>>>>> mission/self_hydration_n04
related:
  - p10_out_kc_audit_report
  - p11_qg_lifecycle_rule
  - bld_knowledge_card_lifecycle_rule
  - p03_ins_lifecycle_rule
  - bld_collaboration_lifecycle_rule
  - kc_structure_contract
  - taxonomy_contract
  - quality_gate_knowledge
---

# Freshness Contract

## Thresholds by KC Type

| KC Type | Fresh | Aging | Stale | Deprecated |
|---------|-------|-------|-------|------------|
| Platform (API, tools) | <30d | 30-60d | 60-90d | >90d |
| Domain (patterns, methods) | <90d | 90-180d | 180-365d | >1y |
| Kind (CEX structural) | <180d | 180-365d | >1y | >2y |
| Infrastructure | <60d | 60-120d | 120-180d | >180d |
| Vocabulary / glossary | <120d | 120-240d | 240-365d | >1y |
| Memory snapshot | <14d | 14-30d | 30-60d | >60d |

## Actions per State

| State | Status tag | Action | Owner |
|-------|------------|--------|-------|
| Fresh | `[FRESH]` | No action needed | author |
| Aging | `[AGING]` | Schedule review | nucleus owner |
| Stale | `[STALE]` | Flag in output, prioritize refresh | nucleus owner |
| Deprecated | `[DEPRECATED]` | Archive, remove from active injection | N04 + N07 |

> ASCII status tags replace emoji for code-safe rendering on cp1252 / Windows terminals
> (see `.claude/rules/ascii-code-rule.md`).

## Implementation Guide

| Step | Check | Action |
|------|-------|--------|
| Daily | `git log --since="30 days"` on Platform KCs | Flag aging items |
| Weekly | Scan aging KCs | Queue for expert review |
| Monthly | Run freshness audit | Update stale items or deprecate |
| Quarterly | Cross-pillar audit | Sync vocabulary, retire orphans |

### Edge Cases
- **Breaking changes**: Reset threshold to 0 days regardless of type
- **Seasonal content**: Extend threshold by 50% for annual patterns
- **Legacy systems**: Use Infrastructure thresholds even for Platform KCs
- **External-context KCs** (`requires_external_context: true`): treat as Platform tier (web sources change fast)
- **Frozen artifacts** (`frozen: true` in frontmatter): exempt from freshness checks; manual review only

## Freshness Score Formula

```
freshness = max(0, 1 - (days_since_update / threshold_stale))
```

| days_since_update | threshold_stale | freshness |
|-------------------|-----------------|-----------|
| 5 | 90 | 0.94 |
| 30 | 90 | 0.67 |
| 60 | 90 | 0.33 |
| 90 | 90 | 0.00 |
| 120 | 90 | 0.00 (clamped) |

## Audit Tooling

| Tool | Role | Output |
|------|------|--------|
<<<<<<< HEAD
| `cex_doctor.py` | Hard gate -- frontmatter, sizes, no `freshness` enforcement | PASS/WARN/FAIL counts |
=======
| `cex_doctor.py` | Hard gate -- frontmatter, sizes; no `freshness` enforcement | PASS/WARN/FAIL counts |
>>>>>>> mission/self_hydration_n04
| `cex_evolve.py` | Reads freshness; queues stale KCs for refresh loop | per-artifact action queue |
| `cex_compile.py` | Bumps `updated` timestamp on save | side effect |
| `kc_validator.py` | Optional `--freshness` flag rejects deprecated artifacts | validation report |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p10_out_kc_audit_report]] | downstream | 0.30 |
| [[p11_qg_lifecycle_rule]] | downstream | 0.25 |
| [[bld_knowledge_card_lifecycle_rule]] | downstream | 0.22 |
| [[p03_ins_lifecycle_rule]] | upstream | 0.20 |
| [[bld_collaboration_lifecycle_rule]] | downstream | 0.18 |
| [[kc_structure_contract]] | sibling | 0.30 |
| [[taxonomy_contract]] | sibling | 0.28 |
| [[quality_gate_knowledge]] | downstream | 0.25 |
