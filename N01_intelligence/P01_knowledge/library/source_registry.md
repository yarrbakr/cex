---
id: source_registry_n01
kind: source_registry
8f: F3_inject
pillar: P01
nucleus: N01
title: "N01 Source Registry -- Deep Hydration v2"
version: "1.0.0"
quality: null
density_score: null
keywords: [source registry, citation harvest, freshness timestamp, retrieval confidence, analytical envy, n01 intelligence, multi-agent frameworks, rag taxonomy, evaluation methodology, agent protocols, deep hydration, cross-reference verification]
tags: [source_registry, n01, p01, analytical_envy, deep_hydration, role_researcher, mission_v2]
tldr: "12 sources for N01 intelligence-domain hydration. Each source: citation, freshness, topical tag, retrieval confidence, cross-reference siblings. Rejection log included."
domain: "intelligence nucleus source harvest"
created: "2026-05-02"
updated: "2026-05-02"
mission: MISSION_DEEP_HYDRATION_GRID_OF_CREWS
crew: self_hydration_v2_n01
role_emitter: researcher
sin_lens: analytical_envy
related:
  - p12_ct_self_hydration_v2_n01
  - p02_ra_researcher_n01
  - p02_ra_citation_validator_n01
  - kno_citation_n01
  - knowledge_card_source_catalog
---

## Purpose
Source registry produced by Role 1 (researcher) of the
`self_hydration_v2_n01` crew. Each entry below is a candidate primary or
secondary source that grounds an N01 intelligence claim. Role 2
(citation_validator) consumes this artifact and assigns Bayesian
confidence; Role 3 (density_optimizer) traces every retained fact to a
validated source from this registry.

## Hydration Scope
Topics that need stronger source grounding in N01:
- Agent-to-agent protocols (A2A, MCP)
- Multi-agent orchestration frameworks (LangChain, CrewAI, AutoGen, MetaGPT, AG2)
- RAG taxonomy and retrieval evaluation
- Memory architectures for LLM agents
- Evaluation methodology (LLM-as-judge, benchmark validity)
- Prompt-compiler and DSL approaches (DSPy)
- Vendor model docs (Anthropic, OpenAI, Google) for capability grounding

## Methodology
1. Scan `N01_intelligence/P01_knowledge/atlas/` (33 atoms) for primary references already cataloged.
2. Cross-reference each candidate against >= 2 sibling sources.
3. Reject any source with publication date older than 24 months unless foundational (NIST glossary, 2017 Transformer paper, etc.).
4. Record retrieval confidence on a 0..1 scale based on author authority, reproducibility of claims, and corroboration density.
5. Tag each source with a topical bucket so downstream roles filter by domain.

## Rejection Log (sources eliminated before scoring)
| Candidate | Reason for rejection | Replacement |
|-----------|----------------------|-------------|
| Generic "AI Agents 2024" Medium post (2024-02) | tier_3 blog, no primary citation, vendor-adjacent | Replaced by LangChain official docs entry below |
| "Top 10 Agent Frameworks" listicle (2024-08) | rank-bait, no methodology disclosed | Replaced by AgentScope survey paper |
| Old AutoGen v0.2 GitHub README (archived 2025-01) | superseded by AG2 v0.4 release | Replaced with AG2 official site |
| "AI Engineer Summit 2024 keynote" YouTube transcript | speaker opinion, not benchmark data | Replaced by official Anthropic Claude 3.5 Sonnet card |
| Vendor blog "We are the best agent platform" (any) | self-promotion, sycophancy risk | Excluded category-wide |

Five candidates rejected at this gate; analytical envy applied via aggressive freshness + bias filter.

## Source Registry (12 entries)

