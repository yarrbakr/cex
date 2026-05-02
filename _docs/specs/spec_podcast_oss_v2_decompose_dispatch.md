---
id: spec_podcast_oss_v2_decompose_dispatch
kind: constraint_spec
pillar: P06
title: "Spec -- Podcast v2 + 8F Decompose Dispatch + OSS Sync"
version: 1.0.0
created: "2026-05-02"
author: n07_orchestrator
domain: podcast_infoproduct + dispatch_routing + oss_release
quality_target: 9.0
status: SPEC
scope: cross-nucleus (n02, n03, n04, n05, n07)
depends_on:
  - spec_8f_decompose
  - spec_exchange_protocol
  - skill_podcast
  - dr_podcast_stack
tags: [spec, podcast, decompose, oss, release, multilingual, obsidian]
tldr: "Six-wave spec: model resolver fix done -- add dispatch.sh decompose mode -- close public repo sync gap (30 commits, 2 tags) -- rewrite 10 EN podcast scripts cutting ~3,450w of redundancy with universal LLM content -- mirror EN to PT-BR (private) -- upgrade Obsidian nav to surface companion artifacts per episode -- consolidate /podcast for OSS clone-and-run."
density_score: 0.95
related:
  - spec_oss_wiring_final
  - kc_orchestration_vocabulary
  - spec_infinite_bootstrap_loop
  - p03_sp_admin_orchestrator
  - skill_catalog_cex
  - spec_n07_operational_intelligence
  - spec_cex_architecture_review
  - p02_agent_admin_orchestrator
  - p01_kc_cex_project_overview
  - p01_kc_orchestration
---

# Spec -- Podcast v2 + 8F Decompose Dispatch + OSS Sync

## 1. Problem (why this spec exists)

Three correlated gaps surfaced in a single session:

1. **The `cex` shortcut booted Opus 4.6 instead of 4.7.** Root cause: `boot/_shared/resolve_model.ps1` had hardcoded fallbacks to `claude-opus-4-6`; YAML used `model: opus` shorthand but no resolver expanded it. **Already fixed in W1 below.** The deeper insight: there is no clean way for N07 to dispatch a 3-stage decomposed build (Opus reasoning -> Haiku generation -> deterministic tools), even though `spec_8f_decompose.md` documents it and `nucleus_models.yaml` declares the tiers.

2. **The public repo (`GatoaoCubo/cex`) is 30 commits and 2 tags behind lab.** v1.4.0 and v1.5.0 are not pushed. `pyproject.toml` still pins 1.3.0. CHANGELOG stops at v1.3.0. There is no `cex_release.py`, no release CI, and zero documentation telling OSS cloners how to stay current.

3. **The 10 EN podcast scripts have ~3,450 words of redundancy.** Mode A vs B is fully explained 4 times. "Compound interest applied to cognition" is repeated 5 times. The space recovered should teach **universal LLM mastery** (open variables, meta-construction, reusable templates, zero-token automation patterns) -- the techniques that actually bootstrapped CEXAI.

The user also stated:
- The same podcast must exist in PT-BR for personal practice, **but PT-BR content stays in lab, never pushed to public**.
- Obsidian visual nav should show **other repo artifacts** (companion KCs, storyboards, related KCs from other pillars) during playback, not just the script being narrated. Demonstrates the actual repo to the listener.
- The `cex` shortcut should remain on `default` model for native Claude Code OSS users; decomposed dispatch is an internal N07 tool, not a user-facing default.

## 2. Vision (what we are building)

A single coherent contract across six waves that:

- Closes the dispatch gap (decomposed 3-stage spawn as a first-class mode).
- Closes the public sync gap (release script + docs + CI + tags).
- Rewrites the EN podcast to be the canonical OSS demonstration of CEXAI's universal LLM techniques.
- Mirrors the EN content into a private PT-BR fork in lab.
- Upgrades `/podcast play` to demonstrate the repo (not just narrate the script).
- Ships everything as a clone-and-run experience for OSS users.

## 3. Decisions (from user, captured this session)

| DP | Question | Choice | Rationale |
|----|----------|--------|-----------|
| DP1 | Decomposed dispatch is user-facing or N07-only? | **N07-only.** `cex` shortcut stays on `default` (Claude Code picks). | OSS user gets the full Opus experience; N07 uses decompose for cost. |
| DP2 | Where does decompose live? | **`bash _spawn/dispatch.sh decompose <nucleus> <task>`** | One mode alongside solo/grid/swarm. Mirrors existing convention. |
| DP3 | Stage 2 cheap-model selection policy | **Tier-driven from YAML, fallback chain Haiku -> Gemini Flash -> Ollama.** | Same as solo mode; reuses existing fallback infrastructure. |
| DP4 | PT-BR content visibility | **Lab-only.** Add to `.gitignore` for the public remote view via concept_registry visibility field. | User wants PT-BR for personal practice, not OSS distribution. |
| DP5 | EN script redundancy cut target | **~3,450 words across 10 episodes.** Replace with 7 universal LLM topics. | Each episode keeps unique value, cuts only redundant explanations. |
| DP6 | Obsidian nav scope | **Show companion KC + storyboard + concept-tier variants per episode.** | Demonstrates repo composition. Already authored, just not wired. |
| DP7 | Release tag strategy | **Push v1.4.0 + v1.5.0 to public NOW.** Add `cron_sync.yml` to monitor delta going forward. | Closes the immediate gap, prevents recurrence. |
| DP8 | OSS clone-and-run validation | **`/podcast setup` must pass on a fresh clone with only `pip install edge-tts` + Obsidian + Advanced URI plugin.** | The acceptance criterion for "ready for OSS." |

