---
id: spec_autonomous_tool_wiring
kind: constraint_spec
pillar: P12
title: "Spec — Autonomous Tool Wiring (User-Centric, 8F-Enforced)"
version: 1.0.0
created: 2026-04-27
updated: 2026-04-27
author: n07_orchestrator
domain: "boot architecture, autonomous orchestration, user UX, 8F enforcement"
quality_target: 9.0
status: SPEC
scope: ".claude/ + boot/ + _tools/cex_hooks_native.py + .cex/config/ + .github/workflows/"
depends_on:
  - _docs/plans/plan_autonomous_tool_wiring.md
  - _docs/TOOLS_INVENTORY.md
  - _docs/SELF_EVAL_v1.0.0.md
tags:
  - spec
  - autonomous
  - tool_wiring
  - 8f_enforcement
  - user_centric
  - oss_readiness
tldr: "Wire all 154 tools to fire autonomously across 4 user-boot scenarios (pure Claude, nucleus dispatch, generic CEX, no-repo). Enforce F1-F8 mechanically via hooks instead of relying on LLM discipline. User never invokes a tool by name -- the 8F pipeline runs by default for every interaction."
density_score: 0.95
---

# Autonomous Tool Wiring — User-Centric, 8F-Enforced

## The Problem

Three architectural gaps verified by deep audit:

### Gap 1: User must know tool names
Out of 154 Python tools, 84 (55%) are fully unwired. A user typing "build me a landing page" gets the LLM's general response instead of the typed-knowledge pipeline (intent resolver → preflight → router → 8F → quality gate). The user shouldn't need to know `cex_intent_resolver` exists.

### Gap 2: 8F is documented but not enforced
The 8F pipeline (F1 CONSTRAIN → F8 COLLABORATE) is documented as mandatory in `.claude/rules/8f-reasoning.md`, but actual LLM compliance is ~30%. F1 (kind resolution), F2 (builder loading), F7 (quality gate), F8 (signal) are skipped because nothing in the runtime forces them.

### Gap 3: Boot path is hardcoded
`boot/n07.ps1` hardcodes `--model claude-opus-4-7` instead of reading `nucleus_models.yaml`. Pre-flight tools (intent resolver, preflight compress, router) exist but never run before the CLI launches.

## User-Centric Vision

The spec is written from the **user's seat**, not the architect's. Four scenarios cover every way a human meets CEX:

### Scenario A: Pure Claude (no nucleus boot)

```
User opens VSCode with Claude Code. Repo is github.com/GatoaoCubo/cex (or template fork).
User types: "build me a knowledge card about prompt caching"
```

Expected autonomous flow (zero manual tool calls):
1. **SessionStart hook** fires `cex_bootstrap --check` → confirms brand configured
2. **SessionStart hook** fires `cex_intent_resolver --warmup` → loads patterns
3. User input parsed by **Skill auto-fire** (`intent_resolution.md`) → calls `cex_intent_resolver` → resolves to `{kind: knowledge_card, pillar: P01, nucleus: N04}`
4. **Skill auto-fire** (`preflight_on_high_token`) compresses context via `cex_secretariat` if input + repo state > 20K tokens
5. LLM follows F1-F8 implicitly (because hook-tracking enforces F8 SIGNAL at end)
6. **PostToolUse hook** fires after Write: `cex_sanitize + cex_compile + cex_score + cex_index + cex_wikilink` (fan-out)
7. **Stop hook** fires: `cex_evolve --quality-below 9.0` if any artifact under floor
8. User sees the artifact land. No `cex_*` invocations in their session.

### Scenario B: Nucleus dispatch via boot/n07.ps1

```
PS> bash _spawn/dispatch.sh solo n07 "consolidate the wave-3 outputs"
```

Expected autonomous flow:
1. **dispatch.sh** runs `cex_quota_check` (Layer 3 PreToolUse — already partially wired)
2. `boot/n07.ps1` runs **Resolve-NucleusModel** (reads yaml — currently bypassed for N07)
3. `boot/n07.ps1` chains: `cex_intent_resolver` → `cex_secretariat` → `cex_preflight_mcp` → `cex_router_v2` → spawn claude with resolved CLI/model
4. N07 boots with compressed context + correct model + cached intent
5. Same Layer 4 + 5 hooks as Scenario A apply.

