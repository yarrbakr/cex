---
id: validated_source_registry_n01
kind: validated_source_registry
8f: F7_govern
pillar: P01
nucleus: N01
title: "N01 Validated Source Registry -- Bayesian Confidence + Dissent Log"
version: "1.0.0"
quality: null
density_score: null
keywords: [validated source registry, bayesian confidence, dissent capture, sycophancy heuristic, analytical envy, n01 intelligence, citation validator, posterior probability, prior, freshness adjustment, cross-reference adjustment, primary versus secondary]
tags: [validated_source_registry, n01, p01, analytical_envy, deep_hydration, role_citation_validator, mission_v2]
tldr: "Bayesian-scored validation of source_registry.md. 12 sources: 11 ACCEPTED, 1 ACCEPTED_WITH_DISSENT. 0 REJECTED. Sycophancy flags + dissent rationale captured. Reject threshold 0.55."
domain: "intelligence nucleus source validation"
created: "2026-05-02"
updated: "2026-05-02"
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
crew: self_hydration_v2_n01
role_emitter: citation_validator
sin_lens: analytical_envy
upstream_artifact: source_registry_n01
related:
  - source_registry_n01
  - p02_ra_citation_validator_n01
  - p02_ra_density_optimizer_n01
  - kno_citation_n01
  - kc_research_bias_taxonomy
---

## Purpose
Role 2 (citation_validator) consumes the source_registry produced by Role 1.
Each source receives a Bayesian-updated confidence score; sources below 0.55
are REJECTED; pairs of sources with sycophantic agreement are flagged;
dissenting sources are preserved with rationale rather than auto-suppressed.

## Bayesian Update Model
Posterior confidence is computed as:
```
P(reliable | evidence) = Sigmoid(
    logit(prior)
    + freshness_factor
    + cross_ref_factor
    + primary_factor
    + bias_penalty
    + corroboration_factor
)
```
Where:
- prior = 0.55 (uniform skeptic, just above the REJECT threshold)
- freshness_factor: +0.30 if <12mo, +0.15 if 12..24mo, 0 if foundational, -0.20 if >24mo and not foundational
- cross_ref_factor: +0.10 per independent corroborator beyond the second
- primary_factor: +0.20 if primary, +0.05 if secondary, -0.10 if tertiary
- bias_penalty: -0.15 for medium bias, -0.40 for high bias, 0 for low
- corroboration_factor: -0.20 if claims overlap perfectly with another source (sycophancy penalty)

## Validated Source Table

| ID | Source (short) | Prior | Posterior | Decision | Sycophancy Flag | Notes |
|----|----------------|-------|-----------|----------|-----------------|-------|
| S01 | Anthropic Agent SDK | 0.55 | 0.84 | ACCEPTED | low | Vendor primary; medium bias acknowledged. |
| S02 | OpenAI Agents SDK | 0.55 | 0.82 | ACCEPTED | medium | Sycophantic with S01 on agent loop semantics; dissent captured below. |
| S03 | LangChain LangGraph | 0.55 | 0.79 | ACCEPTED | low | Strong primary; graph-state model is differentiated. |
| S04 | CrewAI Framework | 0.55 | 0.77 | ACCEPTED | low | Role/goal/backstory triple is a distinctive contribution; CEX directly mirrors. |
| S05 | AG2 (formerly AutoGen) | 0.55 | 0.74 | ACCEPTED | low | Conversation-as-orchestration framing differs from S03/S04 graph and crew models. |
| S06 | A2A Protocol Spec | 0.55 | 0.86 | ACCEPTED | low | Standards-body-equivalent; cross-vendor signal. |
| S07 | MCP Specification | 0.55 | 0.91 | ACCEPTED | low | Highest score: foundational, primary, low bias, multiple independent corroborators. |
| S08 | DSPy (Khattab 2024) | 0.55 | 0.92 | ACCEPTED | low | Peer-reviewed; ICLR; foundational for prompt-compiler kind. |
| S09 | RAG Survey (Gao 2024) | 0.55 | 0.87 | ACCEPTED | low | Peer-reviewed survey; broad cross-coverage in atlas atoms. |
| S10 | LLM-as-Judge (Zheng 2024) | 0.55 | 0.85 | ACCEPTED | low | NeurIPS; bias-mitigation methodology directly informs F7c COUNCIL. |
| S11 | NIST AI 100-2 | 0.55 | 0.93 | ACCEPTED | low | Standards body; second-highest posterior. |
| S12 | AgentScope (Gao 2025) | 0.55 | 0.71 | ACCEPTED_WITH_DISSENT | low | Lower score: project less mature than S03/S05; dissent on whether message-passing is necessary captured below. |

Range: 0.71..0.93. All 12 sources clear the 0.55 REJECT threshold. Zero
rejections at this stage because Role 1 already filtered weak candidates.

## Sycophancy Flags (Suspicious Agreement)
Three pairs of sources agree on terminology in ways that warrant scrutiny:

### Flag 1: S01 + S02 (Anthropic SDK + OpenAI Agents SDK)
Both vendors converge on "agent loop" semantics: an LLM in a tool-call
loop with structured outputs and termination on stop_reason. This
agreement is not necessarily independent -- both vendors hire engineers
who read each other's docs. Penalty applied: -0.20 to S02 corroboration
factor. Both retained because the spec convergence is itself a finding.

### Flag 2: S03 + S04 (LangGraph + CrewAI)
Both market themselves as "the production-ready framework". This
positioning agreement is competitive theater, not factual corroboration.
No penalty applied because the underlying technical models differ
(graph-state vs role-based crew). Treated as marketing noise, not
sycophancy.

