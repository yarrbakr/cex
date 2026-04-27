---
id: risk_catalog
kind: threat_model
pillar: P11
title: "CEX Risk Catalog -- 8 Risk Categories Mapped to Mitigating Kinds"
version: 1.0.0
created: 2026-04-27
quality: null
density_score: 0.90
tags: [risk, threat_model, governance, oss]
related:
  - threat-model-builder
  - safety-policy-builder
  - guardrail-builder
---

## Risk Catalog

| Risk | Trigger | Mitigation in CEX | Owning kind |
|------|---------|-------------------|-------------|
| Hallucination | LLM invents file paths, APIs, citations | F7c COUNCIL (cross-provider validation), wikilink lint | consultation via [[crew_template]] + [[llm_judge]] |
| Sensitive data leakage | API key, PII, secret in artifact | [[content_filter]], [[audit_log]], sanitize hook | content_filter |
| External dependency failure | MCP server down, API quota hit | [[fallback_chain]] in nucleus_models.yaml | fallback_chain |
| Wrong decision | Sycophantic high score on bad artifact | Cross-provider council (F7c GOVERN sub-step) | [[crew_template]] (process: consensus) |
| Excessive cost | Council triggers on every artifact | Opt-in semantics (frontmatter `requires_council: true` OR `--council` flag), N=3 default | [[cost_budget]], [[rate_limit_config]] |
| Dangerous automation | N07 dispatches without GDP | [[guided-decisions]] rule + decision_manifest.yaml | [[constitutional_rule]] |
| Permission failure | Nucleus accesses unauthorized resource | [[rbac_policy]] + per-nucleus permissions JSON | rbac_policy |
| Traceability loss | No audit trail on artifact lifecycle | Frontmatter (author, version, quality, created), [[audit_log]] kind | audit_log + [[lineage_record]] |

## Mitigation Coverage

Each risk maps to at least one existing CEX kind. No new kinds required.
F7c COUNCIL (cross-provider consensus) addresses the two highest-impact
risks (hallucination, wrong decision) by distributing scoring across
multiple LLM providers -- a single sycophantic provider cannot dominate.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[threat-model-builder]] | upstream | 0.55 |
| [[safety-policy-builder]] | related | 0.45 |
| [[guardrail-builder]] | related | 0.40 |
| [[p12_ct_cross_provider_council]] | related | 0.50 |
| [[rule_raci_matrix]] | sibling | 0.45 |