## 4. Wave Order + Dependencies

```
W1 (DONE)             W2                W3
Boot Model Fix  -->   Decompose         Public Sync
opus -> 4-7           Dispatch Mode     Release Script + Tags + Docs + CI
                              |               |
                              +---+---+-------+
                                  |
                                  v
W4 (Lab-only)                 W5                       W6                W7 (NEW)
Podcast EN v2  -->            Obsidian Nav v2  -->     /podcast OSS  --> OSS Hardcoded
Cut redundancy                Show companion KCs       Consolidation     Audit + Fix
Add 7 LLM topics              + storyboards + tiers    (clone-and-run)   (MCP/flags/tools/
        |                                                                 plugins/intent/
        v                                                                 governance/refs)
W4b (Lab-only, after W4 EN gold master)
Podcast PT-BR Mirror
Translate EN v2 -> PT-BR (private fork)
```

**Dependencies**: W4 (EN gold) blocks W4b (PT-BR mirror). W5 needs the W4 v2 scripts to write related-files manifests. W6 needs W2 + W5 done. W3 is independent. **W7 added 2026-05-02** -- depends on W2 + W3 + W6 done (audits everything they touched).

**Parallelizable now**: W2, W3, W4 can run concurrently after W1.

---

## 5. Wave 1: Boot Model Fix [DONE this session]

**Status**: Implemented and committed locally. Validation passed (`resolve_model('n07') -> claude-opus-4-7`).

### Artifacts changed

| Action | Path | Change | Reason |
|--------|------|--------|--------|
| EDIT | `boot/_shared/resolve_model.ps1` | Add `$shorthandMap` hashtable (opus/sonnet/haiku -> latest) after YAML parse; replace 3 hardcoded fallbacks `claude-opus-4-6 -> claude-opus-4-7` | Single source of expansion |
| EDIT | `boot/_shared/claude_boot.sh` | Replace `claude-opus-4-6` -> `claude-opus-4-7` fallback | Bash parity with PS |
| EDIT | `boot/cex.ps1` | Use `Resolve-NucleusModel` for `--model` flag; remove hardcoded `claude-opus-4-6` from comment line, modelShort, banner, cliArgs | Boot script no longer lies about model |
| EDIT | `boot/n07.ps1` | Same as cex.ps1 (was duplicate hardcoded model) | Both N07 boot paths consistent |
| EDIT | `boot/n01.ps1` ... `boot/n06.ps1` | Comment line `# Model: claude-opus-4-6` -> `# Model: resolved at runtime` | Cosmetic, prevents confusion |
| EDIT | `boot/cex.sh`, `boot/n03.sh`, `boot/n07.sh` | Fallback `claude-opus-4-6` -> `claude-opus-4-7` | Shell parity |
| EDIT | `_tools/cex_model_resolver.py` | Add `_SHORTHAND_MAP`; expand at line 230; default fallback `claude-opus-4-7` | Python parity with PS resolver |
| EDIT | `_tools/cex_cli_resolver.py` | Default fallback `claude-opus-4-7` | Consistency |
| EDIT | `_tools/cex_8f_motor.py` | `tiers.high/max -> claude-opus-4-7` | Default tier maps |

### Acceptance criteria for W1

- [x] `python -c "from cex_model_resolver import resolve_model; print(resolve_model('n07')['model'])"` prints `claude-opus-4-7`
- [x] `boot/cex.ps1` does not contain the literal string `claude-opus-4-6` anywhere
- [x] `cex_sanitize.py --check` passes (ASCII clean)
- [ ] `git grep "claude-opus-4-6"` only matches historical/cost trackers (intentional retention)

---

## 6. Wave 2: 8F Decompose Dispatch Mode

**Goal**: Make `bash _spawn/dispatch.sh decompose <nucleus> <task>` a first-class mode that runs Stage 1 (Opus reasoning -> prompt_package), Stage 2 (cheap model -> raw artifact), Stage 3 (deterministic tools -> validation/commit/signal).

### How files correlate today

```
USER ENTRYPOINT                NUCLEUS BOOT                       MODEL RESOLUTION
                                                                   
 dispatch.sh         -->       spawn_solo.ps1 (claude session)    
   solo|grid|swarm                 |                               
                                   v                               
                               boot/n0X.ps1                        
                                   |                               
                                   v                               
                               resolve_model.ps1 -- reads -->     nucleus_models.yaml
                                   |                                       |
                                   v                                       v
                               $env:CEX_MODEL_OVERRIDE             tiers: full_8f, f6_generation, ...
                                   |
                                   v
                               claude --model {resolved}

8F EXECUTION                   PROMPT PACKAGE                     VALIDATION
                                                                   
 cex_8f_runner.py   -->        tpl_prompt_package.md (template)   cex_doctor.py
   --execute                      |                                cex_score.py
   --mode A|B|auto                v                                cex_compile.py
                              .cex/runtime/packages/{nucleus}_*    
                              (NOT WRITTEN BY ANY EXISTING TOOL)   
```

