---
id: mechanic_seed_map
kind: context_doc
pillar: P05
nucleus: n07
title: "Mechanic Tier Seed Map -- CLI Demos + Developer Depth"
version: 1.0.0
quality: null
created: "2026-04-29"
updated: "2026-04-29"
author: n07_orchestrator
tldr: "Maps each Mechanic episode to its developer-depth seed material: CLI tools, KCs, examples, and real terminal output."
tags: [seed_map, mechanic, video_series, wave4]
related:
  - hook-builder
  - showcase_quickstart_guide_cexai
  - bld_collaboration_hook_config
  - bld_architecture_hook
  - p05_cg_cex
  - bld_collaboration_cli_tool
  - n00_hook_manifest
  - hook-config-builder
  - bld_tools_hook
  - p04_hook_pre_commit_qa
---

## Mechanic Tier Profile

**Audience:** Developers, prompt engineers, AI builders
**Analogy set:** Factory, technical, system architecture
**Bloom range:** Apply -> Analyze -> Evaluate (higher floor than Driver)
**Monetization:** $49-99 bundled
**Key difference from Driver:** Real CLI output, reproducible commands, code examples

## Episode-to-Seed Mapping

### Ep01: Typed Knowledge Layer
- **Driver hook:** "Your AI Brain"
- **Mechanic hook:** "Typed Knowledge Layer"
- **CLI demo:** `python _tools/cex_run.py "explain CEXAI" --dry-run`
- **Seeds:**
  - `_tools/cex_run.py` (unified entry point, 490L)
  - `examples/01_hello_agent/` (beginner walkthrough)
  - `N03_engineering/P01_knowledge/kc_cex_tooling_master.md`
  - `.cex/kinds_meta.json` (show the 301 kinds as typed layer)

### Ep02: 8 Functions, Every Time
- **Driver hook:** "How AI Thinks For You"
- **Mechanic hook:** "8 Functions, Every Time"
- **CLI demo:** `python _tools/cex_8f_runner.py "build a knowledge_card about React hooks" --mode A --dry-run`
- **Seeds:**
  - `_tools/cex_8f_runner.py` (2162L, full 8F executor)
  - `_tools/cex_8f_motor.py` (1678L, stage engine)
  - `.claude/rules/8f-reasoning.md` (canonical 8F spec)
  - `N03_engineering/P01_knowledge/kc_8f_pipeline_implementation.md`
  - `examples/02_build_artifact/` (artifact build walkthrough)

### Ep03: 12-Pillar Domain Model
- **Driver hook:** "12 Drawers for Everything"
- **Mechanic hook:** "12-Pillar Domain Model"
- **CLI demo:** `python _tools/cex_doctor.py` (show pillar validation)
- **Seeds:**
  - `N00_genesis/P{01-12}_*/_schema.yaml` (12 pillar schemas)
  - `_tools/cex_doctor.py` (shows pillar compliance checks)
  - `.claude/rules/system-overview.md` (pillar table)

### Ep04: Typed Artifacts at Scale
- **Driver hook:** "Labels That Make AI Smart"
- **Mechanic hook:** "Typed Artifacts at Scale"
- **CLI demo:** `python _tools/cex_taxonomy_scout.py --stats` + `python _tools/cex_hygiene.py --check`
- **Seeds:**
  - `.cex/kinds_meta.json` (301 kinds, machine-readable)
  - `_tools/cex_taxonomy_scout.py` (937L)
  - `_tools/cex_hygiene.py` (1212L, 8 CRUD rules)
  - `N03_engineering/P01_knowledge/kc_construction_laws.md`
  - `archetypes/builders/` (show 12 ISOs per kind)

### Ep05: Multi-Agent Sin Lenses
- **Driver hook:** "7 Experts, 7 Personalities"
- **Mechanic hook:** "Multi-Agent Sin Lenses"
- **CLI demo:** `python _tools/cex_crew.py list` + `python _tools/cex_crew.py show product_launch`
- **Seeds:**
  - `_tools/cex_crew.py` (crew CLI)
  - `_tools/cex_crew_runner.py` (1574L)
  - `N03_engineering/P01_knowledge/kc_dispatch_modes.md`
  - `N03_engineering/P01_knowledge/kc_crew_orchestration_patterns.md`
  - `examples/03_multi_nucleus_crew/` (3-nucleus crew)
  - `.claude/rules/composable-crew.md`

