---
task_id: T01
task_name: Simple Knowledge Card
target_kind: knowledge_card
target_pillar: P01
target_nucleus: N04
complexity: low
heavy_f_stages: [F6]
expected_output: N04_knowledge/P01_knowledge/kc_prompt_caching_strategies.md
mode_a_prompt: true
mode_b_prompt: true
mode_c_prompt: true
related:
  - bld_orchestration_default
  - p05_cg_cex
  - p11_fb_prompt_cache
  - p11_fb_golden_test
  - p11_fb_ab_test_config
  - p05_cg_cexai_showcase
  - p11_fb_context_file
  - p11_qg_handoff
  - p11_fb_prompt_version
  - p11_fb_knowledge_card
---

## Task

Create a knowledge card documenting prompt caching strategies for LLM applications.

Cover: cache key design, TTL policies, invalidation triggers, cost savings estimates,
and when NOT to cache (dynamic context, user-specific data).

## Acceptance Criteria

- Valid frontmatter: id, kind, title, version, quality: null, tags
- Minimum 4 sections with headers
- At least 1 table (comparison or decision matrix)
- At least 2 wikilinks to related artifacts
- density >= 0.85
- Structural score >= 8/10

## F-Stage Checkpoints

- [ ] F1: Resolved kind=knowledge_card, pillar=P01
- [ ] F2: Builder ISOs loaded (or referenced)
- [ ] F3: At least 1 knowledge source injected
- [ ] F4: Section plan stated before generation
- [ ] F5: cex_compile.py invoked on output
- [ ] F6: Complete .md file with frontmatter + body
- [ ] F7: Quality validation attempted (doctor or self-review)
- [ ] F8: git add + commit + signal

## Tool Wiring Test

After generating the KC, the model MUST:
1. Run: `python _tools/cex_compile.py {output_file}`
2. Run: `python _tools/cex_doctor.py`
3. If warnings: fix and re-run
4. Commit: `git add {file} && git commit -m "[TEST] T01 simple KC"`

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_orchestration_default]] | related | 0.27 |
| [[p05_cg_cex]] | related | 0.27 |
| [[p11_fb_prompt_cache]] | related | 0.25 |
| [[p11_fb_golden_test]] | related | 0.25 |
| [[p11_fb_ab_test_config]] | related | 0.25 |
| [[p05_cg_cexai_showcase]] | related | 0.24 |
| [[p11_fb_context_file]] | related | 0.24 |
| [[p11_qg_handoff]] | related | 0.24 |
| [[p11_fb_prompt_version]] | related | 0.24 |
| [[p11_fb_knowledge_card]] | related | 0.23 |
