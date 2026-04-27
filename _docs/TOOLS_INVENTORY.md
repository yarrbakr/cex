---
id: tools_inventory_v1
kind: context_doc
pillar: P04
title: "CEX Tools Inventory -- 154 Python Tools Deep-Scan"
version: 1.0.0
created: 2026-04-27
quality: null
density_score: 0.92
tags: [tools, inventory, autonomous_wiring, deep_scan]
related:
  - plan_autonomous_tool_wiring
  - SELF_EVAL_v1.0.0
---

# CEX Tools Inventory — Deep-Scan of 154 Python Tools

Complete inventory from a 4-agent parallel deep-scan (2026-04-27). Each tool was opened, parsed, and analyzed for purpose, dependencies, side effects, and autonomous-wiring potential.

## Summary

| Category | Count | % | Notes |
|----------|-------|---|-------|
| **Already auto-fired** (hooks/boot/dispatch) | 19 | 12% | cex_doctor, cex_compile, cex_hooks_native, cex_preflight, cex_index |
| **Manual-only** (slash command / CLI / docs) | 51 | 33% | cex_bootstrap, cex_crew, cex_evolve, cex_e2e_test |
| **Fully UNWIRED** (zero refs in operational layer) | 84 | 55% | cex_council, cex_intent_resolver, cex_router_v2, cex_compress, cex_quota_check |
| **Total** | **154** | 100% | -- |

## Wiring Layers

| Layer | When fires | Currently wired | Should wire |
|-------|------------|-----------------|-------------|
| **1. PreSession** | claude SessionStart | cex_bootstrap --check | + cex_quota_check, cex_capability_index, cex_setup_validator |
| **2. Boot pipeline** | Inside boot/n0X.ps1 before claude launches | nothing for N07; resolve_model.ps1 for N01-N06 | + cex_intent_resolver, cex_secretariat, cex_preflight, cex_router_v2, cex_compress |
| **3. PreToolUse hook** | Before claude tool calls | cex_hooks pre-commit | + cex_council (when score >= 9.5), cex_dispatch_validator, cex_audit_security_brand |
| **4. PostToolUse hook** | After Write/Edit | cex_hooks_native | + fan-out: cex_sanitize, cex_compile, cex_score, cex_index, cex_semantic_lint, cex_8f_tagger, cex_8f_normalizer, cex_score_python, cex_wikilink, cex_ripple |
| **5. Stop / Periodic** | Session end + CI cron | cex_doctor on workflow | + cex_evolve, cex_hygiene, cex_taxonomy_scout, cex_model_updater, cex_quality_monitor, cex_flywheel_audit |
| **6. Skill auto-fire** | Context-triggered markdown rules | 4 skills exist | + 15 new (intent_resolution, quota_aware_dispatch, council_on_high_score, evolve_on_low_quality, etc) |

## Top 10 Highest-Leverage Wirings (cross-validated by 4 agents)

| # | Wiring | Layer | Effect | Effort |
|---|--------|-------|--------|--------|
| 1 | **cex_intent_resolver** before every claude launch | 2-Boot | 0 tokens to parse intent; bypass LLM for trivial questions | 30 min |
| 2 | **cex_preflight + cex_secretariat** before dispatch | 2-Boot | Compress 50K → 15K tokens via cex-student (FREE) | 1h |
| 3 | **cex_router_v2** in boot/n07.ps1 (replaces hardcoded `--model claude-opus-4-6`) | 2-Boot | Pick CLI/model dynamically from yaml + quotas | 30 min |
| 4 | **cex_council --auto** post-build when score ≥ 9.5 | 4-PostToolUse | Anti-sycophancy F7c via cross-provider consensus | 45 min |
| 5 | **cex_hooks_native fan-out** to sanitize/compile/score/semantic_lint | 4-PostToolUse | Auto-validation on every Write/Edit | 1h |
| 6 | **cex_evolve sweep** in nightly cron | 5-Periodic | Auto-improve quality < 9.0 artifacts | 30 min |
| 7 | **cex_hygiene scan** in weekly CI | 5-Periodic | R01-R12 drift detection autonomous | 15 min |
| 8 | **cex_signal_watch → inotify** (replace polling) | 4-PostToolUse | Save ~30s per grid dispatch | 1h |
| 9 | **cex_taxonomy_scout** weekly + auto-approve at 8.0+ | 5-Periodic | New kinds discovered from arXiv/IETF/W3C autonomously | 45 min |
| 10 | **cex_continuous daemon** for handoff polling | 5-Periodic | 24/7 dispatch loop without manual triggers | 1h |

## Consolidation Candidates (delete or merge)

### 3 redundant trios

| Group | Tools | Action |
|-------|-------|--------|
| **Evolve trinity** | cex_evolve.py, cex_evolve_below9.py, cex_evolve_ollama.py | Merge into single daemon with `--mode default|below9|ollama` |
| **Wave autofix chain** | cex_wave_autofix.py, cex_wave_autofix_final.py, cex_wave_autofix_joinbackticks.py | Merge into `cex_wave_remediate.py --pass 1/2/3` |
| **Boot patches** | cex_patch_boot_timeout.py, cex_patch_exit_signal.py, cex_fix_boot_banner.py, cex_fix_boot_colors.py, cex_fix_boot_tui.py | Merge into `cex_patch_boot.py --target {timeout, exit, banner, colors, tui, all}` |

### 4 redundant pairs

