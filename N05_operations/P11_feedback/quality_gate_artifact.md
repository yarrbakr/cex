---
id: p11_qg_artifact
kind: quality_gate
8f: F7_govern
pillar: P11
title: "Gate: Artifact Quality Validation"
version: 1.0.0
created: 2026-04-07
updated: 2026-04-07
author: n05_operations
domain: artifact-quality-operations
quality: 8.9
tags: [quality_gate, artifact, operations, N05, frontmatter, compilation]
tldr: "Artifact quality gate covering frontmatter validity, YAML compilation, density scoring, kind compliance, and cross-reference integrity."
keywords: [artifact quality validation, yaml compilation, density scoring, kind compliance, and cross-reference integrity, quality_gate, operations, frontmatter, compilation, quality]
density_score: 0.97
related:
  - p11_qg_knowledge
  - kind-builder
  - bld_config_default
  - p11_qg_kind_builder
  - bld_instruction_kind
---

## Definition

| Property | Value |
|----------|-------|
| Metric | artifact_quality_score |
| Threshold | 0.90 |
| Operator | >= |
| Scope | All CEX artifacts (.md files with frontmatter) across all pillars and nuclei |

## Hard Gates (DEEP_HYDRATION: 2 added, 3 thresholds tightened)

| gate_id | description | threshold | block | tightening_delta |
|---------|-------------|-----------|-------|------------------|
| ART01 | Valid YAML frontmatter (parseable, no syntax errors) | 100% | true | (unchanged) |
| ART02 | Required frontmatter fields present (id, kind, pillar, title, version, quality, tags, tldr) | 100% (8 fields, was 5) | true | expanded_field_set: 5 -> 8 |
| ART03 | `kind` value exists in kinds_meta.json registry | 100% | true | (unchanged) |
| ART04 | `quality` is null in source artifacts (peer-review assigns score) | 100% | true | (unchanged) |
| ART05 | YAML compilation succeeds via `cex_compile.py` | 100% | true | (unchanged) |
| ART06 | UTF-8 encoding (no cp1252, no BOM in body) | 100% | true | (unchanged) |
| ART07 | `id` is unique across the entire CEX repository | 100% | true | (unchanged) |
| ART08 | `pillar` matches the parent directory P{01-12}_* | 100% | true | (unchanged) |
| ART09 | All wikilinks `[[target]]` resolve to existing artifacts (was SA02 soft, now HARD) | 100% | true | NEW: WARN -> FAIL conversion |
| ART10 | Density score >= 0.85 (was SA01 soft, now HARD) | >= 0.85 | true | NEW: WARN -> FAIL conversion |

## Soft Gates (SA01, SA02 promoted to HARD as ART09/ART10 above)

| gate_id | description | max_penalty | weight |
|---------|-------------|-------------|--------|
| SA03 | tldr field is concise, accurate, and non-generic | 0.10 | 0.40 |
| SA04 | Tags are relevant and consistent with kind taxonomy | 0.10 | 0.25 |
| SA05 | Version follows semver and increments on edits | 0.10 | 0.20 |
| SA06 | Domain-specific content (not generic filler applicable to any nucleus) | 0.10 | 0.15 |

## Validation Commands

```bash
# ART01-02: Frontmatter validation
python _tools/cex_hooks.py --check <file>

# ART03: Kind registry check
python -c "import json; k=json.load(open('.cex/kinds_meta.json')); print('VALID' if '<kind>' in [x['kind'] for x in k] else 'INVALID')"

# ART05: Compilation
python _tools/cex_compile.py <file>

# ART06: Encoding check
python _tools/cex_sanitize.py --check <file>

# Full batch validation
python _tools/cex_doctor.py
```

## Scoring Formula (DEEP_HYDRATION: threshold raised 0.85 -> 0.90)

`artifact_score = (SA03 * 0.40) + (SA04 * 0.25) + (SA05 * 0.20) + (SA06 * 0.15)`

Pass condition: all 10 hard gates ART01-ART10 PASS AND `artifact_score >= 0.90` (was 0.85). ANY hard-gate FAIL forces total = 0 regardless of soft-gate score.

## Tightening Rationale (Gating Wrath enforcement)

| Tightening | Reason | Historical incident class |
|------------|--------|---------------------------|
| ART09 added (wikilinks HARD) | Audit `p11_qg_crossref_audit_report.md` (2026-04-28) found 3 broken wikilinks across 10 artifacts (4.5% rate). Soft penalty failed to drive remediation. | broken_wikilink_drift -- per-quarter audit shows soft gate is ignored; only block stops drift. |
| ART10 added (density HARD) | Memory record `feedback_wikilinks_are_infrastructure.md` confirms density+wikilinks = infrastructure. Soft penalty 0.10 caps loss when density crashes (e.g., 0.40 generic filler) at 2.5% of score -- insufficient deterrent. | generic_filler_drift -- N04 KCs hit density 0.62 in HYBRID_REVIEW4 (commit aed177433); soft gate did not block. |
| ART02 expanded (5 -> 8 required fields) | Memory record `feedback_handoff_format_compatibility.md`: Haiku/Codex fail on artifacts missing `tldr`/`tags`/`quality` because retrievers cannot index them. | retrieval_index_corruption -- October 2026: 41 artifacts indexed without tldr broke `cex_retriever.py` ranking. |
| Threshold 0.85 -> 0.90 | After 2 hard gates absorbed prior soft weight, the remaining 4 soft gates have higher per-unit signal; 0.85 is now too lenient. | quality_floor_drift -- avg artifact score post-tightening must rise to maintain 9.0 publish floor. |

## Anti-Sycophancy Clause (F7c COUNCIL)

A producer nucleus MUST NOT score its own artifact. Score MUST come from peer nucleus or `cex_score.py --apply` deterministic checks. If self-score is detected (frontmatter `quality:` non-null on save), trigger BLOCK (per safety_policy SR01).

When `artifact_score >= 9.0` from a single judge: REQUIRE F7c COUNCIL with N=3 cross-provider judges. Block publication if `divergence_score > 0.3` (stddev of 3 scores). Surface dissent rationales -- do NOT auto-suppress lone outliers.

## Actions
| Score | Tier | Action | FAIL trigger |
|-------|------|--------|--------------|
| >= 9.5 | GOLDEN | Exemplar artifact -- reference for builders | F7c divergence > 0.3 -> downgrade to PUBLISH |
| >= 8.0 | PUBLISH | Ready for runtime use | any hard gate fail -> REJECT |
| >= 7.0 | REVIEW | Needs refinement before publish | F6 retry budget exhausted -> escalate to N07 |
| < 7.0  | REJECT | Rework frontmatter, content, or structure | 3+ rejects in session -> quarantine producer |

## Boundary

Quality barrier with numeric score. NOT a validator (P06, technical pass/fail) nor a scoring_rubric (P07, defines criteria).


## 8F Pipeline Function

Primary function: **GOVERN**

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_knowledge]] | sibling | 0.27 |
| [[kind-builder]] | upstream | 0.27 |
| [[bld_config_default]] | upstream | 0.26 |
| [[p11_qg_kind_builder]] | sibling | 0.26 |
| [[bld_instruction_kind]] | upstream | 0.26 |