### Scenario C: Generic CEX boot via boot/cex.ps1

```
PS> .\boot\cex.ps1
```

The generic boot is sin-aware: it asks zero questions but reads `.cex/runtime/last_intent` (cached) or asks user one question. Then routes to the right nucleus boot autonomously based on intent classifier.

### Scenario D: User has no CEX repo, just Claude Code

```
User in any random repo opens Claude Code, types: "what is an 8F pipeline?"
```

Skills mention CEX patterns when keywords appear, suggesting `gh repo clone GatoaoCubo/cex` or a Template-Repository fork. No CEX tools fire (none are present), but the LLM understands the questions if it has ever loaded CEX vocabulary.

## Decisions (collapsed from /guide DPs in plan)

(All DPs from `_docs/plans/plan_autonomous_tool_wiring.md` resolved with sane defaults; user can override post-spec.)

| DP | Decision |
|----|----------|
| **DP1: Aggression level** | **Balanced** -- Layers 1, 4, 5 auto-fire by default; Layer 2 (boot pipeline) opt-in via `CEX_AUTOWIRE=1` env var; Layer 3 selective. |
| **DP2: Boot pipeline orchestrator** | **Python orchestrator** -- new `_tools/cex_boot_pipeline.py` that runs intent + preflight + router + launches CLI. Single entry, easier to test, used by all nucleus boot scripts. |
| **DP3: cex-student integration** | **Opt-in pre-flight** -- runs only when intent complexity score > 0.5 OR explicit `--preflight` flag OR `CEX_AUTOWIRE_PREFLIGHT=1`. Default off to avoid breaking minimal-Ollama setups. |
| **DP4: PostToolUse hook scope** | **Smart triggers** -- single Python entry (`cex_hooks_native.py post-tool-use`) with internal fan-out by file type / path / kind. Prevents triggering all tools on every Write. |
| **DP5: Wiring config location** | **Native locations** -- hooks in `.claude/settings.json`, boot pipeline in `boot/cex_boot_pipeline.py`, periodics in `.github/workflows/cron.yml`. Distributed but discoverable. |

## Artifacts

### Wave 1: Boot Pipeline (Layer 2) — 5 artifacts

| Action | Path | Kind | Notes |
|--------|------|------|-------|
| CREATE | `_tools/cex_boot_pipeline.py` | (script, ~150 lines) | Orchestrator: intent_resolver → secretariat (optional) → preflight (optional) → router_v2 → launch CLI. Reads `nucleus_models.yaml`. Outputs resolved env vars to caller. |
| MODIFY | `boot/n07.ps1` | (script edit) | Replace hardcoded `$cliArgs += "--model", "claude-opus-4-7"` with `Resolve-NucleusModel` call OR `python _tools/cex_boot_pipeline.py --nucleus n07` to get resolved model. |
| MODIFY | `boot/cex_nucleus.sh` | (script edit) | Same pattern for cross-platform users. |
| CREATE | `boot/cex.ps1` (or extend if exists) | (script) | Generic sin-aware boot: read user's last intent or ask 1 question, route to nucleus. |
| EXTEND | `.cex/config/nucleus_models.yaml` | (yaml addition) | Add `boot_pipeline:` block: declares which steps fire (intent_resolver: true, preflight: false, router: true). User-overridable per nucleus. |

### Wave 2: SessionStart Hooks (Layer 1) — 1 artifact

| Action | Path | Kind | Notes |
|--------|------|------|-------|
| MODIFY | `.claude/settings.json` | (json edit) | Extend SessionStart hook to fan out: bootstrap --check, doctor --quick, intent_resolver --warmup, capability_index --refresh. Single hook entry calls `cex_hooks_native.py session-start` which dispatches internally. |

### Wave 3: PostToolUse Fan-Out (Layer 4) — 2 artifacts

| Action | Path | Kind | Notes |
|--------|------|------|-------|
| MODIFY | `_tools/cex_hooks_native.py` | (script edit, ~100 lines added) | Expand `post-tool-use` handler: when Write/Edit on .py → run `cex_sanitize`; when on .md with `bld_*` prefix → run `cex_doctor --partial`; when on artifact .md → run `cex_compile + cex_score_python + cex_wikilink + cex_index --update`; when on `kinds_meta.json` → run `cex_kind_register --validate`. |
| MODIFY | `.claude/settings.json` | (json edit) | Verify PostToolUse matcher on Write+Edit is set. Already wired in v1.0.0; just verify. |

