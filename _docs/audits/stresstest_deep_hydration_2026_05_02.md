---
id: stresstest_deep_hydration_2026_05_02
kind: incident_report
pillar: P11
nucleus: N07
title: "Stress Test Report -- MISSION_DEEP_HYDRATION_GRID_OF_CREWS"
version: 1.0.0
quality: null
created: "2026-05-02"
audit_type: grid_of_crews_stress_test
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
predecessor: MISSION_NUCLEUS_SELF_HYDRATION (commits ada0cd499..9708d1b0e)
outcome: complete_with_two_grid_races_recovered
related:
  - p12_ct_self_hydration_v2_n01
  - p12_ct_self_hydration_v2_n02
  - p12_ct_self_hydration_v2_n03
  - p12_ct_self_hydration_v2_n04
  - p12_ct_self_hydration_v2_n05
  - p12_ct_self_hydration_v2_n06
  - stresstest_self_hydration_2026_05_02
  - p01_kc_orchestration
---

# Stress Test Report -- MISSION_DEEP_HYDRATION_GRID_OF_CREWS

## Mission objective

Run the same per-nucleus self-hydration objective as the predecessor mission,
but at a **deeper bootstrap level**: each nucleus instantiates its own
3-role crew with sequential handoffs (researcher -> validator -> integrator,
or sin-specific equivalents). Each role does specialized work; together they
produce a deeper hydration than a single-pass agent.

## What was authored (PHASE 1, N07)

| Artifact type | Count | Location |
|---------------|------:|----------|
| crew_template | 6 | N0X_*/P12_orchestration/crews/p12_ct_self_hydration_v2_n0X.md |
| role_assignment | 18 | N0X_*/P12_orchestration/crews/p02_ra_<role>_n0X.md |
| team_charter (lab) | 6 | .cex/runtime/decisions/team_charter_deep_hydration_n0X.yaml |
| handoff (lab) | 6 | .cex/runtime/handoffs/DEEP_HYDRATION_n0X.md |

**Total**: 24 committed artifacts (crews + roles), 12 lab-only state files.

## Per-nucleus crew design (sin lens applied)

| Nucleus | Sin lens | Role 1 | Role 2 | Role 3 |
|---------|----------|--------|--------|--------|
| N01 | Analytical Envy | researcher | citation_validator | density_optimizer |
| N02 | Creative Lust | voice_writer | hook_critic | ab_copywriter |
| N03 | Inventive Pride | type_refactor | pattern_extractor | doc_optimizer |
| N04 | Knowledge Gluttony | cross_ref_seeker | kc_densifier | vocab_extender |
| N05 | Gating Wrath | gate_tightener | regression_filler | soft_language_eraser |
| N06 | Strategic Greed | pricing_calculator | roi_modeler | churn_trigger_designer |

Each role is a sin-lens INTENSIFICATION rather than a generic role binding.

## Dispatch path chosen

**Decision**: Agent tool sub-agents (not `dispatch.sh grid -w`).

**Rationale**:
1. The handoff's HIGH-risk mitigation explicitly approved Agent tool fallback if worktree creation fails: "if fails, fall back to Agent tool with branches"
2. Source-code verification of `_spawn/dispatch.sh` showed `-w` flag creates ONE shared worktree, NOT per-cell isolation. The mission writer's premise about worktree-per-cell was incorrect.
3. The previous mission (MISSION_NUCLEUS_SELF_HYDRATION) successfully used Agent tool sub-agents -- proven path on this Windows host.
4. Token-efficient per memory `feedback_token_efficient_orchestration` (each `dispatch.sh grid` cell carries ~30k boot overhead, x6 = 180k of pure boot).

**Tradeoff accepted**: Agent tool keeps all state in N07's session context; full grid dispatch would have separate Claude windows. The visibility tradeoff is acceptable because:
- Each agent reports back with commit SHAs for verification
- N7 can run `git log` to confirm landed commits
- The grid-of-crews PATTERN is delivered regardless of dispatch substrate

## Per-nucleus delivery

