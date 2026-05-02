---
id: p12_ct_self_hydration_v2_n01.md
kind: crew_template
8f: F2_become
pillar: P12
nucleus: N01
llm_function: CALL
crew_name: self_hydration_v2_n01
purpose: Coordinate a 3-role crew under Analytical Envy that deepens N01 hydration -- researcher gathers sources, citation_validator scores Bayesian confidence, density_optimizer collapses prose
process: sequential
crewai_equivalent: "Process.sequential"
autogen_equivalent: "GroupChat.round_robin"
swarm_equivalent: "researcher -> citation_validator -> density_optimizer"
handoff_protocol_id: a2a-task-sequential
quality: null
keywords: [analytical envy, n01, self_hydration_v2, researcher, citation_validator, density_optimizer, bayesian confidence, source freshness, density >= 0.92, intelligence nucleus, mission_deep_hydration_grid_of_crews]
density_score: null
title: "Self-Hydration v2 Crew Template -- N01 (Analytical Envy)"
version: "1.0.0"
author: n07_orchestrator
tags: [crew_template, self_hydration, n01, analytical_envy, deep_hydration, mission_v2, sequential, decompose-ready]
tldr: "3-role sequential crew: researcher (source harvest) -> citation_validator (Bayesian scoring) -> density_optimizer (prose collapse). Deepens N01 hydration via the Analytical Envy lens."
domain: "intelligence nucleus self-hydration via crew-based decompose"
created: "2026-05-02"
updated: "2026-05-02"
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
related:
  - p02_ra_researcher_n01.md
  - p02_ra_citation_validator_n01.md
  - p02_ra_density_optimizer_n01.md
  - p12_ct_competitive_intelligence.md
  - p12_ct_self_hydration_v2_n02.md
  - p12_ct_self_hydration_v2_n03.md
  - p12_ct_self_hydration_v2_n04.md
  - p12_ct_self_hydration_v2_n05.md
  - p12_ct_self_hydration_v2_n06.md
---

## Overview
Instantiate when N01 needs a deeper hydration pass than the previous
MISSION_NUCLEUS_SELF_HYDRATION wave. Each role is a specialized Analytical Envy
lens: researcher harvests sources insatiably, citation_validator subjects every
claim to Bayesian scoring, density_optimizer eliminates prose redundancy until
density >= 0.92. Producer is N01; consumers are downstream nuclei that depend
on N01 facts (N04 KCs, N06 pricing research, N02 audience studies).

## Roles
| Role | Role Assignment ID | Reason |
|------|---------------------|--------|
| researcher | p02_ra_researcher_n01.md | Insatiable source harvest -- scan all N01 artifacts + relevant external context, draft source registry |
| citation_validator | p02_ra_citation_validator_n01.md | Bayesian confidence scoring per source -- freshness, cross-reference verification, dissent capture |
| density_optimizer | p02_ra_density_optimizer_n01.md | Collapse prose to fact density -- target >= 0.92 across N01 hydrated artifacts |

## Process
Topology: `sequential`. Rationale: validator requires the researcher's source
registry before scoring (no registry = nothing to score); optimizer requires
validated sources before collapsing prose (collapsing unvalidated text loses
fidelity). Parallelism would let optimizer rewrite prose grounded on stale or
unscored sources -- analytical envy demands ordering.

## Memory Scope
| Role | Scope | Retention |
|------|-------|-----------|
| researcher | shared | persistent (source_registry saved to N01_intelligence/P01_knowledge) |
| citation_validator | shared | per-crew-instance + dissent log archived |
| density_optimizer | shared | per-crew-instance |

## Handoff Protocol
`a2a-task-sequential` -- each role writes a completion signal with
`artifact_paths` + `quality_score` + sin-lens evidence. The validator reads
`source_registry_id` from researcher signal; the optimizer reads
`validated_source_ids` from validator signal before any prose rewrite.

## Success Criteria
- [ ] researcher: source_registry contains >= 8 sources with confidence + freshness columns
- [ ] citation_validator: every source has Bayesian confidence in [0.0, 1.0] + dissent rationale where divergent
- [ ] density_optimizer: avg density >= 0.92 across hydrated artifacts; no soft language ("may", "should consider")
- [ ] All 3 roles emit a2a-task signals to `.cex/runtime/signals/`
- [ ] Sin-lens evidence in each role's commit message: "Analytical Envy applied via {specific behavior}"
- [ ] Doctor: 0 FAIL after all 3 commits

## Instantiation
```bash
python _tools/cex_crew.py run self_hydration_v2_n01 \
    --charter .cex/runtime/decisions/team_charter_deep_hydration_n01.yaml \
    --execute
```

## Decompose Notes
Each role internally MAY use 8F decompose for its actual artifact builds via
`bash _spawn/dispatch.sh decompose n01 "<role-task>"`. Stage 1 Opus for
reasoning, Stage 2 Haiku for generation. If decompose fails, fall back to
Mode A (full 8F per role) -- value is the grid-of-crews pattern, not
specifically decompose.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p02_ra_researcher_n01.md]] | upstream | 0.55 |
| [[p02_ra_citation_validator_n01.md]] | upstream | 0.55 |
| [[p02_ra_density_optimizer_n01.md]] | upstream | 0.55 |
| [[p12_ct_competitive_intelligence.md]] | sibling | 0.40 |
| [[p12_ct_self_hydration_v2_n04.md]] | sibling | 0.38 |