### What's missing

- **No `decompose` case in `_spawn/dispatch.sh`**. Modes today: `solo`, `grid`, `grid-haiku`, `ollama`, `swarm`, `stop`, `status`.
- **No prompt_package writer in `_tools/cex_8f_motor.py`**. Stage 1 has nowhere to emit its output.
- **No `--prompt-package-file` flag in `_tools/cex_8f_runner.py`**. Stage 2 has no way to consume Stage 1's output.
- **No stage-aware boot in `boot/n0X.ps1`**. The wrapper can't tell "this spawn is Stage 2 of a decomposed build."
- **No completion handshake**. Stage 1 ends -> who triggers Stage 2? Currently nothing.

### Artifacts to change/create

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| CREATE | `_tools/cex_decompose.py` | code | ~6KB | Orchestrator: receives nucleus+task, invokes Stage 1 (subprocess: `cex_8f_runner.py --stage 1`), reads `.cex/runtime/packages/{hash}.md`, invokes Stage 2 (`cex_8f_runner.py --stage 2 --prompt-package-file ...`), runs Stage 3 tools, writes signal. Single Python file, idempotent, ASCII-only. |
| CREATE | `_tools/cex_decompose.md` | api_reference | ~2KB | Companion doc for cex_decompose.py: CLI flags, exit codes, environment variables (CEX_DECOMPOSE_STAGE1_MODEL, CEX_DECOMPOSE_STAGE2_MODEL), examples. |
| EDIT | `_spawn/dispatch.sh` | code | +40 lines | Add `decompose)` case after `swarm)` (~line 248). Forwards to `python _tools/cex_decompose.py --nucleus $NUCLEUS --task "$TASK_TEXT" --stage-1-model ${MODEL_S1:-opus} --stage-2-model ${MODEL_S2:-haiku}`. Supports `-w` worktree flag inheritance. |
| EDIT | `_tools/cex_8f_runner.py` | code | +30 lines | Add `--stage 1\|2\|3` flag (default: full pipeline). Stage 1 stops after F4 and writes prompt_package. Stage 2 requires `--prompt-package-file`, runs F6 only. Stage 3 runs F7+F8 (already deterministic). |
| EDIT | `_tools/cex_8f_motor.py` | code | +25 lines | Add `write_prompt_package(plan, output_path)` -- serializes F1-F4 reasoning into the `tpl_prompt_package.md` schema. Frontmatter with `stage: 1`, `nucleus`, `kind`, `parent_intent_hash`. |
| EDIT | `N00_genesis/P03_prompt/tpl_prompt_package.md` | template | +0 lines | Verify schema matches what `cex_8f_motor.write_prompt_package` emits; add `stage_2_model_hint` field if missing. Source of truth for Stage 1 output. |
| EDIT | `.cex/config/nucleus_models.yaml` | config | +5 lines | Tiers section: add `decompose:` key with `stage_1: opus`, `stage_2: haiku`, `stage_2_fallback: [gemini-2.5-flash, qwen3:8b]`. |
| CREATE | `.cex/runtime/packages/.gitkeep` | dir marker | 0B | Ensure directory exists for prompt_package outputs. |
| EDIT | `.gitignore` | config | +1 line | Ignore `.cex/runtime/packages/*.md` (transient artifacts). Keep `.gitkeep`. |
| EDIT | `_tools/cex_boot_pipeline.py` | code | +15 lines | Read `decompose` tier from YAML when CEX_DECOMPOSE_STAGE env var set; return appropriate model for the current stage. |
| EDIT | `.claude/rules/n07-orchestrator.md` | rule | +20 lines | Add "Decomposed Dispatch" section under "Quick Dispatch": when to use decompose vs solo, env vars, examples. |
| EDIT | `_docs/specs/spec_8f_decompose.md` | spec | +30 lines | Add "Section 5: dispatch.sh integration" describing the new mode + stage-1/stage-2 protocol. |

### Data flow (after W2)

```
N07: bash dispatch.sh decompose n03 "create kc_x"
        |
        v
   cex_decompose.py
        |
        +--Stage 1 spawn--> spawn_solo.ps1 (CEX_DECOMPOSE_STAGE=1, CEX_MODEL_OVERRIDE=claude-opus-4-7)
        |                       |
        |                       v
        |                   boot/n03.ps1 -> claude --model opus -> cex_8f_runner.py --stage 1
        |                       |
        |                       v
        |                   .cex/runtime/packages/n03_kc_x_a1b2.md  (prompt_package)
        |                       |
        |                       v signal: stage1_complete
        |
        +--Stage 2 spawn--> spawn_solo.ps1 (CEX_DECOMPOSE_STAGE=2, CEX_MODEL_OVERRIDE=claude-haiku-4-5-20251001)
        |                       |
        |                       v
        |                   boot/n03.ps1 -> claude --model haiku -> cex_8f_runner.py --stage 2 --prompt-package-file ...
        |                       |
        |                       v
        |                   N03_engineering/P01_knowledge/library/kc_x.md  (raw artifact)
        |                       |
        |                       v signal: stage2_complete
        |
        +--Stage 3 inline-> cex_doctor.py + cex_score.py + cex_compile.py + git commit + signal: complete
```

### Acceptance criteria for W2

