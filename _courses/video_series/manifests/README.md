---
id: manifests_readme
kind: instruction
pillar: P12
nucleus: n03
title: Podcast Tour Manifests -- Author Guide
version: 1.0.0
quality: null
created: "2026-05-02"
author: n03_engineering
tags: [manifest, podcast, tour, obsidian, instruction]
related:
  - data_contract_podcast_manifest
  - skill_podcast
  - cex_say_show
  - kc_podcast_production
---

# Podcast Tour Manifests

Each `manifest_ep*.yaml` pairs an episode script's headings with companion
files (knowledge cards, storyboards, cross-pillar artifacts) so that
`/podcast play <ep_id> --tour` not only narrates audio but visually walks
the listener through the supporting repo composition in Obsidian.

## File Layout

```
_courses/video_series/manifests/
  _schema.yaml          -- the data_contract every manifest_ep*.yaml satisfies
  README.md             -- this guide
  manifest_ep01.yaml    -- per-episode tour plan (one per int_ep*.md script)
  manifest_ep02.yaml
  ...
  manifest_ep10.yaml
```

## Pattern (one manifest per episode)

```yaml
---
id: manifest_ep01
episode_id: ep01_what_is_cexai
kind: podcast_manifest
pillar: P06
nucleus: n03
version: 1.0.0
quality: null
script: _courses/video_series/interview/int_ep01_what_is_cexai.md
anchors:
  - script_heading: "Question 2: So What Is It? [2:30-4:30]"
    companion:
      - file: _courses/video_series/companion_kc/kc_ep01_what_is_cexai.md
        heading: "What CEXAI Is"
        dwell_ms: 3000
      - file: N00_genesis/P01_knowledge/library/domain/meta/kc_cex_as_digital_asset.md
        heading: "The X is a Variable -- and an Exchange"
        dwell_ms: 3500
  - script_heading: "Closing [9:00-10:00]"
    go_to_graph: true       # optional; flip to graph view after dwell
    companion:
      - file: _courses/video_series/companion_kc/kc_ep01_what_is_cexai.md
        heading: "Further Reading"
        dwell_ms: 2500
```

## Author Workflow

1. Read the EN script under `_courses/video_series/interview/int_<ep>.md`
   and copy each `### ...` heading verbatim into `script_heading`.
2. Pick 5-10 anchors per episode. The Opening and Closing should each
   have at least one companion. Question sections vary 1-3 companions.
3. For each companion, choose a file that reinforces the spoken content
   without duplicating it. Prefer:
   - The episode's own `companion_kc/kc_ep*` for foundational coverage.
   - The matching storyboard for cinematic visual cuts.
   - Cross-pillar KCs from `N00_genesis/P01_knowledge/library/kind/`
     when the episode references a kind by name (Ep04 is a strong example).
   - Domain KCs in `N00_genesis/P01_knowledge/library/domain/meta/`
     when the script invokes a system-level concept (sins, asset model).
4. Set `dwell_ms` per companion (default 3000). Use 2000-2500 for short
   transitional cards, 4000-4500 for dense reference tables.
5. Use `go_to_graph: true` on the final anchor when an episode wants to
   close on the relationship graph (Ep10 finale uses this).

## Validation

`_tools/cex_doctor.py` validates every manifest under this directory:

- The manifest YAML loads with `yaml.safe_load` (single document).
- Required top-level keys: `id`, `episode_id`, `script`, `anchors`.
- Every `script_heading` exists verbatim in the target `script` file.
- Every companion `file` path resolves on disk.
- Every companion `heading`, when set, exists verbatim in the target file.
- At least 3 anchors and at least 2 distinct companion files per manifest.

`python _tools/cex_doctor.py` runs this check automatically when this
directory exists.

## Driver Tool

```
python _tools/cex_say_show.py \
    --manifest-file _courses/video_series/manifests/manifest_ep01.yaml \
    --silent --dry-run-tour
```

`--dry-run-tour` prints the planned URI sequence without spawning Obsidian
or rendering audio -- useful for CI, validation, and review.

To execute the actual tour with TTS:

```
python _tools/cex_say_show.py \
    --manifest-file _courses/video_series/manifests/manifest_ep01.yaml \
    --voice en-US-AriaNeural "Welcome to CEXAI -- ten episodes ahead."
```

## Anti-Patterns

- Don't reference headings that don't yet exist in the script -- the
  validator FAILS the manifest until the script is updated to match.
- Don't pile 6+ companions onto one anchor -- listener attention breaks
  beyond 3 per section. Spread the load across more anchors.
- Don't mix tour-mode flags with `--show`/`--heading` -- `--manifest-file`
  drives the whole show on its own.
- Don't author manifests for non-existent episodes; create the
  `int_ep*.md` script first.

## Cross-Pillar Footprint

The 10 manifests collectively surface 32 distinct files spanning:
- 10 companion knowledge cards (one per episode)
- 10 storyboards (one per episode)
- 1 universal LLM techniques cross-reference KC
- 5 kind KCs from `N00_genesis/P01_knowledge/library/kind/`
- 3 domain meta KCs from `N00_genesis/P01_knowledge/library/domain/meta/`
- 3 rules files from `.claude/rules/` (8F, RACI, system-overview)

This footprint is what turns the podcast into a guided tour of the
codebase -- not just narrated text but a walkthrough of the actual
artifacts the episodes describe.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[data_contract_podcast_manifest]] | upstream (schema) | 0.95 |
| [[skill_podcast]] | downstream (consumer) | 0.85 |
| [[cex_say_show]] | downstream (driver) | 0.85 |
| [[kc_podcast_production]] | related (production recipe) | 0.55 |
| [[dr_podcast_stack]] | upstream (stack rationale) | 0.45 |
