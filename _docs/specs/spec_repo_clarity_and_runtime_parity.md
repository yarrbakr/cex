---
id: spec_repo_clarity_and_runtime_parity
kind: constraint_spec
pillar: P06
title: "Spec — Repo Clarity, Multi-Runtime Parity + Discoverability Uplift"
version: 2.0.0
created: 2026-04-27
updated: 2026-04-27
author: n07_orchestrator
domain: "boot architecture, multi-runtime parity, token economy, OSS discoverability"
quality_target: 9.0
status: SPEC
scope: repo-root + boot/ + .claude/rules/ + docs/ + examples/
depends_on:
 - .cex/config/nucleus_models.yaml
 - boot/n0[1-7]*.ps1
 - .claude/rules/n07-orchestrator.md
tags:
 - spec
 - multi_runtime
 - boot
 - claude_md
 - agents_md
 - gemini_md
 - token_efficiency
 - open_source
 - discoverability
 - oss_readiness
 - consultation_council
 - anti_sycophancy
 - cross_provider_consensus
tldr: "Refactor CLAUDE.md into a thin pointer file, mirror it to AGENTS.md/GEMINI.md/OLLAMA.md (4-runtime parity), close OSS-readiness gaps (executive summary, canonical glossary, end-to-end walkthrough, severity matrix, RACI, risk catalog, kind-discovery map), AND introduce a new `consultation_council` kind + F7c GOVERN sub-step that runs cross-provider parallel review against sycophancy and hallucination. Save ~10,800 tokens per grid boot + close 9 OSS gaps + add anti-sugarcoat honesty mechanic."
density_score: 0.95
---

# Multi-Runtime Entry Points + CLAUDE.md Pointer Refactor

## Problem

CEX advertises "4 runtimes (Claude / Codex / Gemini / Ollama)" as a core open-source promise, but only Claude has an auto-loaded entry file. The other 3 runtimes operate without parity:

| Runtime | Auto-loaded entry file | Convention | Today in CEX |
|---------|------------------------|-----------|--------------|
| Claude Code | `CLAUDE.md` (cwd → root walk) | Anthropic | ✅ EXISTS (209 lines, ~3,218 tokens) |
| Codex CLI | `AGENTS.md` (cwd → root walk) | OpenAI/Codex | ❌ MISSING |
| Gemini CLI | `GEMINI.md` (cwd → root walk) | Google | ❌ MISSING |
| Ollama (any client) | none -- depends on client wrapper | de-facto: `OLLAMA.md` or system prompt | ❌ MISSING |

Compounding problems:

1. **CLAUDE.md is monolithic**: 209 lines mixing universal system overview (sins, 8F, kinds) with N07-only operational detail (dispatch.sh, /grid commands, Quick Dispatch, full Routing table). Every nucleus boot reads ALL of it -- ~3,218 tokens × 7 nuclei = **~22,500 wasted tokens per grid boot**, mostly N07 content irrelevant to N01-N06 builders.

2. **Codex/Gemini boots inline a hand-rolled prompt** (in `boot/n0X_codex.ps1`, `boot/n0X_gemini.ps1`) that says "Read .claude/rules/n0X-...md" -- but the runtime itself has no auto-load convention, so the CLI doesn't fetch repo-level context unless explicitly told to via that inline string. Drift risk: each boot script's inline prompt diverges from CLAUDE.md over time.

3. **No single source of truth**: when CLAUDE.md gets updated (as we did 3 commits ago), the Codex/Gemini boot scripts don't pick up the change -- they reference paths only.

## Vision

```
CLAUDE.md (repo root)
 │ thin pointer file (~50 lines, ~600 tokens)
 │ - Tagline + Positioning + Sins (newcomer hook)
 │ - "Who Am I?" boot logic (kept verbatim for cex_bootstrap.py)
 │ - 4 Rules (universal)
 │ - Pointers ONLY (paths, no inline content)
 │
 ├──> AGENTS.md (symlink or 1-line "see CLAUDE.md")
 ├──> GEMINI.md (symlink or 1-line "see CLAUDE.md")
 └──> OLLAMA.md (symlink or 1-line "see CLAUDE.md")

.claude/rules/system-overview.md (NEW)
 │ Operational detail moved out of CLAUDE.md root:
 │ - Workflow diagram (full)
 │ - Commands list (14 slash commands)
 │ - Composable Crews
 │ - Tools (top 10)
 │ - Constraints

.claude/rules/n07-orchestrator.md (EXTEND)
 │ N07-specific moves here:
 │ - Quick Dispatch section (dispatch.sh details)
 │ - Nucleus Routing table (fallback chains)
 │ - Pointers table (40-row catalog)
```