- [ ] `bash _spawn/dispatch.sh decompose n03 "create kc_test_decompose"` runs end-to-end without manual intervention
- [ ] Stage 1 produces a valid prompt_package in `.cex/runtime/packages/`
- [ ] Stage 2 consumes it and produces an artifact passing `cex_doctor.py` with score >= 8.0
- [ ] Total cost for a knowledge_card build via decompose is <= 30% of solo Opus build (measurable via cex_cost_tracker.py)
- [ ] `git log` shows a single commit, not 3, after the decomposed run completes
- [ ] N07 can read this rule in `.claude/rules/n07-orchestrator.md` and dispatch decompose without re-reading the spec

---

## 7. Wave 3: Public Repo Sync

**Goal**: Close the 30-commit, 2-tag, 2-version delta between lab and public. Add infrastructure so the gap can never reopen silently.

### How files correlate today

```
LAB                            (manual git push)              PUBLIC
                                                              
 origin/main         <----- ??? ----->                         public/main
   v1.5.0 tag                                                    v1.3.0 (latest tag)
   pyproject.toml: 1.3.0 (drifted)                              pyproject.toml: 1.3.0
   CHANGELOG.md: stops at v1.3.0                                CHANGELOG.md: same
   no release.yml in CI                                         no release.yml
```

### Artifacts to change/create

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| CREATE | `_tools/cex_release.py` | code | ~5KB | Pre-checks (cex_release_check.py), strip private content per spec_exchange_protocol.md, `git push public main`, push tags, `gh release create`. Idempotent. Dry-run flag. |
| CREATE | `_spawn/release_to_public.sh` | script | ~30 lines | Bash wrapper invoking cex_release.py for cross-platform N07 dispatch. |
| CREATE | `.github/workflows/release.yml` | ci | ~40 lines | Trigger on `push: tags: [v*]` -- runs cex_release_check, creates GitHub Release with auto-generated notes from CHANGELOG. |
| CREATE | `.github/workflows/cron_sync.yml` | ci | ~25 lines | Daily check: fetch lab, compare commit count to public, open issue if delta > 5 commits or any tag missing. |
| CREATE | `docs/upgrading.md` | guide | ~3KB | "Staying Updated" guide for OSS cloners: `git pull`, conflict handling for user-modified configs, `cex_doctor.py` post-check, version pinning via tags. (Originally `_docs/UPGRADING.md`; relocated to canonical `docs/` per gapfill_r8.) |
| EDIT | `README.md` | doc | +20 lines | Add "Staying Updated" section linking to UPGRADING.md. Update version badge to current. |
| EDIT | `QUICKSTART.md` | doc | +10 lines | Add `git pull origin main` to the "First-week ritual" step. |
| EDIT | `CONTRIBUTING.md` | doc | +15 lines | Document the lab->public sync flow for contributors who fork from public. |
| EDIT | `CHANGELOG.md` | doc | +60 lines | Add v1.4.0 entry (8F Decompose pipeline, STRESS_TEST evidence) and v1.5.0 entry (whichever was the May tag). Date-stamped. |
| EDIT | `pyproject.toml` | config | 1 line | `version = "1.5.0"` (or current latest tag) |
| EDIT | `N05_operations/P09_config/concept_registry.yaml` | config | +3 lines per concept | Add `visibility: public\|lab-only` field. Required field going forward. |
| EDIT | `_docs/specs/spec_exchange_protocol.md` | spec | +30 lines | Add "Push side: lab -> public" section (currently only documents pull side). Reference cex_release.py. |
| ACTION | manual | -- | -- | `git push public main`; `git push public v1.4.0 v1.5.0`. |

### Acceptance criteria for W3

- [ ] `git ls-remote --tags public \| grep v1.5` returns the tag
- [ ] `git rev-list --count public/main..main` returns 0
- [ ] Public repo README displays current version
- [ ] `gh release list --repo GatoaoCubo/cex` shows v1.4.0 and v1.5.0
- [ ] `bash _spawn/release_to_public.sh --dry-run` runs without error
- [ ] `docs/upgrading.md` exists and is linked from README
- [ ] `cron_sync.yml` is wired and has run at least once

---

## 8. Wave 4: Podcast EN v2 (Cut Redundancy + Add Universal LLM Content)

**Goal**: Rewrite the 10 EN interview scripts. Keep each episode's unique anchor (metaphors, specific reveals). Cut ~3,450 words of repeated explanations. Replace with 7 universal LLM mastery topics that apply beyond CEXAI.

### Redundancy budget per episode

| Episode | Recoverable Words | Replacement Topic |
|---------|-------------------|-------------------|
| Ep01 (anchor) | ~0 | (keep -- introduces all concepts) |
| Ep02 (8F) | ~150 | **Open variables**: leaving template slots intentionally blank so the LLM picks contextually |
| Ep03 (Pillars) | ~200 | **Meta-construction**: building filing systems that build themselves (fractal as a universal pattern) |
| Ep04 (Kinds) | ~250 | **Reusable templates**: one kind contract becomes a factory for infinite variants -- template-first construction |
| Ep05 (Nuclei) | ~200 | **Prompt engineering at scale**: assigning each agent a "lens" (optimization function) -- works for solo prompt variants too |
| Ep06 (CLI) | ~400 | **Zero-token automation**: identify what should NEVER touch an LLM -- universal cost reduction technique |
| Ep07 (Git) | ~550 | **Persistence architecture**: durable LLM output via commit hooks + frontmatter contracts + retrieval from your own past -- universal pattern |
| Ep08 (Exchange) | ~350 | **Composability contracts**: schema + version + quality as the universal trust primitives that make any knowledge tradeable |
| Ep09 (Multi-runtime) | ~500 | **Runtime abstraction**: model-agnostic prompts/templates from day one -- portable reasoning |
| Ep10 (JARVIS) | ~850 | **Bootstrapping from convention**: actual meta-construction techniques that built CEXAI -- typed frontmatter as MVC for any LLM infrastructure |

