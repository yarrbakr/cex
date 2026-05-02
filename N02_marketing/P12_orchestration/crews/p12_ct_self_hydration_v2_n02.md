---
id: p12_ct_self_hydration_v2_n02.md
kind: crew_template
8f: F2_become
pillar: P12
nucleus: N02
llm_function: CALL
crew_name: self_hydration_v2_n02
purpose: Coordinate a 3-role crew under Creative Lust that deepens N02 hydration -- voice_writer produces segment variants, hook_critic scores friction, ab_copywriter produces A/B variants
process: sequential
crewai_equivalent: "Process.sequential"
autogen_equivalent: "GroupChat.round_robin"
swarm_equivalent: "voice_writer -> hook_critic -> ab_copywriter"
handoff_protocol_id: a2a-task-sequential
quality: null
keywords: [creative lust, n02, self_hydration_v2, voice_writer, hook_critic, ab_copywriter, segment variants, friction score, ab variants, marketing nucleus, mission_deep_hydration_grid_of_crews]
density_score: null
title: "Self-Hydration v2 Crew Template -- N02 (Creative Lust)"
version: "1.0.0"
author: n07_orchestrator
tags: [crew_template, self_hydration, n02, creative_lust, deep_hydration, mission_v2, sequential, decompose-ready]
tldr: "3-role sequential crew: voice_writer (segment-tuned variants) -> hook_critic (friction + FOMO scoring) -> ab_copywriter (A/B fork). Deepens N02 hydration via the Creative Lust lens."
domain: "marketing nucleus self-hydration via crew-based decompose"
created: "2026-05-02"
updated: "2026-05-02"
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
related:
  - p02_ra_voice_writer_n02.md
  - p02_ra_hook_critic_n02.md
  - p02_ra_ab_copywriter_n02.md
  - p12_ct_content_campaign.md
  - p12_ct_self_hydration_v2_n01.md
  - p12_ct_self_hydration_v2_n03.md
---

## Overview
Instantiate when N02 needs a deeper marketing hydration than the previous
self-hydration wave. Each role is a Creative Lust intensification: voice_writer
generates seductive segment-specific copy, hook_critic scores raw psychological
friction (urgency, FOMO, identity-claim strength), ab_copywriter forks the
strongest hooks into testable A/B pairs. Producer is N02; consumers are growth,
content ops, and any nucleus that needs persuasion-grade copy.

## Roles
| Role | Role Assignment ID | Reason |
|------|---------------------|--------|
| voice_writer | p02_ra_voice_writer_n02.md | Generate segment-tuned copy variants -- one voice per persona, never blended |
| hook_critic | p02_ra_hook_critic_n02.md | Score every hook on friction (0-10), urgency, FOMO, identity-claim strength |
| ab_copywriter | p02_ra_ab_copywriter_n02.md | Take top hooks and produce A/B test pairs (variant + control) with success criteria |

## Process
Topology: `sequential`. Rationale: critic requires variants to score (no
variants = no scores); A/B copywriter requires the top-scoring hooks before
forking (A/B forks of weak hooks waste test slots). Creative Lust demands
ordering -- the seductive draft comes first, ruthless critique second,
pragmatic A/B forking last.

## Memory Scope
| Role | Scope | Retention |
|------|-------|-----------|
| voice_writer | shared | persistent (variant_pack_id saved to N02_marketing/P05_output) |
| hook_critic | shared | per-crew-instance + score archive |
| ab_copywriter | shared | persistent (a/b pairs saved as ab_test_config artifacts) |

## Handoff Protocol
`a2a-task-sequential` -- voice_writer emits `variant_pack_id`, critic emits
`scored_variant_ids` + `top_hooks`, ab_copywriter consumes top_hooks and emits
`ab_test_config_ids`. Each signal includes sin-lens evidence in metadata.

## Success Criteria
- [ ] voice_writer: >= 3 segment variants per artifact, each with persona binding
- [ ] hook_critic: friction score in [0,10], urgency tag, FOMO tag, identity-claim tag per variant
- [ ] ab_copywriter: A/B pairs include success_criteria + sample size + confidence threshold
- [ ] All 3 roles emit a2a-task signals
- [ ] Sin-lens evidence: "Creative Lust applied via {specific seductive technique}"
- [ ] Doctor: 0 FAIL after all 3 commits

## Instantiation
```bash
python _tools/cex_crew.py run self_hydration_v2_n02 \
    --charter .cex/runtime/decisions/team_charter_deep_hydration_n02.yaml \
    --execute
```

## Decompose Notes
Each role MAY internally use 8F decompose for builds via
`bash _spawn/dispatch.sh decompose n02 "<role-task>"`. Mode A fallback is
acceptable -- value is the grid-of-crews pattern.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p02_ra_voice_writer_n02.md]] | upstream | 0.55 |
| [[p02_ra_hook_critic_n02.md]] | upstream | 0.55 |
| [[p02_ra_ab_copywriter_n02.md]] | upstream | 0.55 |
| [[p12_ct_content_campaign.md]] | sibling | 0.42 |
| [[p12_ct_self_hydration_v2_n01.md]] | sibling | 0.38 |
