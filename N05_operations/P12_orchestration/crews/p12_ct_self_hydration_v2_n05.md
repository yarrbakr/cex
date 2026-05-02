---
id: p12_ct_self_hydration_v2_n05.md
kind: crew_template
8f: F2_become
pillar: P12
nucleus: N05
llm_function: CALL
crew_name: self_hydration_v2_n05
purpose: Coordinate a 3-role crew under Gating Wrath that deepens N05 hydration -- gate_tightener raises HARD checks, regression_filler adds tests, soft_language_eraser purges weak language
process: sequential
crewai_equivalent: "Process.sequential"
autogen_equivalent: "GroupChat.round_robin"
swarm_equivalent: "gate_tightener -> regression_filler -> soft_language_eraser"
handoff_protocol_id: a2a-task-sequential
quality: null
keywords: [gating wrath, n05, self_hydration_v2, gate_tightener, regression_filler, soft_language_eraser, hard checks, regression tests, no soft language, operations nucleus, mission_deep_hydration_grid_of_crews]
density_score: null
title: "Self-Hydration v2 Crew Template -- N05 (Gating Wrath)"
version: "1.0.0"
author: n07_orchestrator
tags: [crew_template, self_hydration, n05, gating_wrath, deep_hydration, mission_v2, sequential, decompose-ready]
tldr: "3-role sequential crew: gate_tightener (HARD checks) -> regression_filler (tests against regressions) -> soft_language_eraser (purge 'should/may/consider'). Deepens N05 hydration via the Gating Wrath lens."
domain: "operations nucleus self-hydration via crew-based decompose"
created: "2026-05-02"
updated: "2026-05-02"
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
related:
  - p02_ra_gate_tightener_n05.md
  - p02_ra_regression_filler_n05.md
  - p02_ra_soft_language_eraser_n05.md
  - p12_ct_quality_sweep.md
  - p12_ct_release_gate.md
  - p12_ct_self_hydration_v2_n03.md
---

## Overview
Instantiate when N05 needs a deeper operations pass than the previous wave.
Each role is a Gating Wrath intensification: gate_tightener converts every
WARN to FAIL where the wrath lens demands it, regression_filler adds the
regression test that should have caught last quarter's incident, soft_language_eraser
purges every "may" / "should" / "consider" from quality gates and replaces it
with "MUST" / "WILL" / "BLOCK". Producer is N05; consumers are every nucleus
gated by N05's quality_gate.

## Roles
| Role | Role Assignment ID | Reason |
|------|---------------------|--------|
| gate_tightener | p02_ra_gate_tightener_n05.md | Scan all N05 quality_gate / regression_check artifacts; raise WARN -> FAIL where wrath demands |
| regression_filler | p02_ra_regression_filler_n05.md | For each gate that was tightened, add a regression test that locks the new behavior |
| soft_language_eraser | p02_ra_soft_language_eraser_n05.md | Purge every "may", "should", "consider" from gate descriptions; replace with "MUST", "WILL", "BLOCK" |

## Process
Topology: `sequential`. Rationale: regression_filler needs to know WHICH
gates were tightened (target the new HARD ones); soft_language_eraser needs
to operate on the final gate text (after both tightening and regression tests
are wired). Gating Wrath demands fixing threshold first, locking it second,
then making the language match.

## Memory Scope
| Role | Scope | Retention |
|------|-------|-----------|
| gate_tightener | shared | persistent (gate changes committed) |
| regression_filler | shared | persistent (tests committed) |
| soft_language_eraser | shared | persistent (text changes committed) |

## Handoff Protocol
`a2a-task-sequential` -- gate_tightener emits `tightened_gate_ids` + reason
per gate; regression_filler emits `new_test_ids` mapped 1:1 to tightened gates;
soft_language_eraser emits `eraser_diff` (lines changed). Each signal includes
Gating Wrath evidence (which threshold raised, which test added, which soft
phrase replaced).

## Success Criteria
- [ ] gate_tightener: >= 4 gates moved from WARN -> FAIL or threshold raised
- [ ] regression_filler: every tightened gate has a regression test artifact
- [ ] soft_language_eraser: 0 occurrences of "may", "should", "consider" in quality_gate descriptions
- [ ] All 3 roles emit a2a-task signals
- [ ] Sin-lens evidence: "Gating Wrath applied via {specific enforcement}"
- [ ] Doctor: 0 FAIL after all 3 commits

## Instantiation
```bash
python _tools/cex_crew.py run self_hydration_v2_n05 \
    --charter .cex/runtime/decisions/team_charter_deep_hydration_n05.yaml \
    --execute
```

## Decompose Notes
soft_language_eraser is mostly mechanical (Stage 2 Haiku ideal).
gate_tightener and regression_filler benefit from Stage 1 Opus reasoning.
Mode A fallback acceptable.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p02_ra_gate_tightener_n05.md]] | upstream | 0.55 |
| [[p02_ra_regression_filler_n05.md]] | upstream | 0.55 |
| [[p02_ra_soft_language_eraser_n05.md]] | upstream | 0.55 |
| [[p12_ct_quality_sweep.md]] | sibling | 0.42 |
| [[p12_ct_release_gate.md]] | sibling | 0.42 |