### Ep06: 150+ CLI Commands
- **Driver hook:** "Talk to Your Brain"
- **Mechanic hook:** "150+ CLI Commands"
- **CLI demo:** `ls _tools/cex_*.py | wc -l` + demo 5 core tools with real output
- **Seeds:**
  - All 382 Python tools in `_tools/`
  - `N03_engineering/P01_knowledge/kc_cex_tooling_master.md`
  - `_tools/cex_compile.py`, `cex_doctor.py`, `cex_score.py`, `cex_retriever.py`, `cex_evolve.py`

### Ep07: Commit = Persist Knowledge
- **Driver hook:** "Every Save Makes You Smarter"
- **Mechanic hook:** "Commit = Persist Knowledge"
- **CLI demo:** `git log --oneline --since="1 week ago" | wc -l` + `python _tools/cex_compile.py artifact.md`
- **Seeds:**
  - `N05_operations/P01_knowledge/kc_git_workflow_for_agents.md`
  - `N01_intelligence/P01_knowledge/kc_intelligence_as_digital_asset.md`
  - `_tools/cex_compile.py` (compile flow)
  - `.cex/experiments/` (show experiment tracking via git)

### Ep08: Marketplace for Typed Artifacts
- **Driver hook:** "Trade Your AI's Knowledge"
- **Mechanic hook:** "Marketplace for Typed Artifacts"
- **CLI demo:** `python _tools/cex_retriever.py --query "pricing" --top 5` (cross-repo search)
- **Seeds:**
  - `N01_intelligence/P01_knowledge/kc_collective_cognition_exchange.md`
  - `N06_commercial/P11_feedback/p11_cm_exchange_marketplace.md`
  - `_tools/cex_retriever.py` (TF-IDF similarity)
  - `_tools/cex_index.py` (wikilink graph)

### Ep09: Claude/GPT/Gemini/Ollama
- **Driver hook:** "Works Everywhere"
- **Mechanic hook:** "Claude/GPT/Gemini/Ollama"
- **CLI demo:** Show `nucleus_models.yaml` + `python _tools/cex_router_v2.py --probe all`
- **Seeds:**
  - `.cex/config/nucleus_models.yaml` (multi-runtime config)
  - `_tools/cex_router_v2.py` (routing + tier detection)
  - `N05_operations/P01_knowledge/kc_ollama_deployment_guide.md`
  - `boot/` scripts (n01.ps1 through n07.ps1 + variants)
  - `_docs/specs/spec_8f_decompose.md` (Mode A vs B)

### Ep10: From Zero to AI Brain
- **Driver hook:** "Your AI, Your Rules"
- **Mechanic hook:** "From Zero to AI Brain"
- **CLI demo:** Full setup walkthrough: clone -> bootstrap -> first build -> first crew
- **Seeds:**
  - `examples/06_full_lifecycle/` (end-to-end)
  - `_tools/cex_bootstrap.py` (brand setup)
  - `_tools/cex_setup_validator.py` (prerequisites check)
  - `examples/05_grid_mission/` (advanced dispatch)
  - `docs/QUICKSTART.md` or equivalent

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[hook-builder]] | upstream | 0.29 |
| [[showcase_quickstart_guide_cexai]] | related | 0.29 |
| [[bld_collaboration_hook_config]] | downstream | 0.27 |
| [[bld_architecture_hook]] | downstream | 0.27 |
| [[p05_cg_cex]] | related | 0.25 |
| [[bld_collaboration_cli_tool]] | downstream | 0.25 |
| [[n00_hook_manifest]] | upstream | 0.25 |
| [[hook-config-builder]] | upstream | 0.25 |
| [[bld_tools_hook]] | upstream | 0.25 |
| [[p04_hook_pre_commit_qa]] | upstream | 0.25 |