### Artifacts to change

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| EDIT | `_courses/video_series/interview/int_ep02_8f_pipeline.md` | prompt_template | ~unchanged | Cut ~150w from Q5 redundant recap; add "Open Variables" sub-question (Gato3 asks how the 8F template handles unknowns; N07 explains intentional blanks). |
| EDIT | `_courses/video_series/interview/int_ep03_twelve_pillars.md` | prompt_template | ~unchanged | Cut ~200w from Q5 triad recap; add "Meta-Construction" sub-question (fractal pattern as universal). |
| EDIT | `_courses/video_series/interview/int_ep04_kinds.md` | prompt_template | ~unchanged | Cut ~250w from Q4 triad re-explanation; add "Reusable Templates" sub-question. |
| EDIT | `_courses/video_series/interview/int_ep05_nuclei.md` | prompt_template | ~unchanged | Cut ~200w from Q5 product launch flow; add "Prompt Engineering Lenses" sub-question. |
| EDIT | `_courses/video_series/interview/int_ep06_cli_tools.md` | prompt_template | ~unchanged | Cut ~400w from Q3+Q4 Mode A/B repeat; add "Zero-Token Automation Patterns" sub-question. |
| EDIT | `_courses/video_series/interview/int_ep07_git_intelligence.md` | prompt_template | ~unchanged | Cut ~550w from Q1+Q2+Q5 (close-tab-gone, compound, ChatGPT export); add "Persistence Architecture for Any LLM" sub-question. |
| EDIT | `_courses/video_series/interview/int_ep08_exchange.md` | prompt_template | ~unchanged | Cut ~350w from Q2+Q4 export-untyped + compound; add "Composability Contracts" sub-question. |
| EDIT | `_courses/video_series/interview/int_ep09_multi_runtime.md` | prompt_template | ~unchanged | Cut ~500w from Q3 Mode B re-walk + Q4 sovereignty; add "Runtime-Agnostic Prompt Design" sub-question. |
| EDIT | `_courses/video_series/interview/int_ep10_build_jarvis.md` | prompt_template | ~unchanged | Cut ~850w from Q2 (8F re-walk) + Q3 (compound) + Q5 (ChatGPT); add "Bootstrap From Convention" closing. |
| CREATE | `_courses/video_series/companion_kc/kc_universal_llm_techniques.md` | knowledge_card | ~6KB | New KC: the 7 universal techniques as a reference card. Cross-linked from each affected episode. |
| EDIT | `_courses/video_series/INDEX.md` | context_doc | +10 lines | Document the redundancy-cut policy + universal LLM techniques layer. |
| EDIT | `_courses/video_series/curriculum_video_series.md` | curriculum_config | +20 lines | Update Bloom levels: each episode now has a "universal application" objective in addition to the CEXAI-specific one. |

### Acceptance criteria for W4

- [ ] Each affected episode passes `cex_doctor.py` and stays within `format: podcast_10min` byte cap
- [ ] No redundancy phrase appears in more than 2 episodes (verified by simple grep audit)
- [ ] `kc_universal_llm_techniques.md` is referenced from all 9 affected episodes' `related:` field
- [ ] Total word count across 10 episodes is within ±5% of v1
- [ ] Each universal topic has at least one concrete example (open vars: a real CEXAI YAML; templates: a real builder ISO; etc.)

---

## 9. Wave 4b: Podcast PT-BR Mirror (Lab-Only)

**Goal**: After W4 EN gold master, create a private PT-BR fork. Stays out of public.

### Artifacts to create (all in lab, none pushed to public)

| Action | Path | Kind | Notes |
|--------|------|------|-------|
| CREATE | `_courses/video_series/_pt/interview/int_ep01_what_is_cexai.md` ... `int_ep10_build_jarvis.md` | prompt_template | PT-BR translations of v2 scripts. Speaker labels stay Gato3/N07. |
| CREATE | `.cex/config/podcast_config_pt.yaml` | env_config | Override config with `voices.host: pt-BR-FranciscaNeural`, `voices.guest: pt-BR-AntonioNeural`. |
| EDIT | `.gitignore` | config | Add `_courses/video_series/_pt/` and `.cex/config/podcast_config_pt.yaml` to ignore for `public` remote. |
| CREATE | `.gitattributes` | config | Use `export-ignore` for the PT-BR paths so `git archive` excludes them. |
| EDIT | `N05_operations/P09_config/concept_registry.yaml` | config | Mark `podcast_pt` concept with `visibility: lab-only`. |

**Note**: The skill `/podcast play ep01 --config .cex/config/podcast_config_pt.yaml --interview-dir _courses/video_series/_pt/interview` works without code changes (config is already an open variable per DP4 of dr_podcast_stack).

### Acceptance criteria for W4b

