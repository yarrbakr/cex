---
id: cross_ref_quality_audit_20260426
kind: knowledge_card
pillar: P01
title: "Cross-Reference Quality Audit"
version: "1.0.0"
quality: null
created: "2026-04-26"
tags: [audit, cross-reference, quality, builder]
tldr: "Classification of 27,123 builder ISO cross-references: 56.5% intra, 33.4% cross-builder, 10.1% external"
domain: "knowledge-graph"
density_score: 0.90
related:
  - bld_architecture_kind
  - kind-builder
  - bld_collaboration_builder
  - bld_config_kind
  - bld_knowledge_card_kind
---

# Cross-Reference Quality Audit -- 2026-04-26

## Scope

3,646 builder ISOs across 303 builders. Every `related:` entry classified.

## Summary

| Metric | Value |
|--------|-------|
| Total refs | 27,123 |
| Intra-builder | 15,333 (56.5%) |
| Cross-builder | 9,048 (33.4%) |
| External | 2,735 (10.1%) |
| Unresolvable `bld_` | 7 (0.03%) |
| ISOs with refs | 3,646 (100%) |
| Avg refs per ISO | 7.44 |
| ISOs with 0 cross-builder refs | 2,125 (58.3%) |

## Cross-Builder Refs by ISO Type

| ISO Type | Total Resolved | Intra | Cross | Cross % |
|----------|---------------|-------|-------|---------|
| schema | 2,914 | 86 | 2,828 | **97%** |
| tools | 2,426 | 209 | 2,217 | **91%** |
| config | 2,279 | 422 | 1,857 | **81%** |
| architecture | 2,053 | 726 | 1,327 | **65%** |
| orchestration | 1,737 | 1,511 | 226 | 13% |
| memory | 1,614 | 1,440 | 174 | 11% |
| output | 1,574 | 1,432 | 142 | 9% |
| knowledge | 1,161 | 1,046 | 115 | 10% |
| feedback | 2,997 | 2,942 | 55 | 2% |
| model | 1,564 | 1,531 | 33 | 2% |
| prompt | 2,037 | 2,007 | 30 | 1% |
| eval | 1,901 | 1,885 | 16 | 1% |

Schema/tools/config are cross-connected (81-97%). Prompt/eval/feedback/model are intra-only (97-99%). Correct: schemas define interfaces other builders consume; prompts are builder-specific.

## Reciprocity

9,048 directed cross-builder edges. 931 bidirectional pairs (20.6% reciprocity). 79.4% one-way -- expected for hierarchical refs (schema->config), may indicate gaps for peer refs (agent<->workflow).

## Top 10 Cross-Connected Builders

| Builder | Cross Refs | Primary ISO Types |
|---------|-----------|-------------------|
| event-schema-builder | 63 | schema, tools, config |
| _builder-builder | 58 | schema, architecture |
| terminal-backend-builder | 48 | config, tools |
| context-map-builder | 47 | architecture, schema |
| rbac-policy-builder | 46 | schema, config |
| reranker-config-builder | 45 | config, tools |
| churn-prevention-playbook-builder | 44 | tools, config |
| graph-rag-config-builder | 44 | schema, config |
| app-directory-entry-builder | 43 | schema, tools |
| circuit-breaker-builder | 43 | schema, config |

## Top 10 Cross-Builder Pairs (Strongest Links)

| Source Builder | Target Builder | Refs |
|---------------|---------------|------|
| _builder-builder | kind-builder | 15 |
| state-machine-builder | lifecycle-rule-builder | 13 |
| terminal-backend-builder | session-backend-builder | 13 |
| state-machine-builder | runtime-state-builder | 9 |
| circuit-breaker-builder | runtime-rule-builder | 8 |
| model-card-builder | model-provider-builder | 8 |
| saga-builder | workflow-builder | 8 |
| constitutional-rule-builder | guardrail-builder | 7 |
| kind-builder | _builder-builder | 7 |
| process-manager-builder | kind-builder | 7 |

## External Refs (2,735 total)

73% point to builder directories (navigational), 17% to knowledge cards, 10% other. All valid.

## 7 Phantom Residue

All 7 reference nonexistent `bld_norms` (in: canary-config, context-file, deployment-manifest, lineage-record, revision-loop-policy, saga, slo-definition builders). **Action**: strip.

## Intra-Only Candidates for Cross-Builder Wiring

2,125 ISOs have zero cross-builder refs. Most are prompt/eval/feedback (correct). Top 10 large intra-only ISOs that should gain cross-builder refs:

| ISO | KB | Builder | Suggested Cross Refs |
|-----|----|---------|---------------------|
| bld_prompt_workflow_primitive | 8.7 | workflow-primitive | saga, state-machine |
| bld_prompt_reasoning_trace | 8.3 | reasoning-trace | chain-of-thought, eval-dataset |
| bld_prompt_conformity_assessment | 7.9 | conformity-assessment | compliance-framework, audit-trail |
| bld_prompt_toolkit | 7.7 | toolkit | mcp-server, api-client |
| bld_prompt_optimizer | 7.6 | optimizer | benchmark, scoring-rubric |
| bld_prompt_context_file | 7.4 | context-file | system-prompt, agents-md |
| bld_prompt_validation_schema | 7.4 | validation-schema | input-schema, type-def |
| bld_prompt_lens | 7.3 | lens | personality, guardrail |
| bld_prompt_invariant | 7.3 | invariant | constraint-spec, quality-gate |
| bld_prompt_learning_record | 7.3 | learning-record | entity-memory, knowledge-index |

## Conclusions

1. **Graph healthy.** 33.4% cross-builder rate is strong. Schema/tools/config carry cross-connections correctly.
2. **Prompt/eval/feedback correctly intra-only** -- builder-specific by design.
3. **7 phantom `bld_norms` refs** -- strip (trivial).
4. **20.6% reciprocity** -- acceptable for directional graph. Peer wiring optional.
5. **10 intra-only ISOs** above are candidates for cross-builder enrichment.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_architecture_kind]] | downstream | 0.30 |
| [[kind-builder]] | downstream | 0.22 |
| [[bld_collaboration_builder]] | downstream | 0.21 |
| [[bld_config_kind]] | downstream | 0.21 |
| [[bld_knowledge_card_kind]] | sibling | 0.20 |
