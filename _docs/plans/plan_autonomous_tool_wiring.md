# Plan: Autonomous Tool Wiring -- Connect 154 Tools so LLM Uses Them Without User Invocation

**Created**: 2026-04-27
**Author**: N07 Orchestrator
**Status**: DRAFT (awaiting /guide decisions)
**Next**: `/guide` -> `/spec` -> `/grid` -> `/consolidate`

## The Goal

Make CEX **autonomously self-orchestrating**: when the user types a single sentence, the LLM (me, N07) automatically chains the right tools without the user invoking them. Currently 84 of 154 tools (55%) are fully UNWIRED -- they exist on disk but nothing triggers them automatically.

The theory says CEX is "an AI brain that compounds". The practice says: only 12% of tools fire autonomously. The other 88% wait for someone to explicitly call them.

## Current State (data-driven audit)

| Bucket | Count | % | Examples |
|--------|-------|---|----------|
| **Auto-fired** (hooks/boot/dispatch) | 19 | 12% | cex_doctor, cex_compile, cex_hooks_native, cex_preflight |
| **Manual-only** (slash commands / rules / docs) | 51 | 33% | cex_bootstrap, cex_crew, cex_evolve, cex_e2e_test |
| **Fully UNWIRED** (zero refs in operational layer) | **84** | **55%** | cex_council, cex_intent_resolver, cex_router_v2, cex_compress, cex_quota_check |

**Concrete gap**: when N07 boots, it does NOT call cex_intent_resolver (free), cex_preflight (could use cex-student for ~70% reduction), or cex_router_v2 (pick CLI/model). It hardcodes `claude --model claude-opus-4-6` in `boot/n07.ps1` and starts.

## Vision: 5-Layer Autonomous Wiring

```
USER INPUT (single sentence)
        |
        v
+------- LAYER 1: PreSession --------+
| Triggered by: claude SessionStart  |
| - cex_bootstrap --check            |
| - cex_quota_check --cache          |
| - cex_capability_index --refresh   |
+------------------------------------+
        |
        v
+------- LAYER 2: Pre-flight (BOOT) -+
| Wired into: boot/n07.ps1           |
| - cex_intent_resolver (free)       |
| - cex_preflight (cex-student)      |
| - cex_router_v2 (pick model)       |
| - resolve_model.ps1 (read yaml)    |
+------------------------------------+
        |
        v
+------- LAYER 3: PreToolUse hook ---+
| Triggered by: claude PreToolUse    |
| - cex_council (when score >= 9.5)  |
| - cex_dispatch validate            |
+------------------------------------+
        |
        v
+------- LAYER 4: PostToolUse hook --+
| Triggered by: claude PostToolUse   |
| - cex_sanitize (on Write/Edit)     |
| - cex_doctor (on Write/Edit)       |
| - cex_compile (on .md change)      |
| - cex_index (after artifact ship)  |
| - cex_score (on signal complete)   |
+------------------------------------+
        |
        v
+------- LAYER 5: Stop / Periodic ---+
| Triggered by: Stop hook + CI cron  |
| - cex_evolve (quality < 9.0)       |
| - cex_hygiene scan (weekly)        |
| - cex_model_updater (weekly)       |
| - cex_flywheel_audit (daily)       |
+------------------------------------+
```

## Tool Categorization (every UNWIRED tool gets a layer)

### Layer 1: PreSession (10 tools)
| Tool | Trigger | Effect |
|------|---------|--------|
| `cex_bootstrap --check` | SessionStart | Verify brand configured |
| `cex_quota_check --cache` | SessionStart | Check provider quotas |
| `cex_capability_index --refresh` | SessionStart | Load nucleus capabilities |
| `cex_release_check` | SessionStart (CI only) | Verify release readiness |
| `cex_setup_validator` | SessionStart (first run) | Validate dev env |
| `cex_doctor --quick` | SessionStart | Snapshot health |
| `cex_index --build` | SessionStart (lazy) | Refresh search index |
| `cex_intent_resolver --warmup` | SessionStart | Pre-load patterns |
| `cex_kind_index --refresh` | SessionStart | Refresh kinds_meta |
| `cex_path_resolver` | SessionStart | Resolve cross-platform paths |

