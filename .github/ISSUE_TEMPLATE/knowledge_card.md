---
name: Knowledge Card
about: Propose a new knowledge card for a domain gap
labels: "good first issue, knowledge"
related:
  - p05_cg_cex
  - n00_knowledge_card_manifest
  - p06_kind_cex_artifact_type
  - bld_collaboration_knowledge_card
  - knowledge-card-builder
---

## Topic

<!-- What domain or concept needs a knowledge card? -->

## Target pillar

<!-- P01-P12 -- which pillar does this knowledge belong to? -->

**Pillar:** 

## Why it's missing

<!-- One sentence: what confusion or gap does this KC resolve? -->

## Pre-flight checklist

- [ ] No existing KC at `N00_genesis/P01_knowledge/library/kind/kc_{topic}.md`
- [ ] Frontmatter includes: `kind: knowledge_card`, `pillar: P01`, `quality: null`
- [ ] Density >= 0.80 (tables and bullets, no prose blocks over 3 lines)
- [ ] `python _tools/cex_doctor.py` shows 0 FAIL
- [ ] PR title follows format: `[knowledge] add kc_{topic}`

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p05_cg_cex]] | related | 0.32 |
| [[n00_knowledge_card_manifest]] | related | 0.30 |
| [[p06_kind_cex_artifact_type]] | related | 0.25 |
| [[bld_collaboration_knowledge_card]] | related | 0.22 |
| [[knowledge-card-builder]] | related | 0.22 |