## Decision Context

(No GDP manifest -- this is infrastructure refactor, not a subjective choice.)

Implicit decisions confirmed in conversation:

- **Multi-runtime parity is a launch promise** -- 4 runtimes must have parity entry contracts.
- **Token efficiency matters per boot** -- user explicitly flagged "wasting tokens per boot".
- **GitHub-renderable root must stay** -- newcomers landing on github.com/GatoaoCubo/cex see CLAUDE.md; cannot be a 5-line stub.
- **Bootstrap markers must survive** -- `## Brand Identity` and `## Who Am I?` headings are sentinels for `cex_bootstrap.py:101`.

## Artifacts

### Wave 1: Entry-file refactor + multi-runtime parity (5 artifacts)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| REWRITE | `CLAUDE.md` | context_doc | ~50 lines / ~600 tk | Pointer file: Tagline + Positioning + Sins + Brand markers + Who-Am-I + 4 Rules + 6-row Pointers + Workflow + Constraints. Move N07-specific OUT. |
| CREATE | `AGENTS.md` | context_doc | ~10 lines | "See CLAUDE.md (Codex/OpenAI runtime entry)". Includes minimum Codex-specific notes (no `--append-system-prompt` flag, etc.) |
| CREATE | `GEMINI.md` | context_doc | ~10 lines | "See CLAUDE.md (Gemini CLI runtime entry)". Includes Gemini-specific notes. |
| CREATE | `OLLAMA.md` | context_doc | ~10 lines | "See CLAUDE.md (Ollama-via-LiteLLM runtime entry)". |
| CREATE | `.claude/rules/system-overview.md` | context_doc | ~80 lines | Workflow + Commands + Tools + Composable Crews -- the operational chapters moved out of CLAUDE.md root. |

### Wave 2: N07 rule expansion (1 artifact)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| REWRITE | `.claude/rules/n07-orchestrator.md` | runtime_rule | append ~150 lines | Append: full Pointers table (40 rows), Quick Dispatch section, Nucleus Routing fallback chains. N07 already auto-loads this rule on boot. |

### Wave 3: Boot script alignment (3 artifacts)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| REWRITE | `boot/n0[1-7]_codex.ps1` | (script) | inline prompt edit | Update inline sysPrompt to say "Read AGENTS.md and .claude/rules/n0X-...md" so Codex CLI uses the multi-runtime entry. |
| REWRITE | `boot/n0[1-7]_gemini.ps1` | (script) | inline prompt edit | Same for GEMINI.md. |
| REWRITE | `boot/n0[1-7]_ollama.ps1` | (script) | inline prompt edit | Same for OLLAMA.md. |

### Wave 4: Tool compatibility verification (0 new artifacts, 4 verifications)

| Verification | Tool | Expected behavior |
|--------------|------|-------------------|
| Brand bootstrap | `python _tools/cex_bootstrap.py --check` | Finds `## Who Am I?` marker → injects brand block before it. |
| ASCII drift | `python _tools/cex_sanitize.py --check` | All entry files pass ASCII gate. |
| Doctor | `python _tools/cex_doctor.py` | No new FAILs (entry files aren't builder ISOs, won't be scored). |
| Compile target | `python _tools/cex_compile.py --target claude-md --output CLAUDE_GENERATED.md` | Renders artifacts to a separate file -- no impact on root CLAUDE.md. |

### Wave 5: Other core repo files audit (referenced from `/spec` arguments)