- [ ] `git ls-files _courses/video_series/_pt/` shows files locally
- [ ] `git push public main` does NOT push the `_pt/` directory (verified by inspecting public after push)
- [ ] `/podcast play ep01 --config .cex/config/podcast_config_pt.yaml` plays PT-BR with PT-BR voices
- [ ] EN and PT-BR scripts share the same heading structure so Obsidian nav still works on either

---

## 10. Wave 5: Obsidian Nav v2 (Show Companion Artifacts)

**Goal**: When `/podcast play ep01` runs, Obsidian shouldn't only display the script. It should surface companion KCs, storyboards, and tier variants as the narration progresses -- demonstrating the actual repo composition to the listener.

### How nav works today

`cex_say_show.py:_fire_uri()` opens one file at one heading per Q&A block. The episode plays linearly through the script. No companion files are surfaced.

### What we want

A per-episode "tour manifest" that pairs script sections to other repo files. During Opening, show the script; during Q1, switch to the companion KC; during Q3, switch to a storyboard; during the Closing, switch to graph view. Nav becomes a guided repo walkthrough.

### Artifacts to change/create

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| CREATE | `_courses/video_series/manifests/manifest_ep01.yaml` ... `manifest_ep10.yaml` | data | ~1KB each | Per-episode nav schedule. Maps each script heading to a list of `{file, heading, dwell_ms}` Obsidian targets. Sources: companion_kc, storyboards, related KCs from other pillars (e.g., Ep04 -> show kc_kind.md from N00_genesis). |
| CREATE | `_courses/video_series/manifests/_schema.yaml` | data_contract | ~500B | Schema for manifest_ep*.yaml. Required: episode_id, anchors (list of {script_heading, companion_files}). |
| EDIT | `_tools/cex_say_show.py` | code | +60 lines | Add `--manifest-file` flag. When set, before each `--heading` jump in the script, fire URIs for companion files in the manifest. Add `--dwell-ms` for hold time on companion before next narration starts. |
| EDIT | `.claude/skills/podcast.md` | skill | +20 lines | Document the manifest-driven nav. Add "Tour Mode" subsection. New flag `/podcast play ep01 --tour` (auto-loads manifest_ep01.yaml). |
| EDIT | `_courses/video_series/companion_kc/kc_podcast_production.md` | knowledge_card | +15 lines | Document the manifest pattern + Tour Mode in the production recipe. |

### Manifest schema example

```yaml
id: manifest_ep01
episode_id: ep01_what_is_cexai
anchors:
  - script_heading: "Opening [0:00-0:30]"
    companion: []  # no extras during opening
  - script_heading: "Question 2: So What Is It? [2:30-4:30]"
    companion:
      - file: _courses/video_series/companion_kc/kc_ep01_what_is_cexai.md
        heading: "The Three Properties"
        dwell_ms: 3000
  - script_heading: "Question 4: Just Show Me [6:30-8:30]"
    companion:
      - file: N00_genesis/P01_knowledge/library/kind/kc_knowledge_card.md
        heading: "Frontmatter Required Fields"
        dwell_ms: 4000
      - file: _courses/video_series/storyboards/sb_ep01_what_is_cexai.md
        heading: "Scene 4: Three commands"
        dwell_ms: 3000
```

### Acceptance criteria for W5

- [ ] All 10 manifest files exist and pass `_schema.yaml` validation
- [ ] `/podcast play ep01 --tour` opens at least 3 different files during playback (not just the script)
- [ ] Manifest validation runs as part of `cex_doctor.py` if a `manifests/` directory is present
- [ ] PT-BR `--config` works with the same EN manifests (companion files are the same)

---

## 11. Wave 6: /podcast OSS Consolidation (Clone-and-Run)

**Goal**: A fresh `git clone https://github.com/GatoaoCubo/cex.git`, followed by 3 documented commands, ends with `/podcast play ep01` playing the first episode with full Obsidian nav.

### Required clone-and-run sequence (must work end-to-end)

```bash
git clone https://github.com/GatoaoCubo/cex.git
cd cex
pip install edge-tts pyyaml
# Open Obsidian, point at this repo as vault, install Advanced URI plugin
python _tools/cex_podcast_setup.py --fix
# In Claude Code:
/podcast play ep01 --tour
```

### Artifacts to change/create

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| EDIT | `_tools/cex_podcast_setup.py` | code | +30 lines | Add cross-OS Obsidian executable detection (already in cex_say_show.py via `_find_obsidian_executable`) -- promote to shared util `_tools/cex_obsidian_util.py`, import from both. |
| CREATE | `_tools/cex_obsidian_util.py` | code | ~3KB | Cross-OS Obsidian launch + detection (move from cex_say_show.py). Single source of truth. |
| EDIT | `_tools/cex_say_show.py` | code | -50 lines | Replace inline `_find_obsidian_executable` and `ensure_obsidian_running` with `from cex_obsidian_util import ...`. |
| EDIT | `QUICKSTART.md` | doc | +25 lines | Add "Try the Podcast" section after the basic clone. 3-command walkthrough above. |
| EDIT | `README.md` | doc | +10 lines | Add `/podcast play ep01 --tour` to the "Showcase Demos" list. |
| EDIT | `.claude/commands/podcast.md` | instruction | +15 lines | Add "First-time setup" subsection at top of the command. |
| CREATE | `examples/07_podcast_walkthrough/README.md` | guide | ~2KB | End-to-end example folder showing the OSS clone-and-run path with screenshots if possible. |
| EDIT | `_tools/cex_release_check.py` | code | +20 lines | Add a `_check_podcast_runnable()` test: validate skill exists, command exists, manifest schema parses, episode files present. |