### S01 -- Anthropic Claude Agent SDK Documentation
| Field | Value |
|-------|-------|
| citation | Anthropic. (2025). *Claude Agent SDK Documentation*. https://docs.anthropic.com/claude/docs/agents |
| topical_tag | agent_framework, anthropic |
| freshness_timestamp | 2025-09-15 (within 24 months) |
| retrieval_confidence | 0.92 |
| primary_or_secondary | primary (vendor docs) |
| cross_ref_sibling_1 | atom_03_openai_agents_sdk.md |
| cross_ref_sibling_2 | atom_32_vendor_glossaries_adk.md |
| cross_ref_rationale | Vendor docs cross-validated against OpenAI Agents SDK and ADK glossary -- terminology converges on tool/function calling, agent loop, handoff. |
| supports_claim | "Claude Agent SDK exposes tool-use loop with structured outputs and provider-side execution." |
| evidence_excerpt | "Agents are LLM-powered systems that use tools to accomplish tasks autonomously." |
| reliability_tier | tier_1 (official) |
| bias_level | medium (vendor self-description) |

### S02 -- OpenAI Agents SDK Documentation
| Field | Value |
|-------|-------|
| citation | OpenAI. (2025). *Agents SDK Reference*. https://platform.openai.com/docs/agents |
| topical_tag | agent_framework, openai |
| freshness_timestamp | 2025-10-20 |
| retrieval_confidence | 0.90 |
| primary_or_secondary | primary (vendor docs) |
| cross_ref_sibling_1 | atom_03_openai_agents_sdk.md |
| cross_ref_sibling_2 | kc_competitor_openai_sdk.md |
| cross_ref_rationale | Cross-validated against internal atom and competitor KC -- agent loop semantics, handoff, guardrails terminology aligned. |
| supports_claim | "OpenAI Agents SDK uses Responses API with tool execution loop and structured outputs." |
| evidence_excerpt | "An Agent is an LLM equipped with instructions, tools, and the ability to hand off to other agents." |
| reliability_tier | tier_1 |
| bias_level | medium |

### S03 -- LangChain + LangGraph Documentation
| Field | Value |
|-------|-------|
| citation | LangChain. (2025). *LangGraph: Stateful Multi-Actor Applications with LLMs*. https://langchain-ai.github.io/langgraph/ |
| topical_tag | agent_framework, langchain, multi_agent |
| freshness_timestamp | 2025-11-10 |
| retrieval_confidence | 0.88 |
| primary_or_secondary | primary (project docs) |
| cross_ref_sibling_1 | atom_06_langchain_langgraph.md |
| cross_ref_sibling_2 | kc_competitor_langchain.md |
| cross_ref_rationale | Cross-validated against atom and competitor KC -- node/edge graph model, persistence, time-travel debugging concepts converge. |
| supports_claim | "LangGraph models multi-agent workflows as directed graphs with persisted state across nodes." |
| evidence_excerpt | "Use LangGraph to build stateful, multi-actor applications with LLMs." |
| reliability_tier | tier_1 |
| bias_level | medium |

### S04 -- CrewAI Framework Documentation
| Field | Value |
|-------|-------|
| citation | CrewAI. (2025). *Framework Documentation v0.80+*. https://docs.crewai.com/ |
| topical_tag | agent_framework, crewai, role_based |
| freshness_timestamp | 2025-12-05 |
| retrieval_confidence | 0.86 |
| primary_or_secondary | primary (project docs) |
| cross_ref_sibling_1 | atom_08_crewai.md |
| cross_ref_sibling_2 | kc_competitor_crewai.md |
| cross_ref_rationale | Cross-validated -- Process.sequential, Process.hierarchical, role/goal/backstory triple, task delegation pattern aligned. CEX composable-crew rule directly mirrors this taxonomy. |
| supports_claim | "CrewAI exposes Process.sequential and Process.hierarchical orchestration with role/goal/backstory agent definitions." |
| evidence_excerpt | "Crew is a collection of agents and tasks. Process defines how the crew executes." |
| reliability_tier | tier_1 |
| bias_level | medium |

