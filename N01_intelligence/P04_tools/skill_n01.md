---
id: skill_n01
kind: skill
8f: F5_call
nucleus: n01
pillar: P04
mirrors: N00_genesis/P04_tools/kind_skill/kind_manifest_n00.md
mirror_version: 1.0.0
promoted_from: null
overrides:
 tone: analytical, source-citing, exhaustive
 voice: third-person academic
 sin_lens: Analytical Envy
 required_fields:
 - sources
 - confidence_score
 - last_verified
 - verification_steps # N01 extension: explicit source-check protocol
 quality_threshold: 9.2
 density_target: 0.90
version: 1.0.0
quality: 7.8
tags: [mirror, n01, research, kind_import, skill]
keywords: [source verification, cross_reference, locate_primary_source, confidence_output, extraction timestamp, time-series confidence interval, verification_steps]
density_score: 1.0
updated: "2026-04-22"
related:
 - bld_collaboration_skill
 - agent_n01
 - bld_architecture_skill
 - bld_memory_skill
 - skill_n04
---

## Override Rationale

N01 skills emphasize **source verification** as a first-class step, not an afterthought.
Every skill that produces claims must declare how those claims are verified.
The sin lens (Analytical Envy) drives skills to go deeper than requested:
if 1 source exists, N01 finds 3; if 3, it finds the primary source.

## N01 Skill Signature Extensions

Every N01 skill manifest adds:

```yaml
verification_steps:
 - step: locate_primary_source # find original paper/repo/doc
 - step: cross_reference_n_sources # min 3 independent confirmations
 - step: check_recency # last_updated within acceptable window
 - step: flag_contradictions # surface conflicting evidence explicitly
confidence_output:
 per_claim: true # confidence score attached to each claim
 overall: true # aggregate confidence for the skill run
```

## N01 Skill Categories

| Category | Examples | Verification Emphasis |
|----------|---------|----------------------|
| `competitive_intel` | competitor_scan, pricing_audit | Cross-ref 3+ public sources |
| `paper_review` | arxiv_digest, benchmark_compare | Original paper + 2 critiques |
| `market_research` | tam_estimate, segment_profile | Cite analyst report + primary data |
| `knowledge_harvest` | url_to_kc, pdf_to_kc | Source URL + extraction timestamp |
| `trend_detection` | signal_monitor, trend_spike | Time-series confidence interval |

## Deviation from N00

N00 skill is tool-agnostic. N01 skill hardwires `verification_steps` into every run.
A skill that cannot cite its sources is not a valid N01 skill.

## Links

- N00 archetype: [[N00_genesis/P04_tools/kind_skill]]
- N00 KC: [[N00_genesis/P01_knowledge/library/kind/kc_skill]]
- Related: [[N01_intelligence/P04_tools/search_strategy_n01]]

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_collaboration_skill]] | downstream | 0.48 |
| [[agent_n01]] | upstream | 0.45 |
| [[bld_architecture_skill]] | downstream | 0.40 |
| [[bld_memory_skill]] | downstream | 0.40 |
| [[skill_n04]] | sibling | 0.40 |