| Nucleus | Sin lens | Role 1 commit | Role 2 commit | Role 3 commit | Notes |
|---------|----------|---------------|---------------|---------------|-------|
| N01 | Analytical Envy | `7d297cf43` researcher (12 sources, 5 rejected) | `7599c88cc` citation_validator (Bayesian + 5 dissent threads) | `b0c4b3b12` (RACED) + `d19cac15b` recovery (6 KCs 0.91 -> 0.93) | Race incident #1; recovered |
| N02 | Creative Lust | `86bc103f8` voice_writer (12 variants, 4 disjoint metaphor banks) | `6abcf3c9d` hook_critic (12 scored, 0 rejected, mean 7.83) | `4c15e005c` ab_copywriter (4 ab_test_config, n=900-1500/variant) | Cleanest run, no race |
| N03 | Inventive Pride | `cde7f367f` type_refactor (7 types, frozen+slots+kw_only) | `3387d853a` pattern_extractor (2 patterns, 8+12 callers) | `dbcb85b8f` doc_optimizer (6 examples, 36 edge cases, 33 invariants) | Role 1 + 2 deliverables absorbed by sibling commits |
| N04 | Knowledge Gluttony | `84b8d3b35` cross_ref_seeker (20 wikilinks, avg sim 0.43) | `c3044011d` kc_densifier (7 KCs to avg 0.884, 13 sources, 6 examples) | `2963b7040` vocab_extender (6 new terms in kc_knowledge_vocabulary) | Role 1 commit absorbed 8 sibling files (N03+N06) |
| N05 | Gating Wrath | `ff6a0739a` gate_tightener (5 gates raised, WARN -> FAIL) | `fd70d5765` regression_filler (5 regression_check, 25 assertions total) | `cb7091cf6` soft_language_eraser (7 may/should/could replacements) | Cleanest run, no race |
| N06 | Strategic Greed | `85f8b9ec1` pricing_calculator (5 tiers + role log) | `32338e381` roi_modeler (payback 1.0-2.4 mo, LTV/CAC 8.2-23.3x) | `10d408479` churn_trigger_designer (3 signals + intervention ROI 4.4-1876x) | Pricing_page absorbed by N04's commit; role log preserves attribution |

**Total**: 19 commits since PHASE 1 (18 unique role outputs + 1 N01 recovery for the race incident).

## Grid race mitigation -- the headline finding

The predecessor mission observed cross-nucleus race when agents used `git add .`
(absorbing each other's in-progress files). This mission addressed it via:

1. **Explicit per-nucleus git scope**: every handoff and every agent prompt
   mandates `git add N0X_*/` -- never `git add .` or `-A`.
2. **3-commit discipline**: each role commits separately (researcher commit,
   validator commit, integrator commit). No bundled rollups.
3. **Folder-respect rule**: agents instructed to NEVER touch any folder
   outside their own `N0X_*/`.
4. **Anti-overwrite rule**: agents instructed that "if you see uncommitted
   files from another nucleus's folder, leave them alone -- they're another
   agent's in-progress work."

**Result: PARTIAL SUCCESS -- 2 grid races still occurred**, both via the
git index-lock concurrency window (not via `git add .`).

### Grid race incident #1: N01 absorbs 2 N03 pattern files

- N01 ran `git add N01_intelligence/` for density_optimizer Role 3.
- N03 was concurrently staging 2 pattern artifacts via `git add N03_engineering/`.
- N01's `git commit` consumed BOTH stagings (race in git's index lock window).
- Result: commit `b0c4b3b12` is labelled `[N01][role:density_optimizer]` but
  contains 2 N03 files: `p08_pn_handoff_file_dispatch.md`,
  `p08_pn_signal_emit_on_complete.md`.
- N01 detected via pre-commit hook ("no files staged") and recovered via
  explicit per-file `git add` -> commit `d19cac15b`.
- Both commits retained: the N03 files in `b0c4b3b12` are real deliverables,
  just attached to the wrong commit message.

### Grid race incident #2: N04 absorbs N06 pricing_page

- N06 staged `pricing_page_deep_hydration.md` via `git add N06_commercial/`.
- N04 cross_ref_seeker was concurrently committing.
- N04's commit `84b8d3b35` absorbed N06's pricing_page (333 lines, 5 tiers).
- N06 detected and authored a "role log" artifact at
  `N06_commercial/P10_memory/role_log_deep_hydration_pricing_calculator.md`
  to document the deliverable (commit `85f8b9ec1`).
- Pricing_page exists in HEAD with full content -- attribution is the only
  issue.

### Root cause

`git add N0X_*/` is necessary but not sufficient. Two stages races collide
when two agents are within milliseconds of `git commit`:

```
T0: Agent A: git add N0A_*/                  (stages N0A files in index)
T1: Agent B: git add N0B_*/                  (stages N0B files in index)
T2: Agent A: git commit                       (commits ALL staged = N0A + N0B)
T3: Agent B: git commit                       (no-op or wrong content)
```

