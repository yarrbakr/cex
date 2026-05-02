---
id: p12_ct_self_hydration_v2_n04.md
kind: crew_template
8f: F2_become
pillar: P12
nucleus: N04
llm_function: CALL
crew_name: self_hydration_v2_n04
purpose: Coordinate a 3-role crew under Knowledge Gluttony that deepens N04 hydration -- cross_ref_seeker finds missing wikilinks, kc_densifier adds depth, vocab_extender extends vocabulary KCs
process: sequential
crewai_equivalent: "Process.sequential"
autogen_equivalent: "GroupChat.round_robin"
swarm_equivalent: "cross_ref_seeker -> kc_densifier -> vocab_extender"
handoff_protocol_id: a2a-task-sequential
quality: null
keywords: [knowledge gluttony, n04, self_hydration_v2, cross_ref_seeker, kc_densifier, vocab_extender, wikilink discovery, kc depth, vocabulary terms, knowledge nucleus, mission_deep_hydration_grid_of_crews]
density_score: null
title: "Self-Hydration v2 Crew Template -- N04 (Knowledge Gluttony)"
version: "1.0.0"
author: n07_orchestrator
tags: [crew_template, self_hydration, n04, knowledge_gluttony, deep_hydration, mission_v2, sequential, decompose-ready]
tldr: "3-role sequential crew: cross_ref_seeker (wikilink hunger) -> kc_densifier (KC depth) -> vocab_extender (terminology growth). Deepens N04 hydration via the Knowledge Gluttony lens."
domain: "knowledge nucleus self-hydration via crew-based decompose"
created: "2026-05-02"
updated: "2026-05-02"
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
related:
  - p02_ra_cross_ref_seeker_n04.md
  - p02_ra_kc_densifier_n04.md
  - p02_ra_vocab_extender_n04.md
  - p12_ct_knowledge_synthesis.md
  - p12_ct_glossary_sweep.md
  - p12_ct_self_hydration_v2_n01.md
---

## Overview
Instantiate when N04 needs a deeper knowledge pass than the previous wave. Each
role is a Knowledge Gluttony intensification: cross_ref_seeker insatiably
hunts every missing [[wikilink]] target, kc_densifier feeds shallow KCs with
sources/examples/edge cases until satiated, vocab_extender extends vocabulary
KCs with new terms gathered from the cross-ref hunt. Producer is N04;
consumers are every nucleus that retrieves via the knowledge index.

## Roles
| Role | Role Assignment ID | Reason |
|------|---------------------|--------|
| cross_ref_seeker | p02_ra_cross_ref_seeker_n04.md | Scan all N04 KCs for incomplete cross-references; propose missing wikilinks via similarity search |
| kc_densifier | p02_ra_kc_densifier_n04.md | Identify low-density KCs (< 0.85), add sources, examples, edge cases until density >= 0.90 |
| vocab_extender | p02_ra_vocab_extender_n04.md | Extend kc_*_vocabulary KCs with terms gathered during cross-ref hunt; one term per insertion is enough |

## Process
Topology: `sequential`. Rationale: densifier needs the cross-ref map to know
which KCs to thicken (loose KCs at the edges of the graph need depth most);
vocab_extender needs the new examples added by densifier to extract new
controlled-vocab terms. Knowledge Gluttony eats in waves: discover, thicken,
then assimilate vocabulary.

## Memory Scope
| Role | Scope | Retention |
|------|-------|-----------|
| cross_ref_seeker | shared | persistent (xref_diff archived) |
| kc_densifier | shared | persistent (KCs themselves are persistent) |
| vocab_extender | shared | persistent (vocabulary KCs are persistent) |

## Handoff Protocol
`a2a-task-sequential` -- cross_ref_seeker emits `xref_proposal_id`,
kc_densifier emits `densified_kc_ids`, vocab_extender emits `new_term_ids`.
Each signal includes Knowledge Gluttony evidence: count of new wikilinks,
density delta, term count.

## Success Criteria
- [ ] cross_ref_seeker: >= 12 new wikilinks proposed; >= 80% accepted (target valid)
- [ ] kc_densifier: avg N04 KC density rises by >= 0.05; no KC remains < 0.85
- [ ] vocab_extender: >= 4 new vocabulary terms added across kc_*_vocabulary KCs
- [ ] All 3 roles emit a2a-task signals
- [ ] Sin-lens evidence: "Knowledge Gluttony applied via {specific accumulation behavior}"
- [ ] Doctor: 0 FAIL after all 3 commits

## Instantiation
```bash
python _tools/cex_crew.py run self_hydration_v2_n04 \
    --charter .cex/runtime/decisions/team_charter_deep_hydration_n04.yaml \
    --execute
```

## Decompose Notes
cross_ref_seeker can use Stage 2 Haiku (mostly mechanical). kc_densifier
benefits from Stage 1 Opus reasoning (judgment about what to add). vocab_extender
fits Stage 2 Haiku. Mode A fallback acceptable.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p02_ra_cross_ref_seeker_n04.md]] | upstream | 0.55 |
| [[p02_ra_kc_densifier_n04.md]] | upstream | 0.55 |
| [[p02_ra_vocab_extender_n04.md]] | upstream | 0.55 |
| [[p12_ct_knowledge_synthesis.md]] | sibling | 0.42 |
| [[p12_ct_glossary_sweep.md]] | sibling | 0.42 |