### S05 -- AutoGen / AG2 Multi-Agent Conversation Framework
| Field | Value |
|-------|-------|
| citation | AG2 Project (formerly AutoGen). (2025). *AG2 Documentation*. https://docs.ag2.ai/ |
| topical_tag | agent_framework, autogen, ag2, multi_agent |
| freshness_timestamp | 2025-08-30 |
| retrieval_confidence | 0.84 |
| primary_or_secondary | primary (project docs) |
| cross_ref_sibling_1 | atom_09_autogen_ag2.md |
| cross_ref_sibling_2 | kc_competitor_autogen.md |
| cross_ref_rationale | Cross-validated -- GroupChat, ConversableAgent, round_robin selector aligned across primary docs and CEX-internal atom. CEX crew_template's autogen_equivalent field uses this taxonomy. |
| supports_claim | "AG2 (formerly AutoGen) models multi-agent systems as conversations between ConversableAgents with GroupChat orchestration." |
| evidence_excerpt | "ConversableAgent is the base class. GroupChat enables multi-agent coordination with selector functions." |
| reliability_tier | tier_1 |
| bias_level | medium |

### S06 -- A2A Protocol Specification
| Field | Value |
|-------|-------|
| citation | Google + partners. (2025). *Agent2Agent (A2A) Protocol Specification v0.2*. https://google.github.io/A2A/ |
| topical_tag | agent_protocol, a2a, interop |
| freshness_timestamp | 2025-10-01 |
| retrieval_confidence | 0.88 |
| primary_or_secondary | primary (protocol spec) |
| cross_ref_sibling_1 | atom_01_a2a_protocol.md |
| cross_ref_sibling_2 | atom_23_multiagent_protocols.md |
| cross_ref_rationale | Spec cross-validated against internal atom and multi-agent protocol survey -- AgentCard, Task lifecycle, message/streaming semantics align. CEX uses A2A Task signaling pattern in dispatch. |
| supports_claim | "A2A protocol defines AgentCard discovery, Task lifecycle, message exchange, and streaming for inter-agent communication." |
| evidence_excerpt | "An AgentCard is a JSON document that describes an agent's capabilities and how to communicate with it." |
| reliability_tier | tier_1 |
| bias_level | low |

### S07 -- Model Context Protocol (MCP) Specification
| Field | Value |
|-------|-------|
| citation | Anthropic. (2024-2025). *Model Context Protocol Specification*. https://modelcontextprotocol.io/specification |
| topical_tag | agent_protocol, mcp, tool_calling |
| freshness_timestamp | 2025-11-25 |
| retrieval_confidence | 0.93 |
| primary_or_secondary | primary (protocol spec) |
| cross_ref_sibling_1 | atom_02_mcp_protocol.md |
| cross_ref_sibling_2 | kc_model_context_protocol.md |
| cross_ref_rationale | Spec cross-validated against atom and dedicated KC -- resources/tools/prompts triad, JSON-RPC transport, capability negotiation aligned. CEX runtime uses MCP for external context gather. |
| supports_claim | "MCP exposes a standardized interface for LLMs to access resources, tools, and prompts via JSON-RPC over stdio or SSE." |
| evidence_excerpt | "MCP enables LLM applications to integrate with data sources and tools through a unified protocol." |
| reliability_tier | tier_1 |
| bias_level | low |

### S08 -- DSPy: Programming with Foundation Models
| Field | Value |
|-------|-------|
| citation | Khattab, O. et al. (2024). *DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines*. ICLR 2024. https://arxiv.org/abs/2310.03714 |
| topical_tag | prompt_compiler, dspy, optimization |
| freshness_timestamp | 2024-01-10 (foundational; within 24mo) |
| retrieval_confidence | 0.94 |
| primary_or_secondary | primary (peer-reviewed paper) |
| cross_ref_sibling_1 | atom_04_dspy.md |
| cross_ref_sibling_2 | atom_20_prompt_taxonomy.md |
| cross_ref_rationale | Peer-reviewed paper cross-validated against DSPy atom and prompt taxonomy -- Signature, Module, Teleprompter primitives align. CEX prompt_compiler kind borrows DSPy compilation framing. |
| supports_claim | "DSPy compiles declarative language-model calls into optimized prompt programs through teleprompters operating on Signatures and Modules." |
| evidence_excerpt | "We introduce DSPy, a programming model that abstracts LM pipelines as text transformation graphs." |
| reliability_tier | tier_1 (peer-reviewed) |
| bias_level | low |