| File | Status | Action |
|------|--------|--------|
| `CLAUDE.md` | covered above | refactor |
| `README.md` | should mirror CLAUDE.md hooks but is GitHub-rendered | check for multi-agent/stale refs (Wave 5.1) |
| `QUICKSTART.md` | recently fixed (commit `304e4e2e2`) | no action |
| `CONTRIBUTING.md` | referenced from CODEOWNERS, not yet audited | quick scan (Wave 5.2) |
| `CODE_OF_CONDUCT.md` | recently fixed | no action |
| `SECURITY.md` | recently fixed | no action |
| `TRADEMARK.md` | static legal | no action |
| `LICENSE` | MIT | no action |
| `CHANGELOG.md` | [Unreleased] section just added | no action |
| `CODEOWNERS` | just cleaned | no action |

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| REWRITE | `CONTRIBUTING.md` | context_doc | TBD after audit | Verify multi-runtime mention, builder workflow accurate, no internal-only references. |

### Wave 6: Discoverability uplift (9 artifacts)

> **Why**: external readers landing on the repo can't tell that "formal contracts", "quality rubrics", "memory governance", and "permission layers" already exist as kinds. Most ask for them as if missing. The remediation here closes the discovery gap, not the implementation gap.

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| CREATE | `docs/EXECUTIVE_SUMMARY.md` | context_doc | ~40 lines | 1-page exec summary: promise / problem / difference / proof / call-to-action. Frontmatter: kind=context_doc, pillar=P01. Opens with "What does this help you do? Decide if CEX fits your team in 60 seconds." |
| REWRITE | `docs/glossary.md` | glossary_entry (collection) | ~15 entries upgraded | Convert each entry to canonical schema: term / 1-line def / input / output / owner / 1 example / anti-pattern. |
| CREATE | `examples/06_full_lifecycle/README.md` | context_doc | ~80 lines | End-to-end walkthrough: vague intent → prompt_compiler resolves → builder loads → 8F trace → quality gate → final artifact. Two views: "engineer mode" (payloads/schemas/logs) + "business mode" (benefit/decision). Includes before/after artifact comparison. |
| CREATE | `examples/06_full_lifecycle/engineer_mode.md` | reasoning_trace | ~120 lines | Engineer view: 8F trace with F1-F8 evidence, scoring rubric output, signal payload. |
| CREATE | `examples/06_full_lifecycle/business_mode.md` | case_study | ~40 lines | Business view: input → output → time saved → quality lift → decision. |
| APPEND | `.claude/rules/8f-reasoning.md` | runtime_rule | ~30 lines | Add Severity Matrix section: BLOCKING (FAIL, halt) / HIGH (FAIL, retry) / MEDIUM (WARN, log) / OBSERVATION (info, no action) / OPTIONAL (suggestion). Mapping to current FAIL/WARN/PASS doctor states. |
| CREATE | `.claude/rules/raci-matrix.md` | runtime_rule | ~50 lines | Formal RACI for the 7 nuclei: who Decides / Executes / Approves / Audits / Consults across {build, dispatch, score, deploy, brand, monetize, research} actions. Includes explicit prohibitions (N07 ≠ build, N03 ≠ score itself, etc.). |
| CREATE | `_docs/RISK_CATALOG.md` | threat_model | ~60 lines | Consolidated risk matrix: hallucination, sensitive data, external dependency, wrong decision, excessive cost, dangerous automation, permission failure, traceability loss. Each risk: trigger / mitigation in CEX / which kind handles it. |
| APPEND | `CLAUDE.md` | context_doc | ~15 lines (Pointer table extension) | Add "Looking for X? Use kind Y" discovery map: contract→quality_gate, workflow→workflow, memory→memory_architecture, RBAC→rbac_policy, audit→audit_log, etc. Surfaces the typed taxonomy answers in one table. |

**Integration**: All 9 artifacts cross-link via `[[wikilinks]]`. The discovery map in CLAUDE.md links to RACI/severity/risk-catalog/exec-summary/end-to-end so a newcomer hits the gestalt in <5 clicks.

### Wave 7: Cross-Provider Council (anti-sycophancy F7c GOVERN extension) — NO NEW KINDS