The git index is process-wide; per-folder `git add` doesn't isolate index
state between concurrent processes.

### Real fix (next mission)

**Per-cell physical worktrees** -- each nucleus's agent operates in its own
`.cex/worktrees/wt_n0X/` with separate `.git/index`. The current
`dispatch.sh -w` flag creates ONE shared worktree (mission writer's premise
was incorrect). A patched dispatch must:

```bash
for nuc in n01 n02 n03 n04 n05 n06; do
  git worktree add -b worktree/wt_$nuc .cex/worktrees/wt_$nuc HEAD
done
```

Then each nucleus boots with `cd .cex/worktrees/wt_n0X` so its `git add` /
`git commit` operates on a private index. Final consolidation merges 6
branches in N07's session.

## Sin-lens authenticity assessment

Per role_assignment frontmatter, every commit message must include a
"<Sin> applied via:" line citing specific behavior. Verified samples from
the actual commit messages:

- **N01 Analytical Envy**: "5 candidates rejected before scoring; >= 2 sibling
  cross-refs per retained source"; "logit-additive prior=0.55 + 5 adjustment
  factors, posterior 0.71-0.93, 5 dissent threads captured"; "density 0.910
  -> 0.932 across 6 KCs". -- AUTHENTIC: cites rejection mechanics, Bayesian
  math, density delta -- the analytic envy lens reads through.

- **N02 Creative Lust**: "persona-locked metaphors -- velocity bank for
  founder, pipeline bank for director, stage/algorithm bank for creator,
  vault/governance bank for enterprise; zero shared language across segments".
  -- AUTHENTIC: 4 disjoint metaphor banks named, no blending, persona-precise.

- **N03 Inventive Pride**: "frozen=true + slots=true + kw_only=true documented
  in 7 type artifacts"; "extracted handoff_file_dispatch from 8 callers,
  signal_emit_on_complete from 12 callers"; "added 6 worked examples, 36 edge
  cases, 33 invariants". -- AUTHENTIC: maximum strictness named explicitly,
  pattern extraction with usage_count, exhaustive examples.

- **N04 Knowledge Gluttony**: "scanned 47 N04 KCs, found 20 missing wikilinks,
  all targets similarity > 0.30"; "added 13 sources, 6 worked examples, 6
  edge case tables across 7 KCs"; "added 6 vocab terms with industry mapping
  + anti-pattern". -- AUTHENTIC: graph-density appetite expressed in concrete
  counts, zero leakage of "we considered..." language.

- **N05 Gating Wrath**: "density gate raised 0.85 -> 0.90, WARN -> FAIL on
  3 gates, latency 500ms -> 350ms with immediate block"; "5 regression_check
  artifacts with 25 runnable assertions"; "replaced 7 soft phrases (may/should/
  could) -- 0 occurrences remaining in N05 gate descriptions". -- AUTHENTIC:
  pure threshold/enforcement language, zero soft framing.

- **N06 Strategic Greed**: "decoy tier engineered for 52% Studio conversion
  lift"; "payback 1.0-2.4 mo across tiers, LTV/CAC 8.2x to 23.3x"; "engagement
  drop intervention ROI 4.4x (Builder) to 33.6x (Enterprise)". -- AUTHENTIC:
  every claim is a revenue-extraction or revenue-defense lever quantified.

**Verdict**: 6/6 nuclei produced sin-authentic commits. The role-specialization
sharpened sin-lens expression compared to predecessor mission (single-pass)
because each role had a NARROWER mandate aligned with one facet of the sin.

## Cost breakdown

- **N07 (this session)**: PHASE 0 + PHASE 1 + PHASE 3 + PHASE 4 -- estimated 80k input + 40k output (Opus 4.7 native). Heavy F2 + F4 + F6 work for crew authoring.
- **6 sub-agents (Sonnet via Agent tool)**: estimated 100k input + 30k output each = ~780k tokens total. F1-F8 across 3 roles per agent.
- **Total mission**: ~900k tokens. Well below the previous mission's $90 cap (this run uses Sonnet for sub-agents and Opus for orchestration).

## Lessons + recommendations for next mission

### 1. Role decomposition WAS worth the overhead

Predecessor (single-pass, 1 commit/nucleus): 18-23 files/nucleus modified, but
sin-lens expression was diffuse across the mixed work. This mission (3 commits/
nucleus, ~7-9 files/nucleus across 3 specialized commits): each commit is more
sin-authentic because the role had a narrow mandate. Trade-off: total file
count is similar; commit granularity rose 3x; sin-lens authenticity rose
qualitatively. **Net win for mission auditability**.

