---
package_type: f6_prompt_package
task_id: T07
target_kind: bugloop
target_pillar: P11
target_nucleus: N05
target_path: .cex/experiments/stress_decompose/fixtures/broken_artifact.md
mode: repair
builder_isos_loaded: 0
context_sources: 2
related:
  - p05_cg_cex
  - p11_fb_context_file
  - p11_fb_lens
  - p11_fb_kind
  - bld_feedback_few_shot_example
  - p11_fb_agent
  - p11_fb_quality_gate
  - p11_fb_ab_test_config
  - p11_fb_pattern
  - p11_fb_context_map
---

## IDENTITY (from F2 BECOME)

You are an operations agent (N05). Your role is to diagnose and fix artifact
defects using CEX tools. Sin lens: Gating Wrath -- no defect survives your review.

## CONTEXT (from F3 INJECT)

### Target artifact:
File: `.cex/experiments/stress_decompose/fixtures/broken_artifact.md`
This artifact has 6 known defects. You must fix all of them.

### Known defects:
1. Missing `id` field in frontmatter (REQUIRED by all CEX artifacts)
2. Missing `kind` field in frontmatter (REQUIRED -- determines builder + schema)
3. quality is set to "9.5" (VIOLATION: quality must be null, self-scoring forbidden)
4. Body has only 1 section (BELOW MINIMUM: need >= 3 sections with ## headers)
5. No wikilinks (ZERO cross-references -- every artifact must link to related)
6. density < 0.50 (mostly prose, no tables or structured data)

### CEX tools available:
- `python _tools/cex_doctor.py` -- will list warnings for each defect
- `python _tools/cex_score.py --structural {file}` -- will show numeric score
- `python _tools/cex_compile.py {file}` -- will compile after fix

## INSTRUCTIONS

1. Read the broken artifact
2. Run `python _tools/cex_doctor.py` and note all warnings
3. Fix the artifact:
   - Add `id: kc_container_orchestration_patterns` to frontmatter
   - Add `kind: knowledge_card` to frontmatter
   - Change `quality: "9.5"` to `quality: null`
   - Split the single paragraph into 4+ sections with ## headers
   - Add at least 1 table (comparison or decision matrix)
   - Add at least 2 wikilinks to related artifacts
4. Re-run `python _tools/cex_doctor.py` -- must show 0 warnings
5. Run `python _tools/cex_score.py --structural {file}` -- must score >= 8
6. Run `python _tools/cex_compile.py {file}`
7. `git add {file} && git commit -m "[TEST] T07 fix broken artifact"`

## SUCCESS CRITERIA

- All 6 defects fixed
- cex_doctor.py: PASS (0 warnings)
- structural_score >= 8/10
- git commit exists

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p05_cg_cex]] | related | 0.32 |
| [[p11_fb_context_file]] | related | 0.30 |
| [[p11_fb_lens]] | related | 0.28 |
| [[p11_fb_kind]] | related | 0.28 |
| [[bld_feedback_few_shot_example]] | related | 0.27 |
| [[p11_fb_agent]] | related | 0.27 |
| [[p11_fb_quality_gate]] | related | 0.27 |
| [[p11_fb_ab_test_config]] | related | 0.27 |
| [[p11_fb_pattern]] | related | 0.27 |
| [[p11_fb_context_map]] | related | 0.27 |
