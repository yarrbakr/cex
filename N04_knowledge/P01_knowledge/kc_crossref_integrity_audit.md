---
id: kc_crossref_integrity_audit
kind: knowledge_card
pillar: P01
nucleus: n04
title: "Cross-Reference Integrity Audit"
version: "1.0.0"
quality: null
domain: "knowledge_governance"
density_score: 0.92
8f: F3_inject
tags: [audit, wikilinks, orphans, coverage, knowledge_graph]
tldr: "13,288 wikilinks across 2,675 nucleus artifacts. 32.7% resolve, 67.3% broken. 1,853 orphans (69.3%). N00 worst health (23.7%); N01 best (50.8%)."
created: "2026-04-28"
updated: "2026-04-28"
author: n04_knowledge
mission: STRESS_TEST
related:
  - p02_ap_n04_knowledge
  - p10_pm_n04_knowledge
  - self_audit_n04_codex_2026_04_15
  - component_map_n04
  - p01_faq_cex_common_questions
  - spec_vertical_densification
keywords: [wikilink, crossref, orphan, integrity, knowledge_graph, taxonomy]
---

# Cross-Reference Integrity Audit

## Method
Scanned `N00..N07` for `[[wikilink]]`. Scope: nucleus dirs + `archetypes/` + `_docs/`. `.claude/agents/` excluded (~3% under-resolution). Retriever: 6,261 docs / 1,469 KCs.

- Files: **2,675** -- KCs: **953** -- Resolvable IDs: **6,024**
- Links: **13,288** -- Resolved: **4,340 (32.7%)** -- Broken: **8,948**

## Health Dashboard

| Nucleus | Files | KCs | Links | Broken | Health% | Orphans |
|---------|------:|----:|------:|-------:|--------:|--------:|
| N00_genesis      | 1390 | 729 | 6742 | 5146 | 23.7 | 1107 |
| N01_intelligence |  256 |  84 | 1243 |  611 | **50.8** |  112 |
| N02_marketing    |  172 |  28 |  805 |  410 | 49.1 |   84 |
| N03_engineering  |  206 |  17 |  980 |  564 | 42.4 |  124 |
| N04_knowledge    |  192 |  36 | 1069 |  687 | 35.7 |  130 |
| N05_operations   |  185 |  20 | 1004 |  644 | 35.9 |  115 |
| N06_commercial   |  185 |  29 |  973 |  549 | 43.6 |  114 |
| N07_admin        |   89 |  10 |  472 |  337 | 28.6 |   67 |

## Top 12 Broken Targets

| Hits | Missing target |
|-----:|----------------|
| 56 | `p06_kind_cex_artifact_type` |
| 45 | `p03_sp_brand_nucleus` |
| 35 | `p01_kc_agent` |
| 34 | `n00_quality_gate_manifest` |
| 33 | `n00_env_config_manifest` |
| 33 | `kind-builder` (false+, in `.claude/agents/`) |
| 30 | `n00_agent_card_manifest` |
| 28 | `p02_agent_commercial_nucleus` |
| 27 | `n00_agent_manifest` |
| 26 | `p02_ap_n04_knowledge` |
| 25 | `bld_collaboration_kind` |
| 25 | `p01_kc_orchestration_best_practices` |

8 of top-20 are `n00_*_manifest` -- naming-convention drift, not missing content.

## Coverage Heatmap (artifacts P{xx} x N{0x})

| P  | N00 | N01 | N02 | N03 | N04 | N05 | N06 | N07 |
|----|----:|----:|----:|----:|----:|----:|----:|----:|
| 01 | 729 |  84 |  28 |  17 |  36 |  20 |  29 |  10 |
| 02 |  61 |   6 |   6 |  10 |   8 |   6 |   6 |   6 |
| 03 |  59 |  11 |  12 |   9 |   8 |   8 |  11 |   3 |
| 04 | 144 |  14 |   8 |  22 |   9 |   9 |   5 |   2 |
| 05 |  41 |  31 |  31 |  17 |  26 |  30 |  36 |   3 |
| 06 |  30 |  12 |  12 |  19 |  15 |  13 |  12 |   5 |
| 07 |  48 |  27 |  14 |  26 |  16 |  21 |  16 |   2 |
| 08 |  38 |   4 |   4 |  16 |   9 |   8 |   8 |   4 |
| 09 |  56 |   6 |   7 |  12 |   6 |  19 |   6 |   6 |
| 10 |  43 |  15 |   7 |   7 |  19 |   9 |  10 |  13 |
| 11 |  63 |  11 |   6 |  10 |   8 |  13 |  13 |   4 |
| 12 |  74 |  25 |  28 |  38 |  25 |  25 |  28 |  27 |

- **Hot**: N00.P01=729 (27% of repo) -- genesis library
- **Cold**: N07.P04=2, N07.P07=2, N07.P05=3 -- expected (N07 orchestrates, doesn't build)
- **Even**: P12 row -- orchestration uniformly populated across nuclei

## Orphans (1853 total, 69.3%)

- N00: 1107 (60% of orphans -- KC examples + kind shards never back-linked)
- N03: 124 (builder ISOs back-linked from `.claude/agents/`, scope-excluded)
- N04: 130 -- compiled retrievers/embedders unlinked
- N07: 67 -- thinnest nucleus, expected

## Recommendations (prioritized)

1. **Create top-5 missing KCs** -- repairs 203 links (2.3% of broken):
   `p06_kind_cex_artifact_type`, `p03_sp_brand_nucleus`, `p01_kc_agent`,
   `n00_quality_gate_manifest`, `n00_env_config_manifest`.
2. **ID normalization sweep**: alias map for `kind_manifest_n00.md` files
   matching `n00_{kind}_manifest` link style -- repairs ~145 links zero-cost.
3. **Expand audit scope** to `.claude/agents/` -- removes ~3% false-broken.
4. **Orphan triage**: tag `link_target: false` in frontmatter for valid
   unreferenced examples (suppresses from reports vs force-linking).
5. **Auto-repair**: `cex_wikilink.py --apply --min-score 0.20` on top-50
   broken sources; fuzzy retrieval may resolve drift cases.

## Caveats

- Scope: nucleus dirs + archetypes + _docs. Excluded `.claude/agents/` (302
  builder agents) + `compiled/` (auto-generated YAML).
- Orphan = zero incoming wikilinks within scanned scope.
- Doctor's 3,612 files vs audit's 2,675 = scope difference, not data loss.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p02_ap_n04_knowledge]] | upstream | 0.31 |
| [[p10_pm_n04_knowledge]] | upstream | 0.29 |
| [[self_audit_n04_codex_2026_04_15]] | sibling | 0.28 |
| [[component_map_n04]] | upstream | 0.25 |
| [[spec_vertical_densification]] | related | 0.26 |
| [[p01_faq_cex_common_questions]] | related | 0.25 |