### Wave 4: PreToolUse Hooks (Layer 3) — 1 artifact

| Action | Path | Kind | Notes |
|--------|------|------|-------|
| MODIFY | `.claude/settings.json` + `_tools/cex_hooks_native.py` | (json + script edit) | Add PreToolUse handler: before Bash matching `dispatch.sh` → run `cex_quota_check`; before WebFetch → run `cex_audit_security_brand`; before Write to artifact → run `cex_validator` for frontmatter. Existing F7c COUNCIL wiring (auto-trigger when within-model score >= 9.5) goes here too. |

### Wave 5: Stop / Periodic (Layer 5) — 4 artifacts

| Action | Path | Kind | Notes |
|--------|------|------|-------|
| MODIFY | `_tools/cex_hooks_native.py` | (script edit, `stop` handler) | On session stop: scan `.cex/runtime/signals/`; if any nucleus signaled with quality < 9.0, queue `cex_evolve --target {file}` for next session. |
| CREATE | `.github/workflows/cron_hygiene.yml` | (workflow) | Weekly cron: `cex_hygiene scan --json` → if violations > threshold, open issue. |
| CREATE | `.github/workflows/cron_evolve.yml` | (workflow) | Nightly cron: `cex_evolve sweep --target 8.5 --max-rounds 2` on artifacts updated in last 24h. |
| CREATE | `.github/workflows/cron_taxonomy.yml` | (workflow) | Weekly cron: `cex_taxonomy_scout` for new kinds; auto-PR with confidence-scored candidates. |

### Wave 6: Skills Auto-Fire (Layer 6) — 12 artifacts