> **Why**: F7 GOVERN runs inside one provider's worldview. When Claude builds and Claude scores, sycophancy and single-model bias produce both the artifact and the inflated score. A council of independent providers (Gemini + GPT + Grok + Ollama) reviewing the same artifact in parallel surfaces honest divergence: the lone outlier is the signal.
>
> **Anti-bloat principle**: cross-provider council is NOT a new ontological category. It is a **specific composition** of existing primitives:
> - `crew_template` (P12) already supports `process: consensus`
> - `llm_judge` + `judge_config` (P07) already model individual judges
> - `scoring_rubric` (P07) already defines evaluation criteria
> - `red_team_eval` (P07) already covers adversarial dissent
> - `revision_loop_policy` / `bugloop` / `self_improvement_loop` (P11) already cover correction cycles
>
> **Decision**: do NOT create `consultation_council` kind. Express the council as composition + a single new field on existing kinds.

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| EXTEND | `archetypes/builders/judge-config-builder/` (existing) | judge_config | minor schema edit | Add optional field `provider_override: str` (claude/gemini/gpt/ollama). Default: inherit from caller. Enables a single `judge_config` to be re-instantiated against multiple providers without forking the kind. |
| CREATE | `N03_engineering/P12_orchestration/p12_ct_cross_provider_council.md` | crew_template | ~60 lines | INSTANCE of existing `crew_template` kind. `process: consensus`. 4 roles (judge_claude, judge_gemini, judge_gpt, judge_ollama), each binds to a `judge_config` with a different `provider_override`. Reuses existing `scoring_rubric`. |
| CREATE | `N03_engineering/P02_model/p02_ra_council_judges.md` | role_assignment | ~50 lines | INSTANCE of existing `role_assignment` kind. Binds the 4 judge roles to specific agents/providers. |
| CREATE | `_tools/cex_council.py` | (script) | ~150 lines | Thin convenience wrapper around `_tools/cex_crew.py run cross_provider_council`. Adds a `--auto` mode that reads target artifact, picks rubric automatically, prints consensus + divergence + dissent rationale. NO new orchestration logic — just convenience CLI surface. |
| APPEND | `.claude/rules/8f-reasoning.md` | runtime_rule | ~25 lines | Add F7c COUNCIL sub-step: optional, opt-in via `--council` flag or `requires_council: true` in artifact frontmatter. Triggers after F7 GOVERN passes within-model, invokes the `cross_provider_council` crew, blocks publication if divergence_score > 0.3 (configurable). |
| CREATE | `examples/09_council_review/README.md` + 2 traces | crew_template (instance) + reasoning_trace (×2) | ~150 lines total | E2E demo: take an artifact intentionally containing sycophancy ("this is excellent!") + a hallucinated API path. Show within-model self-score (9.0) vs council score (4.5/5.0/9.0/4.0 → divergence 0.6 → FAIL with rationale). All artifacts use existing kinds; no new types introduced. |

**Honesty mechanic** (the actual anti-sugarcoat lever):

| Pattern | Council detects | Action |
|---------|-----------------|--------|
| Sycophancy (high score from same model that built) | Other providers score lower across the board | divergence_score flags; rationales surface specific issues |
| Hallucinated API/file/path | Other providers can't verify the reference | individual rationale notes "I cannot verify [[path]]"; consensus excludes the unverified claim |
| Echo chamber (all Claude variants agree wrongly) | Force at least 2 NON-Anthropic providers in council | provider_diversity_min: 2 (configurable) |
| Lone correct outlier | Single provider scores low for valid reason | rationale > consensus_score: dissent escalated to user, not auto-suppressed |

**Wiring into existing 8F**: F7c is **opt-in by default**. Trigger conditions:
- Artifact frontmatter `requires_council: true` (high-stakes kinds: model_card, safety_policy, threat_model, ai_rmf_profile, compliance_framework)
- CLI flag `--council` on `cex_8f_runner.py`
- Quality gate auto-promotion: if F7 within-model scores >= 9.5 (suspiciously high), auto-trigger F7c (sycophancy heuristic)

**Cost guardrail**: each council call costs N×token-budget where N = providers. Default N=3 (Claude + Gemini + Ollama -- two cloud, one free). Premium mode N=4 adds GPT/Grok. Documented in `_docs/RISK_CATALOG.md` row "excessive cost".

