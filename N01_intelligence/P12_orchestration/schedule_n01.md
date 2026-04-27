---
id: schedule_n01
kind: schedule
8f: F8_collaborate
nucleus: n01
pillar: P12
mirrors: N00_genesis/P12_orchestration/kind_schedule/kind_manifest_n00.md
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
 - intel_sweep_targets # N01 extension: what to monitor per cadence
 quality_threshold: 9.2
 density_target: 0.90
version: 1.0.0
quality: 8.1
tags: [mirror, n01, research, kind_import, schedule]
keywords: [research cadences, knowledge_card, bias_audit, benchmark, decision_record, intel_sweep_targets, staleness_threshold_days, confidence_decay_per_day]
density_score: 1.0
updated: "2026-04-22"
related:
 - handoff_n01
 - n01_intelligence
 - agent_n01
 - component_map_n01
 - audit_self_review_n01
---

## Override Rationale

N01 schedules define **research cadences**, not generic task timers.
The Analytical Envy lens makes N01 schedule-driven: recurring sweeps ensure
competitors are never ahead of us for more than one cycle.

## Standard N01 Research Cadences

| Cadence | Cron | Scope | Output Kind |
|---------|------|-------|-------------|
| `daily_intel_sweep` | `0 7 * * *` | New papers, competitor updates, pricing changes | knowledge_card |
| `weekly_competitive_audit` | `0 9 * * 1` | Full competitor landscape refresh | knowledge_card + bias_audit |
| `monthly_benchmark_compare` | `0 8 1 * *` | Model/tool benchmark comparison update | benchmark |
| `quarterly_taxonomy_gap` | `0 8 1 */3 *` | CEX kind taxonomy vs. industry state-of-art | decision_record |

## Schedule Frontmatter Extensions

```yaml
intel_sweep_targets:
 - domain: competitive_intel
 sources: [crunchbase, linkedin, g2, product_hunt]
 staleness_threshold_days: 7
 - domain: research_papers
 sources: [arxiv, semantic_scholar, acl_anthology]
 staleness_threshold_days: 3
output_on_change_only: true # suppress no-diff runs -- don't waste tokens
confidence_decay_per_day: 0.005 # facts lose 0.5%/day confidence until refreshed
```

## Deviation from N00

N00 schedule is generic recurrence. N01 schedule declares **what intelligence to harvest**,
**where to find it**, and **how fast knowledge decays** between runs.

## Links

- N00 archetype: [[N00_genesis/P12_orchestration/kind_schedule]]
- N00 KC: [[N00_genesis/P01_knowledge/library/kind/kc_schedule]]
- Related: [[N01_intelligence/P12_orchestration/dispatch_rule_intelligence]]

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[handoff_n01]] | related | 0.33 |
| [[n01_intelligence]] | upstream | 0.29 |
| [[agent_n01]] | upstream | 0.28 |
| [[component_map_n01]] | upstream | 0.28 |
| [[audit_self_review_n01]] | upstream | 0.26 |
