# Changelog

All notable changes to CEXAI are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/).
This project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.5.0] - 2026-04-28 — 8F Decomposition + STRESS_TEST Baseline + Tier System

Two architectural shifts: 8F can now decompose across model tiers (Mode A monolithic vs Mode B decomposed), and the cross-runtime STRESS_TEST establishes empirical baselines for tool/runtime compat. Tier-aware routing keeps cheap models on Stage 2 (F6 PRODUCE) while reasoning stays on Stage 1.

### Added

- **8F Decomposition Architecture (MISSION_8F_DECOMPOSE)**:
  - Mode A (monolithic): single capable model runs F1-F8 (Opus, Sonnet)
  - Mode B (decomposed): Stage 1 capable model runs F1-F4 -> writes prompt_package -> Stage 2 cheap model runs F6 only -> Stage 3 tools handle F7-F8 (Haiku, Gemini Flash)
  - `cex_router_v2.get_mode(model)` auto-detects mode from `nucleus_models.yaml` tiers
  - `prompt_package` artifact template at `N00_genesis/P03_prompt/tpl_prompt_package.md`
  - Spec at `_docs/specs/spec_8f_decompose.md`
  - 4 dedicated commits: W1 prompt package interface, W2 pipeline + structural rubric, W3 signal gate + tier routing, finalize wire-up
- **STRESS_TEST mission baseline**: 16 commits documenting tool_runtime_compat across Claude/Codex/Gemini/Ollama. Establishes which kinds work on which tier.
- **Tier system in `nucleus_models.yaml`**: `full_8f`, `f6_generation`, `preflight_aux`, `local_f6`, `unsupported`.
- **Structural score v2** (`_tools/cex_structural_score.py`) -- replaces ad-hoc density scoring with kind-aware rubric.
- **Handoff format compatibility**: Haiku-friendly handoff template ensures decomposed dispatch works on cheap models.
- **N02 STRESS_TEST oss_launch_announcements** prompt_template (4 platforms: HN, Reddit, X, LinkedIn) with elevated Creative Lust copy.
- **N06 STRESS_TEST content_monetization** for cexai (4-tier pricing, $1.08M Y1 target).
- **N04 STRESS_TEST kc_crossref_integrity_audit** (live data: 92.8% resolution, 296 broken, 446 orphans).
- **N05 STRESS_TEST tool_runtime_compat benchmark** -- empirical compat matrix.

### Changed

- **`cex_compile.py`**: now wires structural score into compile pipeline.
- **Boot scripts**: each nucleus boot now consults the tier system before dispatch.
- **Model override priority**: env > CLI > YAML; race-condition guard added on handoff overwrite.

### Verified

- doctor: 0 FAIL
- structural score v2: applied to 280+ artifacts
- decomposed dispatch round-trip: Haiku Stage 2 produces compliant artifacts when Opus pre-compiles the package

### Deferred to v1.6.0

- Stage 2 prompt_package size optimization (current avg ~4KB, target ~2KB)
- Local-tier (Ollama fine-tuned) Mode B integration
- Multi-Stage 2 fan-out (parallel cheap-model produce)

---

## [1.4.0] - 2026-04-28 — wrap_main Migration + Showoff Pipeline Hardening

Eight commits across W1-W3e: 8F enforcer wiring, agent-IO migration for the bulk of the toolchain, and the cex_showoff cross-runtime smoke pipeline. After v1.3.0 introduced `cex_agent_io.py`, this version migrates 94 tools to `wrap_main()` so every CLI gains `--agent-io` truncation + metadata for free, and patches several showoff-runtime regressions discovered during the migration sweep.

### Added

- **`_tools/cex_8f_enforcer.py` wiring**: F1-F8 marker chain reaches production code paths. `--mark Fx` now invoked from canonical builders + sub-agents during real builds.
- **Wikilink autofix in agent-IO migration**: tools that read `[[ref]]` syntax now detect drift via `cex_wikilink.py` and emit suggestions in `--agent-io` mode.

### Changed

- **94 tools migrated to `wrap_main()`** for autonomous CLI usage (W2 pass). Each tool now honors `--agent-io` to apply 200-line/50KB truncation + `[exit:N | Xms]` metadata tail. Unaffected for legacy invocations.
- **10 orphan tools deleted** (W3): defunct experiments and superseded helpers removed from `_tools/`.
- **7 remaining tools wired with `wrap_main`** (W3): completing the migration started in v1.3.0.
- **`cex_showoff.py`** (W3b/c/d/e): four sequential fixes
  - W3b: missing `sys` import
  - W3c: Windows bash resolution (handoff path lookup)
  - W3d: bash hardcoded path in showoff consolidate
  - W3e: handoff body f-string regression (was emitting literal `{wave_n}`)