### Acceptance criteria for W6

- [ ] On a fresh Windows machine: clone -> `pip install edge-tts pyyaml` -> open Obsidian + Advanced URI -> `cex_podcast_setup.py --fix` -> `/podcast play ep01 --tour` plays end-to-end
- [ ] On Mac: same flow works (cex_obsidian_util uses `/Applications/Obsidian.app`, audio uses `afplay`)
- [ ] On Linux: same flow works with flatpak Obsidian + mpv/ffplay
- [ ] `cex_release_check.py` passes with all podcast checks
- [ ] OSS user can complete the entire flow without reading any code -- only README + QUICKSTART

---

## 11b. Wave 7: OSS Hardcoded Audit + Fix [ADDED 2026-05-02]

**Goal**: Audit and fix every layer of CEX for OSS-friendliness. A fresh OSS clone should work for ANY user without manual surgery. Covers 7 dimensions x 3 layers.

### The 11 audit dimensions [expanded 2026-05-02]

1. **MCPs** -- `.mcp.json`, per-nucleus overlays, secrets, hardcoded paths
2. **Flags** -- per-CLI flags (claude/gemini/codex) hardcoded vs configurable
3. **Tools** -- `_tools/*.py` with hardcoded user paths, brand strings, model IDs
4. **Plugins** -- Obsidian + IDE + hook plugins (required vs optional, documentation)
5. **Intent resolution** -- prompt_compiler PT/EN drift, hardcoded kind/pillar IDs
6. **Governance** -- per-nucleus RBAC, hooks, quality gates portability
7. **Phantom references** -- broken `[[wikilinks]]`, broken paths in YAML, dead `related:` entries
8. **Window styling** -- hardcoded window titles, session names, ASCII banners, sin lens strings (e.g. "Orchestrating Sloth" hardcoded in `boot/n07.ps1`)
9. **Headers + footers** -- boot banners, intro/outro text, version display -- should source from `brand_config.yaml` + `oss_defaults.yaml`
10. **Debugging output** -- log formats, status indicators (`[OK]`/`[FAIL]`/`[WARN]`), tier colors -- portable across Windows Terminal/CMD/iTerm/gnome-terminal
11. **Cleaning** -- cex_hygiene + cleanup commands handle `os.path.expanduser`; transient state in `.cex/runtime/` cleans cleanly (no stale orphans from prior user sessions)

### The 3 layers

- **Global** -- root configs (`.mcp.json`, `.claude/settings.json`, `.cex/config/*`)
- **Per-nucleus** -- `.claude/nucleus-settings/n0X.json`, `boot/n0X.ps1`, `.mcp-n0X.json`
- **OSS-public** -- everything that ships in `git clone public`

### Artifacts to change/create

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| CREATE | `_docs/audits/audit_oss_hardcoded_2026_05_02.md` | audit_log | ~8KB | Full findings report with 9 sections + severity matrix + fix plan |
| CREATE | `_tools/cex_oss_audit.py` | code | ~4KB | Automated scanner: hardcoded patterns, broken wikilinks, broken paths, JSON output. Runs in <60s. |
| CREATE | `.cex/config/oss_defaults.yaml` | env_config | ~2KB | Single source of truth for OSS defaults (brand name, vault, repo URL); loaded by cex_bootstrap.py |
| EDIT | `.mcp.json` | config | varies | Replace user-specific paths with `${env vars}` |
| EDIT | `_tools/*.py` (varies) | code | varies | Fix hardcoded `C:\Users\CEX` etc. -- use `os.path.expanduser` or repo-relative |
| EDIT | `.claude/skills/*.md` (varies) | skill | varies | Audit for hardcoded vault names per dr_podcast_stack DP4 (open variables only) |
| EDIT | `.claude/commands/*.md` (varies) | instruction | varies | Same audit |
| EDIT | `_docs/specs/spec_mcp_security_policy.md` | spec | +40 lines | Add "OSS-friendly MCP config" section |
| EDIT | `README.md` | doc | +10 lines | Add "MCP setup for new users" section |

### Acceptance criteria for W7

- [ ] Audit doc has all 9 sections + severity counts
- [ ] `cex_oss_audit.py --json` produces machine-readable report
- [ ] `oss_defaults.yaml` exists and is wired into cex_bootstrap.py
- [ ] Zero BLOCKER issues remaining (HIGH/MEDIUM can defer to next mission)
- [ ] All fixes documented with before/after snippets
- [ ] No regressions: solo + grid + /podcast + /build still work after fixes

### Severity rubric for W7

| Severity | Definition | Action |
|----------|-----------|--------|
| BLOCKER | OSS user cannot run CEX (e.g., hardcoded API key in .mcp.json) | Fix in W7 |
| HIGH | OSS user must edit code/config to make it work for them | Fix in W7 if surgical |
| MEDIUM | OSS user gets warnings or degraded experience | Defer to next mission |
| LOW | Cosmetic; phantom reference in non-critical artifact | Defer or batch-fix later |

---