## Done When

- `CLAUDE.md` reduced to ~600 tokens, retains GitHub-render hook (Positioning + Sins visible)
- `AGENTS.md`, `GEMINI.md`, `OLLAMA.md` exist as runtime-specific entry files referencing CLAUDE.md
- `.claude/rules/system-overview.md` holds the operational chapters (Workflow + Commands + Tools)
- `.claude/rules/n07-orchestrator.md` holds full Pointers + Quick Dispatch + Routing fallback chains
- All 21 multi-runtime boot scripts (`n0[1-7]_{codex,gemini,ollama}.ps1`) updated to reference new entry files
- `cex_bootstrap.py --check` still injects brand block correctly (sentinel markers preserved)
- `cex_doctor.py` shows 0 new FAILs
- `cex_sanitize.py --check` passes (ASCII clean)
- `CONTRIBUTING.md` audit complete -- multi-runtime story accurate
- Token cost measured: solo boot drops from ~3,218 → ~600 (target: -80%); grid boot drops from ~22,500 → ~6,800 (target: -70%)
- `docs/EXECUTIVE_SUMMARY.md` created (1-page promise/problem/diff/proof/CTA)
- `docs/glossary.md` upgraded to canonical schema (term/def/I/O/owner/example/anti-pattern)
- `examples/06_full_lifecycle/` exists with engineer + business modes
- Severity matrix appended to `.claude/rules/8f-reasoning.md`
- `.claude/rules/raci-matrix.md` created with explicit prohibitions
- `_docs/RISK_CATALOG.md` created with 8-row risk → mitigation → kind table
- CLAUDE.md discovery map appended ("Looking for X? Use kind Y")
- All Wave 6 artifacts cross-link via `[[wikilinks]]`
- `judge_config` schema extended with optional `provider_override` field (NO new kind created)
- `cross_provider_council` crew_template INSTANCE exists in N03_engineering/P12_orchestration/
- `_tools/cex_council.py` is a thin wrapper over `cex_crew.py` (no parallel orchestration logic duplicated)
- F7c COUNCIL sub-step documented in `.claude/rules/8f-reasoning.md` (opt-in semantics)
- `examples/09_council_review/` demonstrates sycophancy detection using ONLY existing kinds
- Taxonomy hygiene: `.cex/kinds_meta.json` count unchanged at 300 (no new kinds added)
- Council E2E test: known-bad artifact (sycophantic + hallucinated path) flagged by divergence_score
- Both remotes pushed (public + origin)

## Acceptance Tests

```bash
# 1. Entry-file existence + size
wc -l CLAUDE.md AGENTS.md GEMINI.md OLLAMA.md
# Expected: CLAUDE.md ≤ 60 lines, others ≤ 15 lines each

# 2. Bootstrap marker integrity
grep -c "## Who Am I?" CLAUDE.md
grep -c "## Brand Identity" CLAUDE.md
# Expected: 1, 1 (both present)

# 3. Multi-runtime references
grep -l "AGENTS.md" boot/*_codex.ps1 | wc -l
grep -l "GEMINI.md" boot/*_gemini.ps1 | wc -l
grep -l "OLLAMA.md" boot/*_ollama.ps1 | wc -l
# Expected: 7, 7, 7 (one per nucleus)

# 4. Token estimate (rough)
python -c "print(f'{len(open(\"CLAUDE.md\").read) // 4} tokens')"
# Expected: ≤ 700

# 5. Tool compatibility
python _tools/cex_bootstrap.py --check
python _tools/cex_doctor.py | tail -5
python _tools/cex_sanitize.py --check
# Expected: bootstrap OK, doctor 0 FAIL, sanitize PASS

# 6. GitHub render preview
# Open CLAUDE.md in GitHub -- newcomer should see what CEX is in first 30 lines
```

## Risks (mitigated)