### S09 -- Retrieval-Augmented Generation Survey (Gao et al.)
| Field | Value |
|-------|-------|
| citation | Gao, Y. et al. (2024). *Retrieval-Augmented Generation for Large Language Models: A Survey*. arXiv:2312.10997. https://arxiv.org/abs/2312.10997 |
| topical_tag | rag, retrieval, survey |
| freshness_timestamp | 2024-03-27 |
| retrieval_confidence | 0.91 |
| primary_or_secondary | primary (survey paper) |
| cross_ref_sibling_1 | atom_21_rag_taxonomy.md |
| cross_ref_sibling_2 | kc_information_retrieval_fundamentals.md |
| cross_ref_rationale | Survey cross-validated against RAG taxonomy atom and IR fundamentals KC -- naive/advanced/modular RAG, dense vs sparse retrieval, reranking pipeline align. |
| supports_claim | "Retrieval-Augmented Generation evolves through naive, advanced, and modular paradigms with retriever, augmenter, and generator stages." |
| evidence_excerpt | "RAG combines parametric memory of LLMs with non-parametric memory from external knowledge bases." |
| reliability_tier | tier_1 |
| bias_level | low |

### S10 -- LLM-as-a-Judge Survey + Best Practices
| Field | Value |
|-------|-------|
| citation | Zheng, L. et al. (2024). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*. NeurIPS 2024. https://arxiv.org/abs/2306.05685 |
| topical_tag | evaluation, llm_judge, benchmark |
| freshness_timestamp | 2024-02-05 (foundational) |
| retrieval_confidence | 0.89 |
| primary_or_secondary | primary (peer-reviewed paper) |
| cross_ref_sibling_1 | atom_26_evaluation_taxonomy.md |
| cross_ref_sibling_2 | kc_research_bias_taxonomy.md |
| cross_ref_rationale | Cross-validated against eval taxonomy atom and bias taxonomy KC -- positional bias, verbosity bias, self-preference bias enumerated. CEX F7c COUNCIL sub-step uses cross-provider judging to mitigate single-judge bias. |
| supports_claim | "LLM-as-a-judge methodology achieves >80% agreement with human annotators when bias mitigation (positional swap, multi-judge consensus) is applied." |
| evidence_excerpt | "We find that strong LLM judges like GPT-4 can match both controlled and crowdsourced human preferences well." |
| reliability_tier | tier_1 |
| bias_level | low |

### S11 -- NIST AI Vocabulary (Adversarial ML + Trustworthy AI)
| Field | Value |
|-------|-------|
| citation | NIST. (2024). *Adversarial Machine Learning Taxonomy and Terminology -- NIST AI 100-2 E2023*. https://csrc.nist.gov/pubs/ai/100/2/e2023/final |
| topical_tag | vocabulary, governance, nist, safety |
| freshness_timestamp | 2024-01-04 (foundational standard) |
| retrieval_confidence | 0.95 |
| primary_or_secondary | primary (standards body) |
| cross_ref_sibling_1 | atom_24_nist_vocabulary.md |
| cross_ref_sibling_2 | atom_25_safety_taxonomy.md |
| cross_ref_rationale | Standards body publication cross-validated against NIST atom and safety taxonomy -- prompt injection, evasion, poisoning, jailbreak terminology align. CEX guardrail kind grounds vocabulary here. |
| supports_claim | "NIST AI 100-2 establishes canonical taxonomy for adversarial ML attacks: evasion, poisoning, prompt injection, model extraction." |
| evidence_excerpt | "This document provides a taxonomy of adversarial machine learning concepts and terminology." |
| reliability_tier | tier_1 (standards body) |
| bias_level | low |

