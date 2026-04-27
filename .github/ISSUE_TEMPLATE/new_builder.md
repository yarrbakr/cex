---
name: New Builder
about: Propose or claim a builder for a kind that has none yet
labels: "good first issue, builder"
related:
  - bld_architecture_kind
  - kind-builder
  - p06_kind_cex_artifact_type
  - p05_cg_cex
  - bld_collaboration_kind
---

## Kind

<!-- Which kind? Run: python -c "import json; from pathlib import Path; meta=json.loads(Path('.cex/kinds_meta.json').read_text(encoding='utf-8')); built={p.name.replace('-builder','') for p in Path('archetypes/builders').iterdir() if p.is_dir()}; [print(k) for k in sorted(meta) if k not in built]" -->

**Kind name:** 

## Why it matters

<!-- One sentence: what problem does this builder solve or what artifact does it produce? -->

## Pre-flight checklist

Before opening a PR:

- [ ] Kind exists in `.cex/kinds_meta.json`
- [ ] No builder directory exists at `archetypes/builders/{kind}-builder/`
- [ ] All 12 ISO files are present and non-empty
- [ ] `python _tools/cex_doctor.py` shows 0 FAIL
- [ ] PR title follows format: `[builder] add {kind}-builder`
- [ ] `quality: null` in every frontmatter (no self-scoring)

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_architecture_kind]] | related | 0.40 |
| [[kind-builder]] | related | 0.36 |
| [[p06_kind_cex_artifact_type]] | related | 0.34 |
| [[p05_cg_cex]] | related | 0.32 |
| [[bld_collaboration_kind]] | related | 0.31 |
