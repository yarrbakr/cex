---
id: p12_ct_self_hydration_v2_n06.md
kind: crew_template
8f: F2_become
pillar: P12
nucleus: N06
llm_function: CALL
crew_name: self_hydration_v2_n06
purpose: Coordinate a 3-role crew under Strategic Greed that deepens N06 hydration -- pricing_calculator computes tiers, roi_modeler models payback + LTV, churn_trigger_designer designs intervention signals
process: sequential
crewai_equivalent: "Process.sequential"
autogen_equivalent: "GroupChat.round_robin"
swarm_equivalent: "pricing_calculator -> roi_modeler -> churn_trigger_designer"
handoff_protocol_id: a2a-task-sequential
quality: null
keywords: [strategic greed, n06, self_hydration_v2, pricing_calculator, roi_modeler, churn_trigger_designer, pricing tiers, ltv payback, churn signals, commercial nucleus, mission_deep_hydration_grid_of_crews]
density_score: null
title: "Self-Hydration v2 Crew Template -- N06 (Strategic Greed)"
version: "1.0.0"
author: n07_orchestrator
tags: [crew_template, self_hydration, n06, strategic_greed, deep_hydration, mission_v2, sequential, decompose-ready]
tldr: "3-role sequential crew: pricing_calculator (anchor + tier math) -> roi_modeler (payback + LTV) -> churn_trigger_designer (intervention signals). Deepens N06 hydration via the Strategic Greed lens."
domain: "commercial nucleus self-hydration via crew-based decompose"
created: "2026-05-02"
updated: "2026-05-02"
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
related:
  - p02_ra_pricing_calculator_n06.md
  - p02_ra_roi_modeler_n06.md
  - p02_ra_churn_trigger_designer_n06.md
  - p12_ct_pricing_workshop.md
  - p12_ct_subscription_design.md
  - p12_ct_self_hydration_v2_n02.md
---

## Overview
Instantiate when N06 needs a deeper commercial pass than the previous wave.
Each role is a Strategic Greed intensification: pricing_calculator computes
maximum-extraction tiers (anchor, decoy, premium), roi_modeler proves payback
periods + LTV with concrete formulas, churn_trigger_designer wires the signals
that catch revenue leaks before they happen. Producer is N06; consumers are
sales, growth, and any nucleus that depends on commercial intent.

## Roles
| Role | Role Assignment ID | Reason |
|------|---------------------|--------|
| pricing_calculator | p02_ra_pricing_calculator_n06.md | Compute pricing tier math -- anchor, decoy, premium -- with explicit psychological framing |
| roi_modeler | p02_ra_roi_modeler_n06.md | Model ROI per tier -- payback months, LTV, gross margin -- with formulas readable by non-finance |
| churn_trigger_designer | p02_ra_churn_trigger_designer_n06.md | Design churn signals (engagement drop, payment fail, support spike) and intervention playbooks |

## Process
Topology: `sequential`. Rationale: roi_modeler needs the actual tier prices
to compute payback (no prices = no math); churn_trigger_designer needs LTV
to size the intervention budget (knowing what a saved customer is worth tunes
the trigger thresholds). Strategic Greed demands tiering first, proving the
math second, defending revenue last.

## Memory Scope
| Role | Scope | Retention |
|------|-------|-----------|
| pricing_calculator | shared | persistent (pricing artifacts saved to N06_commercial/P11_feedback) |
| roi_modeler | shared | persistent (ROI calculator artifacts) |
| churn_trigger_designer | shared | persistent (churn_prevention_playbook artifacts) |

## Handoff Protocol
`a2a-task-sequential` -- pricing_calculator emits `pricing_artifact_ids`,
roi_modeler emits `roi_calculator_ids` referencing pricing, churn_trigger_designer
emits `churn_signal_ids` + `intervention_playbook_ids`. Each signal includes
Strategic Greed evidence (price anchor delta, payback months, intervention ROI).

## Success Criteria
- [ ] pricing_calculator: >= 3 tiers with anchor+decoy+premium structure; explicit framing
- [ ] roi_modeler: payback formula + LTV formula + gross margin per tier
- [ ] churn_trigger_designer: >= 3 signals + matched intervention per signal + ROI per intervention
- [ ] All 3 roles emit a2a-task signals
- [ ] Sin-lens evidence: "Strategic Greed applied via {specific extraction lever}"
- [ ] Doctor: 0 FAIL after all 3 commits

## Instantiation
```bash
python _tools/cex_crew.py run self_hydration_v2_n06 \
    --charter .cex/runtime/decisions/team_charter_deep_hydration_n06.yaml \
    --execute
```

## Decompose Notes
pricing_calculator and roi_modeler benefit from Stage 1 Opus reasoning
(judgment-heavy). churn_trigger_designer fits Stage 2 Haiku for signal
template generation. Mode A fallback acceptable.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p02_ra_pricing_calculator_n06.md]] | upstream | 0.55 |
| [[p02_ra_roi_modeler_n06.md]] | upstream | 0.55 |
| [[p02_ra_churn_trigger_designer_n06.md]] | upstream | 0.55 |
| [[p12_ct_pricing_workshop.md]] | sibling | 0.42 |
| [[p12_ct_subscription_design.md]] | sibling | 0.42 |
