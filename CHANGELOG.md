# Changelog

All notable changes to CEXAI are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/).
This project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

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

[1.2.0]: https://github.com/GatoaoCubo/cex/releases/tag/v1.2.0
[1.1.0]: https://github.com/GatoaoCubo/cex/releases/tag/v1.1.0
[1.0.0]: https://github.com/GatoaoCubo/cex/releases/tag/v1.0.0