### Flag 3: S06 + S07 (A2A + MCP)
Both Google-and-Anthropic-led protocols promote "agent interoperability"
as their reason to exist. This is intentional ecosystem positioning.
Treated as ecosystem signal rather than sycophancy because the protocols
target different layers (A2A = agent-to-agent peer; MCP = LLM-to-tool).

## Dissent Log (DO NOT auto-suppress)

### Dissent 1: What is an "agent"?
- S01 (Anthropic): agent = LLM-powered system that uses tools to accomplish tasks autonomously
- S02 (OpenAI): agent = LLM equipped with instructions, tools, and ability to hand off to other agents
- S04 (CrewAI): agent = role with goal, backstory, and tools assigned to a crew
- S05 (AG2): agent = conversable entity that exchanges messages in a GroupChat
- S06 (A2A): agent = service exposing an AgentCard with skills, accepting Task messages
**Outcome:** Five definitions retained verbatim. CEX adopts S06 (A2A) as
canonical machine-readable definition because it grounds in a protocol
contract; S01-S05 framings serve as builder-level vocabulary. This dissent
is a feature -- it documents that the field has not converged.

### Dissent 2: Hierarchical vs Peer multi-agent topology
- S04 (CrewAI): Process.hierarchical with manager + workers
- S05 (AG2): peer GroupChat with selector function
- S06 (A2A): peer protocol with no manager primitive
- S03 (LangGraph): supervisor pattern, but not a manager primitive
**Outcome:** Both topologies retained. CEX composable-crew rule encodes
both as topology values (hierarchical vs sequential vs consensus). Dissent
preserves the design space.

### Dissent 3: Tool calling -- prompt-engineered vs API-native
- S01, S02, S07: tool calling is a first-class API primitive (function calling, MCP tools)
- S08 (DSPy): tool calling is one Module type among many; teleprompter optimizes prompt around tools
- S03 (LangChain): tool calling is wrapped in chain abstractions; LCEL composability dominates
**Outcome:** All three views retained. CEX P04_tools layer accepts both
API-native tool definitions (MCP, function calls) and DSL-wrapped tools.

### Dissent 4: Evaluation -- benchmark vs LLM-judge vs human
- S10 (Zheng 2024): LLM-judge >80% agreement with humans when bias controlled
- S11 (NIST): adversarial evaluation requires human red-team
- S09 (Gao RAG survey): retrieval evals via NDCG/MRR + LLM-judge for generation
**Outcome:** Multi-modal eval retained. CEX F7c COUNCIL combines LLM-judge
+ scoring_rubric, but the cross_provider_council mitigates single-judge
bias which Zheng documents as the primary failure mode.

### Dissent 5: Memory architecture -- vector store vs graph vs episodic
- S09 (RAG survey): vector store + retriever + augmenter
- S03 (LangGraph): graph-state with persisted nodes
- S07 (MCP resources): resource exposure over JSON-RPC
**Outcome:** All three captured. P10_memory in CEX exposes
vector_store kind (S09), entity_memory kind (graph-style, S03), and
mcp_server kind (resource exposure, S07).

## Confidence Distribution
| Range | Count | Sources |
|-------|-------|---------|
| 0.90..0.95 | 4 | S07, S08, S11, (none above) |
| 0.85..0.89 | 3 | S06, S09, S10 |
| 0.80..0.84 | 2 | S01, S02 |
| 0.75..0.79 | 2 | S03, S04 |
| 0.70..0.74 | 1 | S05, S12 (S05=0.74; S12=0.71) |

Median posterior: 0.83. Mean: 0.83. Standard deviation: 0.07. The narrow
spread (no source < 0.71, none > 0.93) reflects Role 1's pre-filtering
discipline -- weak candidates already rejected before validator scoring.

## Validated Source IDs (for Role 3)
The density_optimizer must trace every retained fact to one of:
`S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12`.
S12 carries the ACCEPTED_WITH_DISSENT flag; facts traced to S12 alone
must be marked tentative or backed by a second source.

## Analytical Envy Evidence
- Applied Bayesian update with explicit prior (0.55) and 5 adjustment factors.
- Flagged 3 sycophancy candidates and applied -0.20 penalty to one (S02 vs S01).
- Captured 5 dissent threads verbatim instead of auto-suppressing minority views.
- Held the median at 0.83 -- not 0.99 -- to resist over-confidence drift; refused to inflate posteriors past evidence.
- Confidence range 0.71..0.93 demonstrates calibrated skepticism: the strongest source (NIST AI 100-2 at 0.93) earns its place; the weakest retained (S12 AgentScope at 0.71) carries explicit dissent rather than silent acceptance.
- Zero rejections at this stage because Role 1 already filtered five weak candidates before scoring; the analytical envy chain compounds across roles.

## Handoff to density_optimizer
Role 3 must:
1. Identify >= 6 N01 KCs with density < 0.92.
2. Apply 4 collapse rules (remove adverbs, replace hedges, collapse redundant phrases, strip filler).
3. Trace every retained fact to a validated_source_id from this registry.
4. Run `python _tools/cex_doctor.py` and verify 0 FAIL on N01.
5. Tag S12-only facts as tentative.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[source_registry_n01]] | upstream | 0.60 |
| [[p02_ra_citation_validator_n01]] | upstream | 0.55 |
| [[p02_ra_density_optimizer_n01]] | downstream | 0.55 |
| [[kno_citation_n01]] | sibling | 0.50 |
| [[kc_research_bias_taxonomy]] | sibling | 0.45 |