| Skill | Trigger | Calls |
|-------|---------|-------|
| `intent_resolution.md` | Free-form user input that mentions kind-like nouns ("agent", "card", "workflow") | `cex_intent_resolver` then proceed |
| `quota_aware_dispatch.md` | About to call `bash dispatch.sh grid` | `cex_quota_check --all` first |
| `council_on_high_score.md` | F7 within-model score reports >= 9.5 | `cex_council --auto --artifact <path>` |
| `evolve_on_low_quality.md` | Score < 8.0 detected on any output | Suggest `cex_evolve` (don't auto-fire to respect user) |
| `compress_on_huge_context.md` | Building prompt > 20K tokens | `cex_compress --target file` first |
| `crew_on_multi_role.md` | User says "team", "crew", "multiple agents" | `cex_crew run` |
| `mission_on_multi_artifact.md` | Plan has >= 3 artifacts | `cex_mission_runner` |
| `gdp_on_subjective.md` | Decision involves tone/audience/style | invoke `/guide` skill |
| `taxonomy_check_before_new_kind.md` | User proposes "let's create a new kind" | 5-question test from `composable-crew.md` |
| `preflight_external_context.md` | Kind has `requires_external_context: true` | `cex_preflight_mcp` |
| `bootstrap_on_first_run.md` | `brand_config.yaml` missing | Run interactive `cex_bootstrap` |
| `consolidate_on_grid_complete.md` | All wave nuclei signaled | `bash dispatch.sh stop` + `cex_score --apply` |

All 12 skills go in `.claude/skills/` with mirror in `.cex/skills/` for non-Claude runtimes.

### Wave 7: 8F Enforcement (mechanical, not advisory) — 3 artifacts

This is the heart of the spec. The 8F pipeline currently relies on LLM discipline (read the rule and follow it). This wave makes 8F **mechanically enforced** via hooks.

| Action | Path | Kind | Notes |
|--------|------|------|-------|
| CREATE | `_tools/cex_8f_enforcer.py` | (script, ~200 lines) | Wraps the LLM session. Tracks F1-F8 stage transitions in `.cex/runtime/8f_state/{session_id}.json`. On F8 COLLABORATE, validates that F1-F7 actually fired (each stage logged a marker). If a stage was skipped, emit a warning to the LLM via SessionStart context injection on next session. |
| MODIFY | `.claude/rules/8f-reasoning.md` | (rule edit) | Add: "F-stage tracking: every stage MUST emit a marker line in stdout: `=== F1 CONSTRAIN ===`, etc. The post-build hook validates all 8 markers were present. Sessions without all markers get flagged in `.cex/runtime/8f_compliance.log`." |
| MODIFY | `_tools/cex_hooks_native.py` | (script edit, `post-tool-use` handler) | Parse stdout for F-stage markers; log compliance per session. |

This shifts 8F from "rule the LLM should follow" to "rule the system measures and reports on".

### Wave 8: User-Facing Doc + Acceptance Tests — 2 artifacts

| Action | Path | Kind | Notes |
|--------|------|------|-------|
| CREATE | `docs/AUTONOMOUS_FLOW.md` | context_doc | User-facing explainer: "When you type X, what fires automatically." Cover all 4 boot scenarios. Aligned with QUICKSTART.md. |
| CREATE | `tests/test_autonomous_flow.py` | (pytest) | Smoke tests: open Claude session → verify SessionStart fired → verify intent_resolver in cache → run grid → verify all 5 layer hooks logged events. |

### Wave 9: New Tools to Cover Theoretical Promises — 4 NEW tools (Tier 1)

Audit found 15 tools the CEX theory implies but don't exist. Tier 1 (must-have for autonomous wiring) adds 4 new tools beyond `cex_boot_pipeline.py` (W1) and `cex_8f_enforcer.py` (W7):

| Action | Path | Purpose |
|--------|------|---------|
| CREATE | `_tools/cex_hook_compiler.py` (~150 lines) | Compile hook-kind artifacts → `.claude/settings.json` entries + register handler in `cex_hooks_native.py`. Closes the gap where hook-builder produces specs but they don't become running hooks. Makes the autowiring itself follow the typed-knowledge pattern. CLI: `--scope path --apply`. |
| CREATE | `_tools/cex_template_init.py` (~120 lines) | Detect when user used "Use this template" on GitHub (vs fork or clone) and run first-time setup: prompts for brand identity, generates `.cex/brand/brand_config.yaml`, populates `.cex/instance/instance_config.yaml`, runs initial `cex_doctor`. Triggered by SessionStart hook when `.cex/brand/.bootstrapped` is missing. |
| CREATE | `_tools/cex_cost_tracker.py` (~180 lines) | Aggregate token + USD costs across all provider calls per session/mission. Reads JSONL log emitted by `cex_router_v2`. Outputs: per-session cost table + per-mission rollup + ROI deltas. README promises "~70% reduction via preflight" -- this tool verifies. CLI: `--session ID --mission NAME --since DATE --json`. |
| CREATE | `_tools/cex_new_nucleus_scaffold.py` (~200 lines) | Clone N00_genesis archetype + assign sin lens + populate 12 pillar dirs → create N08+ community vertical. Theory says "N08+ are community verticals: clone N00, assign a sin, populate 12 pillars" but no dedicated tool. CLI: `--id n08 --domain healthcare --sin "Compassion Wrath" --apply`. Creates: `N08_healthcare/` with 12 pillar dirs + agent_card + nucleus_def + rules. |

### Wave 10: New Tools (Tier 2 high-value, can defer to v1.2.0) — 4 NEW tools

These cover gaps in operational visibility but don't block autonomous wiring:

| Action | Path | Purpose |
|--------|------|---------|
| CREATE | `_tools/cex_runtime_health.py` (~120 lines) | Daemon mode of `cex_quota_check`: continuous probe of all 4 runtimes (Claude/Codex/Gemini/Ollama) every 5min, logs to `.cex/runtime/health.jsonl`. Used by router_v2 to skip dead providers. |
| CREATE | `_tools/cex_doc_gen.py` (~100 lines) | Auto-generate `docs/cli-reference.md` from `--help` output of every `_tools/cex_*.py`. Replaces manual doc maintenance for 145+ entries. CLI: `--check --apply --tool NAME`. |
| CREATE | `_tools/cex_skill_sync.py` (~80 lines) | Sync `.claude/skills/*.md` → `.cex/skills/` mirror on every change (currently manual). Triggered by PostToolUse hook on `.claude/skills/*.md` Write. |
| CREATE | `_tools/cex_compliance_dashboard.py` (~250 lines) | Unified ASCII dashboard: 8F compliance + hygiene drift + quality trends + cost. Reads logs from enforcer + hygiene + score + cost_tracker. Replaces 4 separate report views. CLI: `--web (HTTP) --tsv --since DATE`. |

### Theoretical Tools Identified But Deferred (Tier 3) — 5 NEW tools post-launch

Useful but addressable via extension of existing tools:

| Tool | What it would do | Existing tool to extend instead |
|------|------------------|-------------------------------|
| `cex_council_history.py` | Persist council outcomes, trend analysis | Add `--persist` flag to `cex_council.py` |
| `cex_graph_explorer.py` | Visualize wikilink graph (web/ASCII) | Add `--visualize` to `cex_wikilink.py` |
| `cex_brand_propagator.py` | Re-propagate brand on config change | Add `--repropagate` to `cex_bootstrap.py` |
| `cex_taxonomy_diff.py` | Diff kinds_meta.json between versions | Add `--diff` to `cex_kind_register.py` |
| `cex_artifact_genealogy.py` | Trace builder→artifact provenance | Add `--genealogy` to `cex_8f_tagger.py` |

## Done When

- [ ] **Wave 1**: `cex_boot_pipeline.py` runs end-to-end on a sample intent; produces resolved env vars
- [ ] **Wave 1**: `boot/n07.ps1` reads model from yaml (not hardcoded)
- [ ] **Wave 2**: SessionStart hook fans out to 4 tools; logs visible in `.cex/runtime/hook_log.jsonl`
- [ ] **Wave 3**: PostToolUse hook fans out by file type; verified with smoke test
- [ ] **Wave 4**: PreToolUse F7c COUNCIL wired; auto-fires when within-model score >= 9.5
- [ ] **Wave 5**: 3 cron workflows committed; first run succeeds without manual intervention
- [ ] **Wave 6**: 12 skills committed in `.claude/skills/` + mirrored to `.cex/skills/`
- [ ] **Wave 7**: 8F compliance log shows >= 80% sessions hit all F1-F8 markers
- [ ] **Wave 8**: `tests/test_autonomous_flow.py` passes (smoke + integration)
- [ ] User-facing doc `AUTONOMOUS_FLOW.md` covers all 4 boot scenarios
- [ ] Doctor: 0 FAIL maintained
- [ ] Hygiene scan: 0 new violations introduced

## Acceptance Tests

```bash
# Test 1: Pure-Claude scenario (Scenario A)
echo "build a knowledge card about prompt caching" | claude
# Expect: hook_log.jsonl shows session-start fan-out, intent_resolver hit, post-tool-use fan-out
# Expect: artifact written, scored, indexed, wikilink-wired
# Expect: F1-F8 markers in stdout, compliance log shows 8/8

# Test 2: Nucleus dispatch (Scenario B)
bash _spawn/dispatch.sh solo n07 "test mission"
# Expect: cex_quota_check fired pre-spawn
# Expect: boot/n07.ps1 calls cex_boot_pipeline.py
# Expect: pipeline resolves model from nucleus_models.yaml (not hardcoded)
# Expect: cex_intent_resolver runs before claude launches

# Test 3: 8F compliance regression
python -c "import json; log=json.load(open('.cex/runtime/8f_compliance.log')); print(sum(1 for s in log if s['compliance_pct']==100)/len(log))"
# Expect: >= 0.80 (80% sessions with full F1-F8)

# Test 4: Hook fan-out depth
ls .cex/runtime/hook_log.jsonl
python -c "import json; lines=[json.loads(l) for l in open('.cex/runtime/hook_log.jsonl')]; tools=set(l['tool'] for l in lines if l['event']=='post-tool-use'); print(len(tools))"
# Expect: >= 8 (sanitize, compile, score, index, wikilink, semantic_lint, doctor_partial, kind_register)

# Test 5: Periodic cron presence
ls .github/workflows/cron_*.yml | wc -l
# Expect: 3 (hygiene, evolve, taxonomy)

# Test 6: User never invokes a tool
grep -c "cex_" tests/test_autonomous_flow.py
# Expect: 0 manual invocations -- only assertions on hook outputs
```

## Risks (mitigated)

| # | Risk | Mitigation |
|---|------|-----------|
| 1 | Hook fan-out slows every Write/Edit | All hooks have 20s timeout; expensive ones (cex_score) run async via `&` background |
| 2 | Boot pipeline adds latency | Cache resolved env in `.cex/cache/boot/{nucleus}.json` (5min TTL); skip if cache fresh |
| 3 | cex-student dependency breaks setup | DP3 made it opt-in; default flow works without Ollama |
| 4 | 8F enforcement annoys experienced LLM | Compliance is a LOG, not a gate; flagging only, no merge blocks |
| 5 | Skills auto-fire creates over-reaction | Each skill has explicit trigger conditions + `if user_says_no: skip` clause |
| 6 | Cron workflows hit GitHub API limits | Use built-in GITHUB_TOKEN; permissions: contents: read; rate-limit-aware |
| 7 | PreToolUse blocks legitimate user actions | Whitelist mode: only block specific patterns; default allow |
| 8 | New `cex_boot_pipeline.py` becomes 18th duplicate | Spec mandates: it's a thin wrapper; removes hardcoded model from 7 boot scripts; net negative LOC |

## Wave Order Summary

| Wave | Owner | Effort | Risk | Reversible |
|------|-------|--------|------|------------|
| 1 — Boot pipeline | N03 (engineering) | 2h | Low | Yes |
| 2 — SessionStart hooks | N05 (operations) | 30 min | Low | Yes |
| 3 — PostToolUse fan-out | N05 | 1h | Low | Yes |
| 4 — PreToolUse hooks | N05 | 45 min | Low | Yes |
| 5 — Cron workflows | N05 | 1h | Low | Yes |
| 6 — Skills auto-fire | N04 (knowledge) | 2h | Low | Yes |
| 7 — 8F enforcement | N03 | 2h | Medium | Yes (just don't read the log) |
| 8 — Doc + tests | N04 | 1h | Low | Yes |
| 9 — New Tier-1 tools (4 NEW) | N03 | 2.5h | Low | Yes |
| 10 — New Tier-2 tools (4 NEW, optional v1.2.0) | N03 | 2h | Low | Yes |

**Sequential total**: ~14.5h (with all 10 waves). **Parallelized via /grid**: ~5-6h (waves 1+2+9 first; 3+4+5+6+7+10 parallel; 8 last).
**Minimum-viable scope** (waves 1-9 only, defer Wave 10): ~12.5h sequential, ~4-5h parallelized.

## Out of Scope

- **Distributed tool invocation** across multiple CEX instances (federation) — defer to v2.0
- **Adaptive routing** based on historical success rate (ML-driven model selection) — defer
- **Cross-runtime tool sharing** (using Codex tools from Claude session) — defer
- **User-defined autowire rules** via `.cex/config/autowire.user.yaml` overlay — v1.2.0
- **Visual workflow editor** for hooks — v1.3.0

## What This Spec Fixes

| Before | After |
|--------|-------|
| 84 tools (55%) fully unwired | All 154 tools have an autofire layer assigned |
| Boot hardcodes `claude-opus-4-7` | Boot reads `nucleus_models.yaml` via `cex_boot_pipeline.py` |
| User must invoke tools by name | User types intent; tools fire via 6-layer wiring |
| 8F is "rule LLM should follow" | 8F is "rule system measures + reports compliance" |
| Doctor/sanitize/compile fire on Write only | Full PostToolUse fan-out: 8+ tools per artifact save |
| No periodic maintenance | 3 cron workflows (hygiene, evolve, taxonomy) |
| 4 skills auto-fire | 16 skills auto-fire (4 existing + 12 new) |
| LLM compliance with 8F: ~30% | LLM compliance with 8F: tracked, visible, target >= 80% |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[plan_autonomous_tool_wiring]] | upstream | 0.95 |
| [[TOOLS_INVENTORY]] | upstream | 0.90 |
| [[SELF_EVAL_v1.0.0]] | upstream | 0.85 |
| [[8f-reasoning]] | upstream | 0.85 |
| [[CLAUDE]] | upstream | 0.80 |
| [[n07-orchestrator]] | sibling | 0.75 |
