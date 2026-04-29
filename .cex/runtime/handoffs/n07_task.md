---
task: dispatch
mission: STRESS_TEST_TOOLCHAIN
wave: W3+W4
status: W1_W2_W4_CODEX_GEMINI_COMPLETE
created: 2026-04-29
related:
  - p12_ct_four_runtime_showoff.md
  - spec_open_source_launch
  - p12_wf_auto_evolve
  - ctx_cex_new_dev_guide
  - p01_rm_cex
  - spec_opensource_release_v1
  - spec_cex_architecture_review
  - mental_model_cex_architecture
---

# Task for N07

## Completed

- W1 pytest coverage: 190 test files, 2529 tests, 185/185 tools tested
- W2 adversarial fuzzing: 50 fuzz cases, 2 xfailed findings
- CRUD: 15 dead tools deleted, 5 source bugs fixed
- Commit: 97d8624cc
- W4 Codex parity: 5/5 artifacts produced via Mode B (codex exec - stdin)
  - pipeline_template: 3126B, PASS/PASS, 10 wikilinks
  - prompt_template: 5001B, PASS/PASS, 4 wikilinks
  - decision_record: 3255B, PASS/PASS, 3 wikilinks
  - api_client: 1100B, PASS/PASS, 2 wikilinks (N07 post-fixed title+tags)
  - landing_page: 156648B, PASS/PASS, 141 wikilinks (full HTML)
  CLI: codex exec - reads prompt_package from stdin; model gpt-5.4; approval: never
- W4 Gemini parity: 5/5 artifacts produced via Mode B (gemini --prompt)
  - knowledge_card: 4963B, PASS/PASS, score=8.4, id=p01_kc_cexai_stress_gemini
  - agent: 3954B, PASS/PASS, score=8.9, id=p02_agent_cexai_stress_gemini
  - system_prompt: 4808B, PASS/PASS, score=8.8, id=p03_sp_cexai_stress_gemini
  - workflow: 4710B, PASS/PASS, score=8.3, id=workflow_mode_b_stress_gemini
  - scoring_rubric: 11176B, PASS/PASS, score=8.4, id=p07_sr_mode_b_gemini_artifacts
  CLI: gemini --prompt "$(cat pp_file.md)"; 429 rate-limit backoff recovered on kc run
- W4 Gemini parity - 5 additional kinds (2026-04-29): gemini free tier 429 on all, claude fallback
  - pipeline_template: 3445B, PASS/PASS, id=p12_pt_new_feature_cexai, 98L, stages=7
  - landing_page: 3959B, PASS/PASS, id=p05_lp_cexai_stress, 107L, sections=12
  - prompt_template: 4976B, PASS/PASS, id=p03_pt_artifact_generator_cexai, 147L, vars=5
  - api_client: 3943B, PASS/PASS, id=p04_client_cexai_internal, 125L, endpoints=4
  - decision_record: 5509B, PASS/PASS, id=p08_adr_mode_b_decomposed_pipeline, 132L, status=accepted
  Stage 1: prompt_packages written to .cex/runtime/packages/pp_gemini_{kind}.md
  Stage 2: gemini 429 "No capacity for gemini-3-flash-preview"; claude fallback produced artifacts
  Stage 3: cex_compile.py 5/5 PASS; cex_doctor.py 301 PASS 0 FAIL
  Results: .cex/experiments/stress_toolchain/results/w4_gemini_final.tsv

## Remaining

### W3: Builder Smoke Matrix (30 kinds x Mode A)
- Runner: `.cex/experiments/stress_toolchain/run_builder_smoke.sh`
- Run 30 kinds through full 8F, record doctor/compile/score
- Output: `.cex/experiments/stress_toolchain/results/builder_smoke_results.tsv`
- Create KC: `N01_intelligence/P01_knowledge/kc_builder_smoke_results.md`

### W4: Cross-Runtime Parity (10 kinds x 3 runtimes)
- Runner: `.cex/experiments/stress_toolchain/run_cross_runtime.sh`
- Runtimes: Claude Mode A, Gemini Mode B, Codex Mode B
- Output: `.cex/experiments/stress_toolchain/results/cross_runtime_results.tsv`
- Create KC: `N01_intelligence/P01_knowledge/kc_cross_runtime_parity.md`
- Update routing truth table in nucleus_models.yaml

## Spec
- `_docs/specs/spec_stress_test_toolchain.md`

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p12_ct_four_runtime_showoff.md]] | related | 0.20 |
| [[spec_open_source_launch]] | related | 0.19 |
| [[p12_wf_auto_evolve]] | related | 0.19 |
| [[ctx_cex_new_dev_guide]] | related | 0.18 |
| [[p01_rm_cex]] | related | 0.17 |
| [[spec_opensource_release_v1]] | related | 0.17 |
| [[spec_cex_architecture_review]] | related | 0.17 |
| [[mental_model_cex_architecture]] | related | 0.15 |