| # | Risk | Mitigation |
|---|------|-----------|
| 1 | `cex_bootstrap.py` brand injection breaks | Keep `## Who Am I?` heading verbatim |
| 2 | `cex_compile.py --target claude-md` breaks | Tool writes to `CLAUDE_GENERATED.md` (separate file), reads artifacts not root CLAUDE.md -- no risk |
| 3 | Active handoffs reference CLAUDE.md sections by header | grep confirmed: only archived handoffs; no risk |
| 4 | N07 inline sysPrompt says "Read CLAUDE.md and .claude/rules/n07-orchestrator.md" | Both still exist; content moved, paths unchanged |
| 5 | `cex_hooks.py` ASCII drift check on CLAUDE.md | Pointer-file is plain ASCII -- no risk |
| 6 | GitHub viewers see sparse "what is this" page | Keep Positioning + Sins + Workflow in root (~40 lines visible above the fold) |
| 7 | AGENTS.md / GEMINI.md / OLLAMA.md drift from CLAUDE.md over time | Solution: 1-line content "See CLAUDE.md" + minimum runtime-specific notes; runtime authors edit only their notes section |
| 8 | Codex/Gemini boot scripts inline prompts diverge from entry files | Update boot scripts in Wave 3 to literally tell the runtime to "Read AGENTS.md" / "Read GEMINI.md" -- entry file becomes the contract |

## Decisions to confirm before /grid

| # | Decision | Default | Alternative |
|---|----------|---------|-------------|
| D1 | Entry file content for AGENTS.md/GEMINI.md/OLLAMA.md | "See CLAUDE.md" + 5 lines runtime-specific notes | Full content duplicate (3x maintenance cost -- NO) |
| D2 | Symlink vs file | Plain `.md` files (Windows-friendly, GitHub-renderable) | Symlinks (broken on Windows -- NO) |
| D3 | system-overview.md location | `.claude/rules/system-overview.md` | `_docs/system-overview.md` (more discoverable but breaks rule-loading convention) |
| D4 | Boot script edit scope | All 21 multi-runtime scripts (n0[1-7]_{codex,gemini,ollama}) | Only N07 (saves 18 edits but leaves drift in N01-N06) |
| D5 | README.md scope in this spec | Audit-only first, separate spec if rewrite needed | Bundle full rewrite (scope creep) |

**Recommendation**: D1 = "See CLAUDE.md" + notes; D2 = plain files; D3 = `.claude/rules/`; D4 = all 21 scripts; D5 = audit-only.

## Wave Order Summary

| Wave | Files | Nucleus owner | Risk | Reversible? |
|------|-------|---------------|------|-------------|
| 1 | CLAUDE.md + AGENTS.md + GEMINI.md + OLLAMA.md + system-overview.md | N04 (knowledge/docs) | Low | Yes (git revert) |
| 2 | n07-orchestrator.md (append Pointers + Routing) | N07 (orchestration -- self-edit) | Low | Yes |
| 3 | 21 boot scripts (codex/gemini/ollama × 7 nuclei) | N05 (operations) | Low | Yes |
| 4 | Verifications (no edits) | N05 (operations) | None | N/A |
| 5 | README.md + CONTRIBUTING.md audit | N02 (marketing) | Low | Yes |
| 6a | docs/EXECUTIVE_SUMMARY.md + glossary.md upgrade | N02 (marketing) | Low | Yes |
| 6b | examples/06_full_lifecycle/ (engineer + business modes) | N04 (knowledge/docs) | Low | Yes |
| 6c | RACI matrix + severity matrix + risk catalog | N03 (engineering) | Low | Yes |
| 6d | CLAUDE.md discovery map append | N04 (knowledge/docs) | Low | Yes |
| 7 | judge_config field extension + crew_template instance + role_assignment + tool + F7c rule + examples | N03 (engineering) | Low | Yes |

**Parallelization**: Waves 1+2 must run before everything else (entry files exist before boot scripts reference them). Waves 3, 5, 6a, 6b, 6c, 7 can run in parallel after Wave 1+2. Wave 6d depends on Wave 1 (CLAUDE.md must exist post-refactor). Wave 4 runs last.

**Wave 7 risk = Low** (downgraded from Medium after taxonomy review): adds NO new kinds. Extends one existing kind (`judge_config`) with an optional field, creates instances of two existing kinds (`crew_template`, `role_assignment`), adds a tool wrapper. Hygiene: `.cex/kinds_meta.json` count must stay at 300 -- enforced as Done-When acceptance criterion.