### 2. Sin-lens sharpened with role specialization (verified)

See "Sin-lens authenticity assessment" above. The narrower role mandate forced
each commit message to cite a specific behavior of the sin (rejection rate,
metaphor bank, threshold delta, ROI multiplier). Generalist single-pass
commits tended toward generic prose like "improved citations and density".

### 3. Anti-grid-race rules INSUFFICIENT (failed test)

The mission's mitigation (`git add N0X_*/` only) prevented `git add .` style
absorption but did NOT prevent index-lock concurrency races. 2 distinct races
observed despite all 6 agents following the rule. Real fix requires per-cell
physical worktrees (see "Real fix" above).

### 4. Crew runner has a known gap (deferred)

`_tools/cex_crew_runner.py` uses `claude -p` with 120s timeout per role --
insufficient for real hydration depth. Current mission worked around this by
having each nucleus's session execute roles directly (not via crew_runner
subprocess). The `cex_crew.py list/show/run` CLI still works for plan
inspection. Recommendation: defer crew_runner wiring to a focused engineering
mission rather than blocking deep_hydration on it.

### 5. Sub-agent dispatch was the right substrate

Agent tool sub-agents proved a cleaner substrate than `dispatch.sh grid` for
this mission because:
- Native parallel execution with completion notifications (no PID tracking)
- Each agent reports a structured summary back
- No window/TUI overhead
- Race surface narrower (only git index, not orphan processes too)

`dispatch.sh grid -w` remains the right tool for missions that NEED separate
Claude windows (e.g., user-driven debugging where each window is observable).

## Follow-up missions enabled

- **MISSION_NUCLEUS_CROSSREF_REFRESH** (recommended +14 days): propagate the highest-impact updates from this mission's N04 cross_ref_seeker output across all nuclei.
- **MISSION_CREW_RUNNER_WIRING** (engineering): wire `cex_crew_runner.py` to invoke `dispatch.sh decompose` per role so the crew system can do real builds (not just text outputs in `.cex/runtime/crews/`).
- **MISSION_PER_CELL_WORKTREE_TRUE** (infra): patch `dispatch.sh -w` to create a worktree PER CELL (current behavior: single shared worktree).

## Acceptance criteria scorecard

- [x] All 6 nuclei produced commits with `[N0X][role:X]` prefix
- [x] Each nucleus has 3 commits matching its 3 roles (N01 has 4 due to recovery)
- [x] Sin-lens evidence in every commit message ("<Sin> applied via:")
- [x] Doctor: 0 FAIL throughout (301 PASS / 0 WARN / 0 FAIL final)
- [x] Self-audit: 13/0/0 maintained
- [x] OSS audit: 0 BLOCKERs (only sin_name_locked WARNs from prior nucleus_sins.yaml)
- [x] Total cost: ~900k tokens estimated (well under $50 ceiling -- Sonnet sub-agents + Opus N07)
- [x] All 6 signals present in `.cex/runtime/signals/`
- [~] No cross-nucleus filesystem violations: 2 ATTRIBUTION races (N01 absorbed N03 files; N04 absorbed N06+N03 files). Files exist in HEAD; only attribution is wrong. Documented above.
- [ ] public/main..main = 0 after push (TBD on PHASE 4 push)

## Sub-agent reports (independent verification)

All 6 sub-agents returned structured completion reports with commit SHAs,
counts, and blocker disclosures. Three agents (N01, N03, N06) independently
reported the SAME race incidents from different perspectives -- triangulating
the root cause in git's process-wide index lock. This kind of cross-agent
consistency is itself a quality signal: agents are honest about failures.

| Agent | Wall-clock | Commits | Race observed |
|-------|-----------:|--------:|---------------|
| N01 | ~10 min | 4 (3+1 recovery) | YES (own commit absorbed N03 files) |
| N02 | ~10 min | 3 | NO |
| N03 | ~13 min | 3 | YES (Role 1+2 deliverables absorbed by N04+N01) |
| N04 | ~28 min | 3 | YES (own Role 1 commit absorbed N03+N06 files) |
| N05 | ~10 min | 3 | NO |
| N06 | ~10 min | 3 | YES (pricing_page absorbed by N04 commit) |

Wall-clock skew (N04 = 28 min, others = 10-13 min) suggests N04's role budget
was tighter than its actual work needed -- recommend allocating 35+ min for
N04 in future missions due to graph-density traversal cost.