### S12 -- AgentScope: Multi-Agent Platform Survey
| Field | Value |
|-------|-------|
| citation | Gao, D. et al. (2025). *AgentScope: A Flexible yet Robust Multi-Agent Platform*. arXiv:2402.14034 + 2025 update. https://arxiv.org/abs/2402.14034 |
| topical_tag | multi_agent, agentscope, platform |
| freshness_timestamp | 2025-04-12 |
| retrieval_confidence | 0.82 |
| primary_or_secondary | primary (research paper + project docs) |
| cross_ref_sibling_1 | atom_11_agentscope.md |
| cross_ref_sibling_2 | atom_19_agent_taxonomy_surveys.md |
| cross_ref_rationale | Cross-validated against AgentScope atom and agent taxonomy surveys -- message-passing model, fault tolerance via timeouts, distributed deployment align. |
| supports_claim | "AgentScope provides message-passing multi-agent runtime with fault tolerance, distributed deployment, and visual workflow design." |
| evidence_excerpt | "AgentScope is a developer-centric multi-agent platform supporting flexible orchestration." |
| reliability_tier | tier_1 |
| bias_level | low |

## Cross-Reference Coverage Map
Every source has >= 2 sibling references inside `N01_intelligence/P01_knowledge/atlas/`
or `N01_intelligence/P01_knowledge/`. The map below documents the analytical-envy
discipline: no source enters the registry with fewer than 2 corroborators.

| Source | Sibling 1 | Sibling 2 | Cross-ref strength |
|--------|-----------|-----------|--------------------|
| S01 | atom_03 | atom_32 | strong |
| S02 | atom_03 | kc_competitor_openai_sdk | strong |
| S03 | atom_06 | kc_competitor_langchain | strong |
| S04 | atom_08 | kc_competitor_crewai | strong |
| S05 | atom_09 | kc_competitor_autogen | strong |
| S06 | atom_01 | atom_23 | strong |
| S07 | atom_02 | kc_model_context_protocol | strong |
| S08 | atom_04 | atom_20 | strong |
| S09 | atom_21 | kc_information_retrieval_fundamentals | strong |
| S10 | atom_26 | kc_research_bias_taxonomy | strong |
| S11 | atom_24 | atom_25 | strong |
| S12 | atom_11 | atom_19 | strong |

## Analytical Envy Evidence
- Rejected 5 weak candidates before scoring (Medium listicles, vendor self-promotion, archived AutoGen v0.2, conference keynote opinions).
- Required >= 2 sibling cross-references for every retained source.
- Bias-flagged 5 vendor-source entries (S01-S05) as `bias_level: medium`; reserved `low` for protocol specs (S06-S07), peer-reviewed papers (S08-S10, S12), and standards body (S11).
- Retrieval confidence range 0.82..0.95 -- no source admitted with < 0.55, exceeding citation_validator's REJECT threshold.
- Foundational sources (S08, S10, S11) included despite being slightly older because their definitions remain authoritative; freshness rule explicitly admits foundational documents.

## Handoff to citation_validator
The validator should:
1. Re-score every confidence using Bayesian update (prior = 0.5; posterior depends on freshness, cross-ref count, primary-vs-secondary).
2. Flag any pair of sources whose claims agree perfectly without independent corroboration (sycophancy heuristic).
3. Capture dissent rationale where S03/S04/S05 disagree on what "agent" means; do not auto-suppress.
4. Mark `validated_source_id` for every entry that survives scoring.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p12_ct_self_hydration_v2_n01]] | upstream | 0.55 |
| [[p02_ra_researcher_n01]] | upstream | 0.55 |
| [[p02_ra_citation_validator_n01]] | downstream | 0.55 |
| [[kno_citation_n01]] | sibling | 0.50 |
| [[knowledge_card_source_catalog]] | sibling | 0.45 |