## Grid Plan

```
Round 1 (sequential):
 N04 solo → Wave 1 (entry files + system-overview)
 N07 solo → Wave 2 (rule expansion -- self edit)

Round 2 (parallel grid, 6 nuclei):
 N02 → Wave 5 (README/CONTRIBUTING audit)
 N02 → Wave 6a (EXECUTIVE_SUMMARY + glossary) [N02 owns 2 waves -- run sequentially within N02]
 N04 → Wave 6b (full-lifecycle example)
 N03 → Wave 6c (RACI + severity + risk) [N03 owns 2 waves -- run sequentially within N03]
 N03 → Wave 7 (consultation_council kind + tool + F7c)
 N05 → Wave 3 (boot scripts)

Round 3 (sequential):
 N04 solo → Wave 6d (discovery map append)
 N05 solo → Wave 4 (verification)
```

Total: 3 dispatch rounds. Round 2 has up to 4 distinct nuclei active in parallel (N02, N04, N03, N05). Within-nucleus waves run sequentially (N02 does 5→6a, N03 does 6c→7).

## Estimated Effort

- Wave 1: 30 min
- Wave 2: 15 min
- Wave 3: 15 min (mechanical, sed-friendly)
- Wave 4: 5 min (verification)
- Wave 5: 30 min (audit)
- Wave 6a: 30 min (exec summary + glossary)
- Wave 6b: 45 min (full-lifecycle example -- biggest cognitive lift)
- Wave 6c: 30 min (RACI + severity + risk catalog)
- Wave 6d: 10 min (discovery map append)
- Wave 7: 45 min (extend judge_config + crew_template instance + role_assignment + thin tool wrapper + F7c rule + example -- compositional, NOT new kind)
- **Sequential total: ~255 min** | **Parallelized total: ~100 min** (Round 2 runs Wave 3+5+6a+6b+6c+7 concurrently)

## Taxonomy Hygiene Rule (ratified during this spec)

> **Before adding a new kind, prove the gap.** If a feature can be expressed via composition of existing kinds (instances + an optional schema field on an existing kind + a tool wrapper), do that. New kinds are reserved for genuinely new ontological categories.
>
> Wave 7 was originally designed as `consultation_council` (new kind, P11). On review, it was decomposable into:
> - `crew_template` instance (P12, existing kind for consensus topology)
> - `role_assignment` instance (P02, existing kind for role-to-agent binding)
> - `judge_config` schema extension (P07, +1 optional field `provider_override`)
> - `_tools/cex_council.py` (thin wrapper, not a new kind)
>
> **No new kind needed.** The 300-kind taxonomy was sufficient. The gap was in COMPOSITION, not in CATEGORIES.
>
> Future spec authors must apply this test:
> 1. Can it be a CONFIG field on an existing kind?
> 2. Can it be an INSTANCE of an existing kind?
> 3. Can it be a COMPOSITION (crew_template, collaboration_pattern, workflow)?
> 4. Can it be a TOOL WRAPPER over existing primitives?
> 5. Only if all four answers are NO: propose a new kind with explicit boundary against existing kinds.
>
> This rule lives in `.claude/rules/composable-crew.md` after this spec ships.

## Out of Scope

- Per-nucleus subdirectory CLAUDE.md (e.g. `N03_engineering/CLAUDE.md`) -- defer; would require boot scripts to change cwd to nucleus dir.
- Cross-runtime SDK harmonization -- separate concern, lives in `cex_sdk/`.
- Refactoring `cex_compile.py --target claude-md` output template -- still works against the new pointer file.
- Translating entry files to non-EN -- EN-only policy from `feedback_en_only_policy.md`.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[CLAUDE]] | target | 1.0 |
| [[n07-orchestrator]] | target | 0.95 |
| [[spec_n07_bootstrap_context]] | upstream | 0.40 |
| [[spec_metaphor_dictionary]] | related | 0.30 |
| [[feedback_token_efficient_orchestration]] | related | 0.45 |
