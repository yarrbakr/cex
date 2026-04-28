---
id: p11_qg_crossref_audit_report
kind: quality_gate
pillar: P11
8f: F7_govern
title: "Gate: Cross-Reference Audit (N03 Top-10 Wikilink Files)"
version: 1.0.0
created: 2026-04-28
updated: 2026-04-28
author: n05_operations
domain: cross-reference-integrity
mission: STRESS_TEST_DECOMPOSE
wave: 1
task: T09
quality: null
tags: [quality_gate, audit, wikilinks, crossref, N05, N03, integrity, P11]
tldr: "Wikilink resolution audit on the 10 most-linked .md files in N03_engineering. 67 wikilinks scanned, 53 valid (79%), 14 broken (21%) -- 12 pillar-dir misuses + 2 word references."
keywords: [cross-reference audit, wikilink resolution, broken links, integrity gate, N03 engineering, pillar references, semantic links]
density_score: 0.92
related:
  - p11_qg_artifact
  - p11_qg_knowledge
  - p11_fb_audit_log
  - kc_8f_decomposition
  - p01_kc_signal
---
## Definition
A wikilink is broken when the link target does not resolve to any known
artifact id (frontmatter `id:` field) or filename stem in the indexed
repository tree. This gate verifies that artifacts cross-referencing each
other do so against actual targets, not orphaned stubs or word tokens
incorrectly wrapped in `[[...]]`. Broken wikilinks erode the navigation
graph used by `cex_index.py`, `cex_retriever.py`, and the semantic
linter, so they are tracked as P11 feedback signals.
## Methodology
| Step | What | Tool |
|------|------|------|
| 1 | Enumerate `.md` files in N03_engineering | `Path.rglob('*.md')` |
| 2 | Count `[[...]]` matches per file | regex `\[\[([^\]\|]+)(?:\|[^\]]+)?\]\]` |
| 3 | Rank by total wikilinks, take top 10 | sort desc |
| 4 | Build global ID index (frontmatter `id:` + filename stem) | scan N00..N07, archetypes, _docs, .claude |
| 5 | Classify each wikilink: `valid` if target in index, else `broken` | set membership |
| 6 | Aggregate counts and surface broken targets | report |
Index size: 10,155 unique IDs across the indexed roots.
Files surveyed: 207 in `N03_engineering/` (195 contain wikilinks).
## Audit Results -- Top 10 Files
| # | File | Total | Valid | Broken | Status |
|---|------|------:|------:|-------:|--------|
| 1 | `N03_engineering/README.md` | 12 | 0 | 12 | FAIL |
| 2 | `N03_engineering/P03_prompt/prompt_template_engineering.md` | 10 | 10 | 0 | PASS |
| 3 | `N03_engineering/P12_orchestration/p12_pt_8f_decomposed.md` | 8 | 8 | 0 | PASS |
| 4 | `N03_engineering/P12_orchestration/crews/p02_ra_integrator.md` | 6 | 5 | 1 | WARN |
| 5 | `N03_engineering/P11_feedback/quality_gate_engineering.md` | 6 | 5 | 1 | WARN |
| 6 | `N03_engineering/rules/n03-builder.md` | 5 | 5 | 0 | PASS |
| 7 | `N03_engineering/agent_card_n03.md` | 5 | 5 | 0 | PASS |
| 8 | `N03_engineering/P12_orchestration/workflow_spec_to_code.md` | 5 | 5 | 0 | PASS |
| 9 | `N03_engineering/P12_orchestration/workflow_node_8f_step.md` | 5 | 5 | 0 | PASS |
| 10 | `N03_engineering/P12_orchestration/workflow_engineering.md` | 5 | 5 | 0 | PASS |
| -- | TOTAL | 67 | 53 | 14 | 79% valid |
## Broken Wikilink Inventory
| File | Broken target | Class | Recommended fix |
|------|---------------|-------|-----------------|
| README.md | `P01_knowledge` | pillar-dir | replace with non-link `**P01 Knowledge**` or link to pillar KC |
| README.md | `P02_model` | pillar-dir | same |
| README.md | `P03_prompt` | pillar-dir | same |
| README.md | `P04_tools` | pillar-dir | same |
| README.md | `P05_output` | pillar-dir | same |
| README.md | `P06_schema` | pillar-dir | same |
| README.md | `P07_evals` | pillar-dir | same |
| README.md | `P08_architecture` | pillar-dir | same |
| README.md | `P09_config` | pillar-dir | same |
| README.md | `P10_memory` | pillar-dir | same |
| README.md | `P11_feedback` | pillar-dir | same |
| README.md | `P12_orchestration` | pillar-dir | same |
| crews/p02_ra_integrator.md | `wikilink` | word-ref | the document references the word `wikilink`; switch to inline code `wikilink` |
| P11_feedback/quality_gate_engineering.md | `wikilinks` | word-ref | same; use inline code |
## Failure Class Breakdown
| Class | Count | % of broken | Why it happens |
|-------|------:|------------:|----------------|
| `pillar-dir` | 12 | 86% | Author wraps directory name in `[[...]]` expecting a link to the pillar. CEX has no pillar-index artifact; either create one (`p08_pi_pillar_index`) or use bold/italic instead. |
| `word-ref` | 2 | 14% | Author quotes the word `wikilink` itself inside `[[...]]`. Use backticks for inline code references to avoid linter false positives. |
| `id-mismatch` | 0 | 0% | (no occurrences) Would mean a real artifact is referenced under the wrong id. |
| `orphan-stub` | 0 | 0% | (no occurrences) Would mean an artifact was deleted but references remain. |
## Severity Mapping
Per `.claude/rules/8f-reasoning.md` Severity Matrix:
| Finding | Severity | Reasoning |
|---------|----------|-----------|
| README.md 12 broken pillar links | MEDIUM | Localized to a single file, not blocking; misuse of wikilink syntax for human-readable directory names. |
| 2 word-token wikilinks | OBSERVATION | Cosmetic; affects linter output but no graph degradation. |
## Pass / Fail
| Criterion | Threshold | Observed | Result |
|-----------|-----------|----------|--------|
| Resolution rate top-10 | >= 80% | 79.1% (53/67) | NEAR-PASS |
| Resolution rate excl. README | >= 95% | 100% (53/53) | PASS |
| Critical-class broken (id-mismatch / orphan-stub) | 0 | 0 | PASS |
| Pillar-dir broken | 0 | 12 | FAIL (advisory, MEDIUM) |
Overall gate: WARN. The graph is healthy outside README.md; recommend
fixing README.md as a follow-up by either creating pillar-index artifacts
([[p11_qg_artifact]]-style) or removing the wikilink wrapping for
directory names.
## Recommendations
| # | Action | Owner |
|---|--------|-------|
| 1 | Replace README.md `[[P0X_*]]` with bold-text + relative path | N03 (file owner) |
| 2 | Optionally create 12 `pillar_index` artifacts (one per pillar) so wikilinks resolve | N00 (archetype layer) |
| 3 | Fix two word-token wikilinks (`wikilink`, `wikilinks`) -> backticks | N03 |
| 4 | Add wikilink-shape lint to `cex_doctor.py` to flag pillar-dir patterns | N05 |
## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_artifact]] | sibling | 0.40 |
| [[p11_qg_knowledge]] | sibling | 0.32 |
| [[p11_fb_audit_log]] | related | 0.30 |
| [[kc_8f_decomposition]] | upstream | 0.28 |
| [[p01_kc_signal]] | related | 0.22 |