| Pair | Action |
|------|--------|
| `cex_router.py` + `cex_router_v2.py` | Deprecate v1, migrate all callers to v2 |
| `cex_seed_heuristic.py` + `cex_seed_enrich.py` | Keep heuristic (no Ollama dep), delete enrich |
| `cex_iso_hydrate.py` + `cex_iso_tldr_inject.py` | Merge into `cex_iso_enrich.py --tldr/--sections/--all` |
| `cex_intent.py` + `cex_intent_resolver.py` | Resolver first (0 tokens), intent fallback only if confidence < 60% |

### 5 truly deletable (zero pipeline integration)

| Tool | Why delete |
|------|-----------|
| `cex_cache_audit.py` | Reads local Claude Code transcripts; no integration; observability noise |
| `cex_coverage.py` | Same info from `cex_discovery.py + kinds_meta.json` |
| `cex_cohort_analyzer.py` | N06 commercial-only; not core; move to N02_marketing/ or delete |
| `cex_kind_classifier.py` | Use `jq .cex/kinds_meta.json` instead — pure Python boilerplate |
| `cex_release_check.py` | CI-only; replace with `cex_model_updater --check` chain |

**Net deletion**: ~13 tools (8.4% reduction). 154 → ~141 canonical tools.

## Cross-Tool Synergies (currently uncoordinated)

| Pair | Synergy | Currently |
|------|---------|-----------|
| `cex_quality_monitor` + `cex_nudge` | Quality regression auto-triggers memory nudge | DECOUPLED |
| `cex_signal_watch` + `cex_orchestrate` | Wave completion auto-fires safety-net signals | MANUAL |
| `cex_memory_select` + `cex_retriever` + `cex_wikilink` | Hybrid TF-IDF + BM25 + cross-ref ranking | 3 SEPARATE TOOLS |
| `cex_skill_autocreate` + `cex_skill_improve` | Incremental skill evolution | NO DEDUP |
| `cex_kind_register` + `cex_kind_deps` + `cex_kind_tool_map` | Kind onboarding loop | 3 MANUAL STEPS |
| `cex_doctor` + `cex_8f_tagger` + `cex_8f_normalizer` | Validation cascade | INDEPENDENT |
| `cex_intent_resolver` + `cex_router_v2` + `cex_preflight` | Boot pipeline | NEVER CHAINED |
| `cex_model_updater` + `cex_model_resolver` | Auto-reload on update | NO HOT RELOAD |
| `cex_taxonomy_scout` + `cex_kind_register` | Discovered kinds auto-create builders | MANUAL |
| `cex_score` + `cex_council` | Sycophancy gate when score ≥ 9.5 | DISCONNECTED |

## Integration Gaps Per Tool (worst offenders)

These have specific architectural issues:

| Tool | Gap |
|------|-----|
| `cex_compress` | Heavy LLMLingua-2 model load (transformers); slow first run; no cache |
| `cex_index` | Full-rescan every invocation; no incremental updates via mtime |
| `cex_router` | EMA latency state lost on restart; no persistence |
| `cex_signal_watch` | Polling 30s instead of inotify file watcher |
| `cex_overnight` | "Resource governor" is advisory, not enforcing |
| `cex_kc_index` | Hard-coded OPENAI_API_KEY + SUPABASE; no offline fallback |
| `cex_grid_test` | `time.sleep` blocking; should use ScheduleWakeup + run_in_background |
| `cex_evolve_ollama` | No timeout if Ollama hangs; no recovery |
| `cex_handoff_composer` | Keyword discovery heuristic only; no LLM fallback |
| `cex_ft_train` | No progress tracking; no auto-registration |

## Deep-Scan Categorization (all 154 tools)

For complete per-tool analysis, see audit reports in:
- Chunk A (40 tools): `cex_8f_motor` through `cex_fix_boot_banner`
- Chunk B (40 tools): `cex_fix_boot_colors` through `cex_memory_types`
- Chunk C (37 tools): `cex_memory_update` through `cex_retriever`
- Chunk D (37 tools): `cex_ripple` through `cex_wire_cross_refs`

Each tool documented with: purpose, CLI, internal_deps, external_deps, side_effects, autofire_layer recommendation, and integration gap.

## Strategic Implications

### Why this matters for OSS

1. **Theory said**: "CEX is a typed-knowledge AI brain that compounds across 4 runtimes"
2. **Practice said**: "55% of the brain's tools are disconnected from the boot/runtime flow"
3. **Result**: A new contributor cloning the repo gets 154 tools but only 19 fire automatically. The other 135 are manual-only — exactly the opposite of "compounds".

### Three-tier wiring strategy

**Tier 1 (mandatory, ship-blocking)**:
- Boot pipeline: intent_resolver + preflight + router (3 tools)
- PostToolUse fan-out: sanitize + compile + score (3 tools)
- Periodic: hygiene + evolve sweep (2 tools)

**Tier 2 (high-value, post-launch)**:
- Skills auto-fire: 15 new skill files
- Cross-tool synergy chains (10 pairs)
- Consolidation: delete 5 redundant + merge 7 trios/pairs

**Tier 3 (nice-to-have)**:
- inotify file watching
- Hot-reload on yaml change
- Auto-approval workflows for taxonomy scouts

## Next Step

See `.cex/runtime/plans/plan_autonomous_tool_wiring.md` for the executable spec. Tier 1 ships in v1.1.0 (next minor release).

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[plan_autonomous_tool_wiring]] | upstream | 0.95 |
| [[SELF_EVAL_v1.0.0]] | sibling | 0.85 |
| [[CLAUDE]] | upstream | 0.80 |
| [[cli-reference]] | sibling | 0.70 |
