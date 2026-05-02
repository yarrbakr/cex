---
id: p12_ct_self_hydration_v2_n03.md
kind: crew_template
8f: F2_become
pillar: P12
nucleus: N03
llm_function: CALL
crew_name: self_hydration_v2_n03
purpose: Coordinate a 3-role crew under Inventive Pride that deepens N03 hydration -- type_refactor enforces frozen+slots, pattern_extractor surfaces reusables, doc_optimizer raises example density
process: sequential
crewai_equivalent: "Process.sequential"
autogen_equivalent: "GroupChat.round_robin"
swarm_equivalent: "type_refactor -> pattern_extractor -> doc_optimizer"
handoff_protocol_id: a2a-task-sequential
quality: null
keywords: [inventive pride, n03, self_hydration_v2, type_refactor, pattern_extractor, doc_optimizer, frozen+slots, immutable types, reusable patterns, docstring density, engineering nucleus, mission_deep_hydration_grid_of_crews]
density_score: null
title: "Self-Hydration v2 Crew Template -- N03 (Inventive Pride)"
version: "1.0.0"
author: n07_orchestrator
tags: [crew_template, self_hydration, n03, inventive_pride, deep_hydration, mission_v2, sequential, decompose-ready]
tldr: "3-role sequential crew: type_refactor (frozen+slots) -> pattern_extractor (reusable patterns surfaced) -> doc_optimizer (docstring density raise). Deepens N03 hydration via the Inventive Pride lens."
domain: "engineering nucleus self-hydration via crew-based decompose"
created: "2026-05-02"
updated: "2026-05-02"
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
related:
  - p02_ra_type_refactor_n03.md
  - p02_ra_pattern_extractor_n03.md
  - p02_ra_doc_optimizer_n03.md
  - p12_ct_artifact_factory.md
  - p12_ct_builder_factory.md
  - p12_ct_self_hydration_v2_n01.md
  - p12_ct_self_hydration_v2_n02.md
---

## Overview
Instantiate when N03 needs a deeper engineering pass than the previous
hydration wave. Each role is an Inventive Pride lens: type_refactor enforces
maximum strictness (frozen=true, slots=true, kw_only=true), pattern_extractor
surfaces reusable abstractions across N03 artifacts, doc_optimizer raises
docstring density and example coverage. Producer is N03; consumers are any
nucleus that depends on N03 type contracts or builder patterns.

## Roles
| Role | Role Assignment ID | Reason |
|------|---------------------|--------|
| type_refactor | p02_ra_type_refactor_n03.md | Convert types to maximum strictness -- frozen + slots + kw_only -- and validate all callers compile |
| pattern_extractor | p02_ra_pattern_extractor_n03.md | Find duplicated logic across N03 artifacts, lift into reusable patterns + document |
| doc_optimizer | p02_ra_doc_optimizer_n03.md | Raise docstring density -- every public function gets >= 1 example, >= 1 edge case, >= 1 invariant |

## Process
Topology: `sequential`. Rationale: pattern_extractor needs already-strict
types to detect TRUE duplication (loose types hide dup); doc_optimizer needs
the final pattern names to write accurate docstrings. Inventive Pride demands
this order -- the proud builder fixes types first, then sees the reusables
clearly, then documents with precision.

## Memory Scope
| Role | Scope | Retention |
|------|-------|-----------|
| type_refactor | shared | persistent (type changes committed) |
| pattern_extractor | shared | persistent (pattern artifacts saved to N03_engineering/P08_architecture) |
| doc_optimizer | shared | per-crew-instance |

## Handoff Protocol
`a2a-task-sequential` -- type_refactor emits `refactored_paths` + diff
summary; pattern_extractor reads refactored types, emits `pattern_artifact_ids`;
doc_optimizer reads patterns + types, emits `docstring_diff`. Each signal
includes Inventive Pride evidence (which strictness flag, which pattern, which
example added).

## Success Criteria
- [ ] type_refactor: every modified type has frozen=true + slots=true; mypy --strict passes
- [ ] pattern_extractor: >= 2 patterns surfaced; each with usage_count >= 3 across N03
- [ ] doc_optimizer: avg docstring density >= 0.9; every public function has worked example
- [ ] All 3 roles emit a2a-task signals
- [ ] Sin-lens evidence: "Inventive Pride applied via {specific strictness or precision}"
- [ ] Doctor: 0 FAIL after all 3 commits

## Instantiation
```bash
python _tools/cex_crew.py run self_hydration_v2_n03 \
    --charter .cex/runtime/decisions/team_charter_deep_hydration_n03.yaml \
    --execute
```

## Decompose Notes
type_refactor benefits from decompose Stage 1 Opus reasoning (whole-program
type analysis); doc_optimizer can use Stage 2 Haiku for generation. Mode A
fallback acceptable.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p02_ra_type_refactor_n03.md]] | upstream | 0.55 |
| [[p02_ra_pattern_extractor_n03.md]] | upstream | 0.55 |
| [[p02_ra_doc_optimizer_n03.md]] | upstream | 0.55 |
| [[p12_ct_artifact_factory.md]] | sibling | 0.42 |
| [[p12_ct_builder_factory.md]] | sibling | 0.42 |