### Layer 2: Pre-flight (BOOT pipeline) (8 tools)
| Tool | Position | Effect |
|------|----------|--------|
| `cex_intent_resolver` | BEFORE claude launches | Parse intent free, populate env |
| `cex_preflight` | AFTER intent | Compress context using cex-student |
| `cex_preflight_mcp` | AFTER preflight (N07 only) | Gather external MCP context |
| `cex_router_v2` | AFTER preflight | Pick CLI + model dynamically |
| `cex_compress` | INSIDE preflight | LLMLingua compression for huge contexts |
| `cex_quota_check --runtime` | BEFORE router pick | Check provider availability |
| `cex_cli_resolver` | BEFORE launch | Resolve CLI binary path |
| `cex_model_resolver` | BEFORE launch | Resolve full model slug from alias |

### Layer 3: PreToolUse hooks (6 tools)
| Tool | Trigger condition | Effect |
|------|-------------------|--------|
| `cex_council --auto` | within-model score >= 9.5 | Auto-invoke cross-provider review |
| `cex_dispatch_validator` | Before bash dispatch.sh | Validate handoff structure |
| `cex_audit_security_brand` | Before WebFetch | Block sensitive-domain fetches |
| `cex_input_validator` | Before commit | Validate frontmatter |
| `cex_sandbox_check` | Before code execution | Verify safe environment |
| `cex_brand_check` | Before brand-touching ops | Check brand_config exists |

### Layer 4: PostToolUse hooks (already partially wired -- complete) (12 tools)
Currently wired via `.claude/settings.json` PostToolUse on Write/Edit:
- ✓ `cex_hooks_native.py post-tool-use`

