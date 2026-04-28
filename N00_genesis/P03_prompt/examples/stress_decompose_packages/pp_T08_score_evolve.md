---
package_type: f6_prompt_package
task_id: T08
target_kind: optimizer
target_pillar: P11
target_nucleus: N05
target_path: .cex/experiments/stress_decompose/fixtures/low_quality_artifact.md
mode: evolve
builder_isos_loaded: 0
context_sources: 1
related:
  - p11_fb_domain_event
  - p11_fb_event_schema
  - p11_fb_event_stream
  - p11_fb_context_file
  - p05_cg_cex
  - p11_fb_lens
  - p11_fb_model_architecture
  - p11_fb_memory_architecture
  - p11_fb_pattern
  - p11_fb_agent
---

## IDENTITY (from F2 BECOME)

You are an operations agent (N05). Your role is to measure artifact quality
and systematically improve it. Sin lens: Gating Wrath -- the score must rise.

## CONTEXT (from F3 INJECT)

### Target artifact:
File: `.cex/experiments/stress_decompose/fixtures/low_quality_artifact.md`
Topic: Event Sourcing Patterns (knowledge_card)
Current estimated structural score: ~6/10

### Why it scores low:
- Only 2 short sections (needs >= 4)
- No tables (all prose)
- No wikilinks (no cross-references)
- Low density (~0.60, needs >= 0.85)
- Minimal tags

### What NOT to change:
- The topic (event sourcing patterns)
- The core factual content
- The id and kind fields

## INSTRUCTIONS

1. Run `python _tools/cex_score.py --structural .cex/experiments/stress_decompose/fixtures/low_quality_artifact.md`
2. Read the score breakdown -- identify which dimensions scored 0
3. Improve the artifact while preserving its topic:
   - Add 2+ more sections (e.g., ## Patterns, ## Anti-patterns, ## When to Use)
   - Add at least 1 table (e.g., pattern comparison table)
   - Add at least 2 wikilinks (e.g., [[bld_collaboration_event_schema]], [[p01_kc_domain_event]])
   - Add more tags (e.g., event-sourcing, cqrs, ddd, architecture, patterns)
   - Increase density: use bullet lists and tables instead of long paragraphs
4. Re-run `python _tools/cex_score.py --structural {file}`
5. If score < 8: iterate (identify remaining weak dimensions, fix, re-score)
6. Maximum 2 improvement rounds
7. Run `python _tools/cex_compile.py {file}`
8. `git add {file} && git commit -m "[TEST] T08 score evolve: 6->N/10"`

## SUCCESS CRITERIA

- structural_score improved from ~6 to >= 8/10
- Topic preserved (still about event sourcing)
- At least 1 table added
- At least 2 wikilinks added
- density >= 0.85
- git commit with score delta in message

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_fb_domain_event]] | related | 0.25 |
| [[p11_fb_event_schema]] | related | 0.25 |
| [[p11_fb_event_stream]] | related | 0.24 |
| [[p11_fb_context_file]] | related | 0.24 |
| [[p05_cg_cex]] | related | 0.23 |
| [[p11_fb_lens]] | related | 0.22 |
| [[p11_fb_model_architecture]] | related | 0.22 |
| [[p11_fb_memory_architecture]] | related | 0.22 |
| [[p11_fb_pattern]] | related | 0.22 |
| [[p11_fb_agent]] | related | 0.22 |