### Verified

- doctor: 0 FAIL
- sanitize: 0 ASCII issues across migrated tools
- showoff smoke: 4-runtime grid (claude+codex+gemini+ollama) reaches Wave 5 cleanly

### Deferred to v1.5.0

- 8F enforcer compliance metric (still 0% in v1.4.0 because builders are wired but no production run produced enough markers yet)
- ANSI stripping in PowerShell boot scripts (cosmetic, low impact)
- Tips Thinking sweep on argparse default error messages

---

## [1.3.0] - 2026-04-27 — Agent-IO Helper, Per-Verb Help, Stdin Separation

Aligns CEX tool output with the 7 agent-CLI principles from
[*"CLI is All Agents Need -- Part 2"*](https://www.reddit.com/r/LocalLLaMA/comments/1rso48p/cli_is_all_agents_need_part_2_misconceptions/)
(LocalLLaMA, 2026). User asked for an audit; v1.3.0 ships the fixes for all 7 gaps.

### Added

- **`_tools/cex_agent_io.py` (NEW, ~260 LOC)** -- shared helper module with 7 functions:
  - `agent_print(stdout, stderr, exit_code, started_at)` -- emits `[exit:N | Xms]`
    metadata tail and `--- stderr ---` separator on failure (article Sec 3.2 + 3.4).
  - `truncate_or_file(content, max_lines=200, max_bytes=51200, label)` -- article
    Sec 3.1 truncation: writes overflow to `.cex/runtime/tmp_output/<label>-XXX.txt`
    and returns first-200-lines + truncation marker + grep/tail hint.
  - `read_content(arg, stdin_flag, stdin_path)` -- article Sec 2.5 stdin separation.
    Supports `--stdin` flag, literal `-`, or `@path/to/file` prefix.
  - `strip_ansi(text)` -- article Sec 3.3 ANSI escape removal.
  - `error_with_tip(message, hint, usage, example)` -- article Sec 2.1 Tips Thinking
    error formatter.
  - `wrap_main(main_fn, argv, label)` -- decorator: any tool with
    `def main(argv) -> int` opts into agent-IO via `--agent-io` flag.
  - `maybe_print_verb_help(argv, verb_help_dict)` -- article Sec 2.1 per-verb help
    resolver. Detects `tool <verb> --help` without argparse subparsers refactor.
- **`_docs/audit_cli_principles_v1.md`** -- maps each article principle to CEX
  state at v1.2.0 + the v1.3.0 fix.
- **`_docs/specs/spec_v1_3_0_cli_principles_tuning.md`** -- mission spec.
- **22 per-verb help endpoints** across 9 standardized tools (cex_doctor,
  cex_8f_enforcer, cex_cost_tracker, cex_quota_check, cex_preflight,
  cex_skill_sync, cex_runtime_health, cex_doc_gen, cex_compliance_dashboard).

### Changed

- **`_tools/cex_hooks_native.py`** -- `_run()` now separates stderr with
  `--- stderr ---` marker on non-zero rc (article Sec 3.2: "always attach stderr
  on failure"). Empty stderr collapses to no-op. Hooks themselves return rc=0
  unchanged.
- **`_tools/cex_skill_log.py`** -- `--stdin` flag + `@file` prefix on `--note`.
  Avoids JSON+shell double-escape hell when notes contain quotes/newlines.
- **`_tools/cex_handoff_composer.py`** -- `--stdin` flag + `@file` prefix on
  `--task`. The dispatch hot path: agents now pipe long task descriptions
  without shell escape concerns.
- **`_tools/cex_doctor.py`** -- new `--agent-io` flag captures output, applies
  200-line/50KB truncation, appends `[exit:N | Xms]` metadata. The `summary`
  verb auto-applies. Default invocation unchanged.
- **`_tools/cex_runtime_health.py`, cex_doc_gen.py, cex_skill_sync.py,
  cex_compliance_dashboard.py** -- entry-point switched to `wrap_main()` so
  `--agent-io` flag enables truncation + metadata for free.

### Verified

- doctor: 301 PASS / 0 WARN / 0 FAIL (legacy invocation unchanged)
- sanitize: 0 ASCII issues across all touched files
- 22/22 per-verb help endpoints (`tool <verb> --help`) print verb-specific text
- doctor `summary`: 326-line output -> 200 visible lines + `--- output truncated
  (326 lines, 24.0KB) ---` + path + grep hint + `[exit:0 | XXXXms]` tail
- handoff_composer `--stdin`: accepts `task with "quotes" and \`backticks\``
  via pipe without escape errors
- hooks_native `_run()`: combined output now has `--- stderr ---` separator
  when sub-tool returns non-zero (verified via session-start which has 2
  steps that legitimately exit non-zero in dev mode)

### Deferred to v1.4.0

- Migrating the remaining 154 tools (organic adoption as touched)
- ANSI stripping in non-CLI surfaces (PowerShell boots, hooks)
- Auto-routing dispatch handoffs to use `--stdin` for task content
- Tips Thinking sweep on argparse.error() default messages

---

## [1.2.0] - 2026-04-27 — Telemetry, Tier-3 Dashboards, CLI Standardization

Resolves all 11 items from the v1.1.0 known-issues + REFINE_v1.1 backlog plus
3 drift findings. Output: autowire is now observable end-to-end through one
command (`cex_runtime_health.py`), and tool ergonomics align across the catalog.

### Added

- **`cex_skill_log.py`** -- best-effort JSONL logger for skill auto-fire events.
  Writes to `.cex/runtime/skill_log.jsonl`. Never raises (skill hot path).
- **`cex_runtime_health.py`** -- single dashboard rolling 5 telemetry layers
  (hook fan-out, boot pipeline, 8F compliance, skill auto-fire, cost). Verbs:
  `status` / `json` / `watch`.
- **`cex_doc_gen.py`** -- auto-generates `docs/CLI_REFERENCE.md` from each
  tool's `--help`. 164 tools categorized into 11 groups. Verbs: `generate` /
  `scan` / `check`.
- **`cex_skill_sync.py`** -- mirror `.claude/skills/` <-> `.cex/skills/` so
  Claude / Codex / Gemini / Ollama runtimes see identical skill catalogs.
  Verbs: `status` / `apply` / `diff`.
- **`cex_compliance_dashboard.py`** -- single-file HTML dashboard rolling the
  same 5 telemetry layers as `cex_runtime_health` plus 8F compliance gauge.
  Verbs: `build` / `open` / `stdout`.
- **`docs/CLI_REFERENCE.md`** -- generated catalog of all 164 tools.
- **`_docs/CLI_CONVENTION.md`** -- documents the positional-subcommand rule
  + migration policy (deprecate flag form in v1.3.0, remove in v2.0.0).
- **`_docs/specs/spec_v1_2_0_debt_cleanup.md`** -- 367-line spec with 5 DPs,
  6 waves, dependency graph, acceptance criteria.

### Changed

- **PreToolUse matcher**: `Bash|WebFetch|Write` -> `Bash|WebFetch|Write|Skill`.
  Every Skill invocation now reaches the harness hook and is logged via
  `cex_skill_log.py`. DP1 implemented at the harness layer (zero touches to
  the 50 skill files).
- **`cex_8f_enforcer.py`**: added `--nucleus` flag (overrides `CEX_NUCLEUS`
  env var) and positional verbs `mark` / `check` / `report` / `watch` /
  `parse`. All flag forms preserved.
- **`cex_cost_tracker.py`**: positional verbs `aggregate` / `record` /
  `report` / `session` / `mission`.
- **`cex_doctor.py`**: positional verbs `check` / `summary` / `fix`.
- **`cex_quota_check.py`**: positional verbs `check` / `cache` / `report`.
- **`cex_preflight.py`**: positional verbs `stats` / `clean` / `compile` /
  `phase0`.
- **`cex_boot_gen.py`**: rewrote template-render path. The two embedded PS1
  templates now use `.format(**locals())` with pre-extracted compound
  expressions (`title`, `equals_50`, `flags_array_part`, `cli_upper`,
  `task_suffix_display`, `handoff_resolved`). Smoke test: 21/21
  (7 nuclei x 3 cli) renders cleanly. Generated boot scripts now include the
  pipeline-first `resolve_model.ps1` block, matching the live n01-n06
  hand-edits from v1.1.0.

### Fixed

- Generator no longer emits literal `{nuc_upper}`, `{model}`, `{meta["title"]}`
  placeholders. v1.0.0 regression -- the substitution call was missing.
  Live boot scripts were unaffected (pre-regression generation + later
  hand-edits), but regenerating today now works correctly.

### Verified

- doctor: 301 PASS / 0 WARN / 0 FAIL
- sanitize: 0 ASCII issues across `_tools/`
- `cex_runtime_health status`: GREEN-1 (only 8F compliance below target,
  documented as v1.3.0 work pending builder marker integration)
- `cex_skill_sync status`: detects 10 content-drift skills (not blocking; 
  separate maintenance action -- run `apply` to mirror)
- `cex_doc_gen check`: 160/164 tools have parseable `--help` (4 are library
  modules without CLI surface)

### Deferred to v1.3.0

- Wire `cex_8f_enforcer mark Fx` into canonical builder ISOs (compliance
  remains 0% until the marker chain reaches production builders)
- Apply `cex_skill_sync apply` (separate maintenance action)
- Resolve template wikilink leak `[[p04_cli_{{TOOL_SLUG}}]]` found during
  autowire fan-out
- Flag-form deprecation warnings on the 5 standardized tools

---

## [1.1.0] - 2026-04-27 — Autonomous Tool Wiring

Validates and ships the autowire infrastructure (commit `5f8cb839a`) introduced
after v1.0.0. PostToolUse fan-out (compile + score + wikilink + lint + 8f_tag),
SessionStart 6-tool warmup, PreToolUse safety gate, Stop signal, PostCompact
re-warm, F3b PERSIST sub-step. 22 auto-fire skills + 3 cron workflows
(hygiene, evolve, taxonomy).

### Fixed (v1.1.0 blockers from REFINE_v1.1 report)

- **SessionStart hook rc=2 (70.8% failure rate)** — `cex_preflight.py --quick` was an
  invalid flag; replaced with `--stats` (read-only fast path). Each fan-out step
  now wraps in try/except and logs `degraded: true` instead of propagating
  non-zero rc upward. Hook itself always returns 0.
- **Boot pipeline only wired for N07** — `boot/_shared/resolve_model.ps1` now
  calls `cex_boot_pipeline.py` first (intent resolver -> router_v2 -> preflight
  cache + boot_log audit), with the legacy YAML regex parser as fallback. All
  six builder nuclei (N01-N06) + N07 now share the same resolution chain. Set
  `CEX_SKIP_BOOT_PIPELINE=1` to force legacy path.
- **`cex_cost_tracker.py` KeyError on empty data** — `roi_delta()` empty path
  returned wrong schema (key `reduction` instead of `reduction_pct`). Both paths
  now return identical 4-key dict so `_print_aggregate` and `_print_mission`
  work on fresh installs with zero cost rows.

### Validated (REFINE_v1.1 mission)

- 1779 PostToolUse events captured during a single 7-minute N07 session — every
  Write triggers compile -> score + wikilink + lint + 8f_tag fan-out. The
  autowire is multiplicative: ~50 tool reactions per human action.
- N04 smoke test PASSED end-to-end: dispatched, produced kc_autonomous_orchestration
  (3860 words, density 0.92, 15 wikilinks), Stop hook fired with quality_score 9.0,
  exited cleanly.
- Wikilink auto-injection confirmed: 6 handoff files received auto-generated
  `## Related Artifacts` tables with TF-IDF-ranked siblings.

### Known Issues (deferred to 1.2.0)

- `cex_8f_enforcer.py --report` shows 0% F1-F8 compliance because no production
  code path calls `--mark Fx` during real builds yet. Tool is wired; canonical
  builders/sub-agents need to inject markers per phase.
- Skill auto-fire telemetry is not yet captured in `hook_log.jsonl` (skills
  fire at the LLM layer, not the harness layer).
- `cex_boot_gen.py` template has pre-existing substitution bug (placeholders
  like `{nuc_upper}` aren't rendered). Live boot scripts are correct because
  they were generated before the regression and have been edited since.

---

## [1.0.0] - 2026-04-27 — Initial Open Source Release

The X in CEX is a variable. Fill it with your identity.

### Highlights

- **AI brain, not an agent.** Typed knowledge system that compounds across conversations, runtimes, and teams.
- **4 runtime parity** — Claude / Codex / Gemini / Ollama with dedicated entry files (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `OLLAMA.md`)
- **300 typed kinds × 305 builders × 12 ISOs** — every artifact has a schema, owner, builder, and 12-pillar coverage
- **8-Function Pipeline (8F)** — universal reasoning protocol every nucleus runs (F1 CONSTRAIN → F8 COLLABORATE)
- **7 sin-driven nuclei (N01–N07)** + N00 Genesis archetype — operational departments with cultural DNA
- **154 CLI tools** — doctor, hygiene, compile, evolve, dispatch, mentor, council, and more
- **Cross-provider council (F7c)** — anti-sycophancy honesty mechanic via consensus across distinct providers
- **Composable crews (WAVE8)** — multi-role teams with handoffs (sequential / hierarchical / consensus)
- **Cross-platform install** — `install.sh` (Mac/Linux/WSL) + `install.cmd` (Windows)

### Architecture

- **Pillars (12)** — Knowledge, Model, Prompt, Tools, Output, Schema, Evals, Architecture, Config, Memory, Feedback, Orchestration
- **Nuclei (7+1)** — N00 Genesis archetype, N01 Intelligence, N02 Marketing, N03 Engineering, N04 Knowledge, N05 Operations, N06 Commercial, N07 Orchestrator
- **8F (8 functions)** — F1 CONSTRAIN, F2 BECOME, F2b SPEAK, F3 INJECT, F4 REASON, F5 CALL, F6 PRODUCE, F7 GOVERN, F8 COLLABORATE
- **F7c COUNCIL** — opt-in cross-provider review sub-step
- **Three loops** — bugloop (detect→fix→verify), revision_loop_policy (max-N retry), self_improvement_loop (evolve)

### Documentation

- `README.md` — value prop + glossary + quickstart
- `CLAUDE.md` — system overview + 4 rules + workflow + discovery map
- `AGENTS.md`, `GEMINI.md`, `OLLAMA.md` — runtime-specific entry files
- `QUICKSTART.md` — 5-minute setup
- `INDEX.md` — repo navigation
- `docs/EXECUTIVE_SUMMARY.md` — decide-in-60-seconds page
- `docs/glossary.md` — canonical schema (term/def/I/O/owner/example/anti-pattern)
- `docs/` — 17 public-facing docs (concepts, faq, sdk-reference, cli-reference, etc.)
- `_docs/RISK_CATALOG.md` — 8 risk categories × trigger × mitigation × owning kind
- `_docs/specs/` — design specs
- `examples/` — 7 walkthroughs (01 hello → 07 council review)

### Governance

- **MIT License**
- `CONTRIBUTING.md` — builder workflow + 5-question Taxonomy Hygiene Test
- `CODE_OF_CONDUCT.md` — behavior standards
- `SECURITY.md` — vulnerability disclosure policy
- `TRADEMARK.md` — name + logo policy
- `CODEOWNERS` — review routing
- `.github/ISSUE_TEMPLATE/` — bug, feature, knowledge_card, new_builder + chooser config
- `.github/dependabot.yml` — weekly auto-PR for pip + actions
- `.github/FUNDING.yml` — GitHub Sponsors + Ko-fi + Polar

### CI/CD

- `.github/workflows/ci.yml` — quality gate (lint → test → compile → doctor → flywheel)
- `.github/workflows/quality.yml` — artifact quality monitoring
- `.github/workflows/claude_learn.yml` — issue-comment automation
- `.github/workflows/eval_student.yml` — student model evaluation

### Quality State

- Doctor: 0 FAIL · 157 PASS · 144 WARN (size-only, pre-existing oversized ISOs)
- Sanitize: 0 ASCII issues across all code
- Hygiene: 12 rules (R01-R12) for autonomous drift detection
- Taxonomy: 300 kinds (zero bloat)

### Stats

| Metric | Value |
|--------|-------|
| Kinds | 300 |
| Builders | 305 |
| Sub-agents | 302 |
| ISOs per builder | 12 (1:1 with pillars) |
| Pillars | 12 |
| Nuclei | 7 operational + 1 archetype |
| Tools | 154 |
| Examples | 7 walkthroughs |
| Runtimes | 4 (Claude / Codex / Gemini / Ollama) |
| Cross-platform | Windows + Mac/Linux/WSL |

### Known Caveats

- 144 builder ISOs exceed soft size cap (6144B). Cosmetic, not blocking. Will be addressed in 1.1.x.
- `install.sh` and `boot/cex_nucleus.sh` validated on Windows Git-Bash; community feedback on native Mac/Linux welcomed.
- Brand bootstrap (`python _tools/cex_bootstrap.py`) is interactive; CI users should pre-populate `.cex/brand/brand_config.yaml` from the schema.

---

[1.5.0]: https://github.com/GatoaoCubo/cex/releases/tag/v1.5.0
[1.4.0]: https://github.com/GatoaoCubo/cex/releases/tag/v1.4.0
[1.3.0]: https://github.com/GatoaoCubo/cex/releases/tag/v1.3.0
[1.2.0]: https://github.com/GatoaoCubo/cex/releases/tag/v1.2.0
[1.1.0]: https://github.com/GatoaoCubo/cex/releases/tag/v1.1.0
[1.0.0]: https://github.com/GatoaoCubo/cex/releases/tag/v1.0.0