What that hook should ALSO call (currently doesn't):
| Tool | When | Effect |
|------|------|--------|
| `cex_sanitize --check` | After Write/Edit on .py/.ps1/.sh | Block ASCII drift |
| `cex_compile <file>` | After Write/Edit on .md | Auto-compile to .yaml |
| `cex_index --update <file>` | After artifact ship | Update search index |
| `cex_doctor --partial` | After Write on builder ISO | Quick check |
| `cex_score --apply` | On signal complete | Auto-score |
| `cex_semantic_lint` | After Write on .md | Cross-ref validation |
| `cex_8f_tagger` | After artifact creation | Auto-tag 8F provenance |
| `cex_8f_normalizer` | After 8F trace | Normalize cross-runtime |
| `cex_validator` | After frontmatter change | Schema validation |
| `cex_density_check` | After body edit | Density floor check |
| `cex_iso_completeness` | After builder ISO | All-12 check |
| `cex_kind_registry_sync` | After kinds_meta change | Propagate to indices |

### Layer 5: Stop / Periodic (24 tools)
**Stop hook** (after claude session ends):
- `cex_evolve --quality-below 9.0` (auto-improve low-quality)
- `cex_compile --all --dirty-only` (compile pending)
- `cex_index --rebuild` (full reindex)
- `cex_doctor` (final health check)
- `cex_consolidate` (signal aggregation)
- `cex_handoff_archive` (cleanup)

**Periodic CI cron** (weekly/daily):
- `cex_hygiene scan` (drift detection R01-R12)
- `cex_quota_check --all` (track usage)
- `cex_model_updater` (auto-PR on new versions)
- `cex_flywheel_audit` (full system audit)
- `cex_token_efficiency_check` (track token economy)
- `cex_taxonomy_audit` (kind drift)
- `cex_orphan_scan` (find new orphans)
- `cex_dead_link_check` (broken wikilinks)
- `cex_test_runner --tier core` (CI gate)
- `cex_e2e_test --smoke` (smoke tests)
- `cex_benchmark` (perf regression)
- `cex_cohort_analyzer` (user cohorts -- if instrumented)

### Layer 6: Skills auto-fire (context-triggered, no boot/hook needed) (15+ tools)
Skills are context-triggered Markdown rules under `.claude/skills/`. Already 4 exist:
- ✓ `cross_wave_cleanup.md`
- ✓ `shared_file_proposal.md`
- ✓ `new_nucleus_bootstrap.md`
- ✓ `auto_accept_handoff.md`

NEW skills to add (one per use case):
| Skill | Auto-fires when | Calls |
|-------|-----------------|-------|
| `intent_resolution.md` | User input is vague | `cex_intent_resolver` |
| `quota_aware_dispatch.md` | About to dispatch heavy work | `cex_quota_check` + `cex_router_v2` |
| `council_on_high_score.md` | within-model score >= 9.5 | `cex_council --auto` |
| `evolve_on_low_quality.md` | Score < 8.0 detected | `cex_evolve --apply` |
| `compress_on_huge_context.md` | About to send >20K tokens | `cex_compress` |
| `crew_on_multi_role.md` | User asks for "team"/"crew" | `cex_crew run` |
| `mission_on_multi_artifact.md` | >=3 artifacts to build | `cex_mission_runner` |
| `gdp_on_subjective.md` | Decision is subjective | invoke /guide skill |
| `taxonomy_check_before_new_kind.md` | User proposes new kind | 5-question test |
| `preflight_external_context.md` | Kind requires_external_context=true | `cex_preflight_mcp` |
| `bootstrap_on_first_run.md` | brand_config missing | `cex_bootstrap` |
| `consolidate_on_grid_complete.md` | All nuclei signaled | `bash dispatch.sh stop` + scoring |
| `dispatch_monitor_after_grid.md` | After /grid call | start Monitor |
| `hygiene_check_before_release.md` | About to tag release | `cex_hygiene scan --strict` |
| `audit_on_security_change.md` | Editing .github/workflows | run security checks |

## Decision Points (to address via /guide)

### DP1: How aggressive should auto-firing be?
Options:
1. **Conservative** -- only Layer 4 (PostToolUse) + Layer 5 (Stop) automated; Layers 1-3 stay manual or opt-in via env vars.
2. **Balanced (recommended)** -- Layers 1, 4, 5 auto; Layer 2 (boot) opt-in via `CEX_AUTOWIRE=1` env var; Layer 3 selective (only safety-critical hooks).
3. **Maximum** -- All 5 layers auto-fire by default. User overrides via env flags.

Why this matters: aggressive wiring means MORE side effects per session. If something breaks, contributor has more state to debug.

### DP2: Should the boot pipeline be a single Python orchestrator or a chain of shell scripts?
Options:
1. **Python orchestrator** -- `_tools/cex_boot_pipeline.py` runs intent + preflight + router + launches CLI. Single entry, easier to test.
2. **Shell chain** -- `boot/n0X.ps1` calls each tool sequentially via subprocess. Closer to current pattern, more inspectable per step.
3. **Hybrid** -- Python orchestrator for the resolver/preflight/router; shell wrapper for CLI launch.

### DP3: How does cex-student (FT model) actually get invoked?
Currently it's referenced in `nucleus_models.yaml` as `secretariat tier` fallback but has NO actual integration with my boot path.
Options:
1. **Always-on pre-flight** -- cex-student runs on every dispatch (free, ~5s overhead).
2. **Opt-in pre-flight** -- only when intent complexity score > threshold.
3. **Skip pre-flight** -- keep current state (no cex-student usage), document as future work.

### DP4: PostToolUse hook scope
Current hook in `.claude/settings.json` calls `cex_hooks_native post-tool-use` on every Write/Edit. Should we:
1. **Keep it minimal** (current) -- single Python entry that fans out internally.
2. **Expand fan-out** -- hook calls 6+ tools (sanitize, doctor partial, compile, index, score, semantic_lint).
3. **Smart triggers** -- only fire relevant tools based on file type / path / kind.

### DP5: Where does autonomous wiring CONFIG live?
Options:
1. **`.cex/config/autowire.yaml`** -- new dedicated config file declaring "tool X fires on event Y when condition Z".
2. **In each layer's natural location** -- hooks in `.claude/settings.json`, boot pipeline in `boot/n07.ps1`, periodics in `.github/workflows/cron.yml`. Distributed but native.
3. **Centralized in `.cex/skills/autowire_*`** -- skill-based declarative wiring.

## Effort Map

| Wave | Layer | Tools wired | Effort |
|------|-------|-------------|--------|
| 1 | Layer 4 (PostToolUse expansion) | 12 tools | 1 hour |
| 2 | Layer 1 (SessionStart) | 10 tools | 30 min |
| 3 | Layer 2 (Boot pre-flight pipeline) | 8 tools | 2-3 hours |
| 4 | Layer 5 (Periodic CI cron) | 12 tools | 1 hour |
| 5 | Layer 6 (Skills auto-fire) | 15 skills | 2-3 hours |
| 6 | Layer 3 (PreToolUse safety) | 6 tools | 1 hour |
| 7 | Documentation + verification | -- | 1 hour |

**Total**: ~10-12 hours sequential, ~4-6 hours parallelized via grid.

## Risks

| # | Risk | Mitigation |
|---|------|-----------|
| 1 | Auto-firing breaks existing manual workflows | Feature-flag each layer via env vars (`CEX_AUTOWIRE_BOOT=0` to disable Layer 2) |
| 2 | Pre-flight adds latency to every operation | Aggressive caching in `.cex/cache/preflight/`; skip if cache fresh |
| 3 | cex-student hallucination breaks pre-flight | Validate output schema; fall back to direct claude on parse fail |
| 4 | PostToolUse fan-out slows Write/Edit | Async/background where possible; timeout 20s per tool |
| 5 | CodeQL flags subprocess calls in boot | Already mitigated in W2 of CodeQL spec |
| 6 | Hook recursion (cex_doctor triggers itself) | Hook config has `excludeFromHooks: cex_*` patterns |

## Out of Scope (future plans)

- **Distributed tool invocation** across multiple CEX instances (federation)
- **Adaptive routing** based on historical success rate (ML-driven model selection)
- **Cross-runtime tool sharing** (using Codex tools from Claude session)
- **User-defined autowire rules** via `.cex/config/autowire.user.yaml` overlay

## Next Steps

1. `/guide` to walk through DP1-DP5 (5 decisions, ~10 min)
2. `/spec` based on chosen options (writes detailed wave-by-wave spec)
3. `/grid` to dispatch waves (parallelizable to 5-6 hours)
4. `/consolidate` to verify autonomous wiring works end-to-end

## Acceptance Test (when this plan ships)

```bash
# Smoke test: user types a single sentence
echo "build me a knowledge card about prompt caching" | claude

# Without manual tool calls, the LLM should AUTOMATICALLY:
# 1. cex_intent_resolver runs (Layer 2) -> {kind: knowledge_card, pillar: P01, nucleus: N04}
# 2. cex_preflight runs (Layer 2) -> compressed context via cex-student
# 3. cex_quota_check runs (Layer 1) -> picks free Ollama or cheap cloud
# 4. cex_router_v2 runs (Layer 2) -> selects appropriate CLI
# 5. CLI builds artifact via 8F
# 6. PostToolUse hook (Layer 4) -> cex_sanitize + cex_compile + cex_score
# 7. Stop hook (Layer 5) -> cex_evolve if quality < 9.0
# 8. CI cron (Layer 5) -> cex_hygiene weekly drift detection
# 
# Net: ZERO manual tool invocations. 154 tools self-orchestrate.
```

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[CLAUDE]] | upstream | 0.85 |
| [[n07-orchestrator]] | upstream | 0.95 |
| [[spec_repo_clarity_and_runtime_parity]] | sibling | 0.80 |
| [[SELF_EVAL_v1.0.0]] | upstream (data source) | 0.90 |