## 12. Cross-Wave Wiring Diagram

```
+-----------------------------+
|    nucleus_models.yaml      |  <-- single source of truth for tiers
|    (tiers, fallback chains) |
+--------------+--------------+
               |
               v
+-----------------------------+
|   resolve_model.ps1 / .py   |  <-- W1 fix here (shorthand expansion)
|   (CEX_MODEL_OVERRIDE wins) |
+--------------+--------------+
               |
        +------+------+
        |             |
        v             v
+--------------+  +-------------------+
| boot/cex.ps1 |  |   boot/n0X.ps1    |
| (N07 entry)  |  |   (nucleus boot)  |
+------+-------+  +---------+---------+
       |                    |
       v                    v
+---------------+  +-----------------------+
| dispatch.sh   |  | claude --model {res}  |
| modes:        |  +-----------------------+
|  solo, grid,  |
|  swarm,       |
|  *decompose*  |  <-- W2: new mode
+------+--------+
       |
       v
+-----------------------------+
|   cex_decompose.py          |  <-- W2: new orchestrator
| Stage1 -> packages/         |
| Stage2 -> artifact          |
| Stage3 -> doctor+score+commit|
+-----------------------------+

+-----------------------------+
|    .claude/skills/podcast   |  <-- W4/W5/W6 surface
+--------------+--------------+
               |
               v
+-----------------------------+
|   _tools/cex_say_show.py    |
|   _tools/cex_obsidian_util  |  <-- W6: extracted shared util
+--------------+--------------+
               |
        +------+------+
        |             |
        v             v
+--------------+  +-------------------+
| interview/   |  | manifests/        |  <-- W5: new
| int_ep*.md   |  | manifest_ep*.yaml |
+------+-------+  +---------+---------+
       |                    |
       +---------+----------+
                 v
        +-----------------+
        | _pt/ (lab-only) |  <-- W4b: PT-BR fork
        +-----------------+

+-----------------------------+
|   _tools/cex_release.py     |  <-- W3: new
|   _spawn/release_to_public  |
|   .github/release.yml       |
|   .github/cron_sync.yml     |
+--------------+--------------+
               |
               v
+-----------------------------+
|     public/main + tags      |  <-- gap closes
+-----------------------------+
```

## 13. Done When (master acceptance)

- [x] W1: model resolver expands `opus -> claude-opus-4-7` everywhere; boot scripts no longer lie about the model
- [ ] W2: `dispatch.sh decompose` runs end-to-end at <= 30% solo cost
- [ ] W3: public is current; v1.4+v1.5 tagged; UPGRADING.md exists; release CI live
- [ ] W4: 10 EN scripts cut redundancy and add 7 universal LLM topics; `kc_universal_llm_techniques.md` cross-linked
- [ ] W4b: PT-BR mirror exists locally, never reaches public
- [ ] W5: 10 manifests + Tour Mode + cross-platform Obsidian util shared
- [ ] W6: OSS clone-and-run validated on 3 OSes; release_check passes podcast section

## 14. Risks + Mitigations

| Risk | Severity | Mitigation |
|------|----------|------------|
| Decompose Stage 2 model fails (Haiku quota, Gemini outage) | MEDIUM | Fallback chain in `nucleus_models.yaml.tiers.decompose.stage_2_fallback`; cex_decompose.py respects it. |
| PT-BR mirror leaks to public via overzealous `git add .` | HIGH | `.gitattributes export-ignore` + concept_registry visibility field + pre-push hook checking for `_pt/` paths in remote `public`. |
| EN script v2 loses educational value by cutting too aggressively | MEDIUM | Each cut is REPLACEMENT, not deletion. Universal LLM topics are equally educational, just less CEXAI-specific. |
| Manifest files become stale when episodes are edited | LOW | `_schema.yaml` validation in cex_doctor.py; CI fails if heading referenced in manifest doesn't exist in script. |
| OSS user fails clone-and-run on Mac/Linux | MEDIUM | W6 explicit testing on 3 OSes; `cex_obsidian_util.py` written with cross-OS detection from day 1 (already done in current cex_say_show.py refactor). |

## 15. Out of Scope (explicit)

- Mechanic-tier and Architect-tier interview scripts (only Driver tier int_ep*.md is in scope for v2)
- Translating to languages other than PT-BR
- Replacing edge-tts with another engine (locked per dr_podcast_stack DP1)
- Cross-platform audio playback regression tests (covered by W6 acceptance, not separate spec)
- Auto-generating storyboards for episodes that don't have them yet

---

**Next step**: `/grid` -- N07 dispatches W2, W3, W4 in parallel waves; consolidates after each.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_oss_wiring_final]] | sibling | 0.26 |
| [[kc_orchestration_vocabulary]] | upstream | 0.25 |
| [[spec_infinite_bootstrap_loop]] | related | 0.23 |
| [[p03_sp_admin_orchestrator]] | upstream | 0.22 |
| [[skill_catalog_cex]] | upstream | 0.22 |
| [[spec_n07_operational_intelligence]] | sibling | 0.22 |
| [[spec_cex_architecture_review]] | downstream | 0.21 |
| [[p02_agent_admin_orchestrator]] | upstream | 0.21 |
| [[p01_kc_cex_project_overview]] | upstream | 0.21 |
| [[p01_kc_orchestration]] | upstream | 0.20 |
