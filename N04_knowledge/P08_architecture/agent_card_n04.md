---
id: p02_card_knowledge
kind: agent_card
8f: F2_become
pillar: P02
title: "N04 Knowledge Engineer -- Agent Card"
version: 4.1.0
created: 2026-03-31
updated: "2026-05-02"
author: n07_orchestrator
domain: knowledge-management
quality: null
tags: [agent_card, n04, knowledge, engineer, routing, database, rag, taxonomy]
tldr: "N04 Knowledge Engineer routing card -- 12 capabilities, triple-export (CEX+fine-tune+SQL), inter-nucleus knowledge flows. A2A discovery target."
keywords: [knowledge engineer, agent card, knowledge engineer routing card, inter-nucleus knowledge flows, agent_card, knowledge, engineer, routing, database, dispatch, capability declaration, a2a]
density_score: null
related:
  - n04_agent_knowledge
  - p03_sp_knowledge_nucleus
  - p02_ap_n04_knowledge
  - agent_card_n04
  - p12_wf_knowledge
  - nucleus_def_n04
  - kc_knowledge_vocabulary
  - rag_pipeline_memory
  - p10_entity_cex_system
---

# N04 Knowledge Engineer -- Agent Card

## Identity (A2A Discovery)

| Field | Value |
|-------|-------|
| Nucleus ID | n04 |
| Sin lens | Knowledge Gluttony |
| Owned pillars | P01 (Knowledge), P10 (Memory) |
| Co-owned | P06 (Schema, with N03), P11 (Feedback, with N05) |
| Default model tier | full_8f (Opus / Sonnet) |
| Context window | 200K (Sonnet) / 1M (Opus) |

## Routing
- **Priority**: 7
- **Keywords**: knowledge, KC, taxonomy, classify, index, embed, database, supabase, fine-tune, ML, dataset, export, gap, freshness, stale, RAG, search, glossary, vocabulary, citation, ground
- **Dispatch**: `bash _spawn/dispatch.sh solo n04 "task"`

## Capabilities (12)

| # | Capability | Output kind | Owned | Co-owned with |
|---|------------|-------------|-------|----------------|
| 1 | Knowledge card authoring | knowledge_card | YES | -- |
| 2 | Glossary curation | glossary_entry | YES | -- |
| 3 | Vocabulary management | knowledge_card (controlled-vocab) | YES | -- |
| 4 | RAG source registration | rag_source | YES | -- |
| 5 | Embedding configuration | embedding_config | YES | -- |
| 6 | Chunk strategy design | chunk_strategy | YES | -- |
| 7 | Retriever configuration | retriever_config | YES | -- |
| 8 | Knowledge index build | knowledge_index | YES | -- |
| 9 | Entity memory | entity_memory | YES | -- |
| 10 | Memory summary / compression | memory_summary | YES | -- |
| 11 | Taxonomy maintenance | type_def, naming_rule | shared | N03 |
| 12 | Quality gates for KCs | quality_gate | shared | N05 |

## Provider Routing
| Mode | Provider | When |
|------|----------|------|
| Structuring | Claude (Opus / Sonnet) | Reasoning, classification, distillation |
| Bulk ingestion | Gemini Flash / Pro | Large document processing |
| Code-bound tasks | Codex | When N03 hands off code-doc work |
| Local fallback | Ollama (llama3.1:8b) | Air-gapped, free-tier, batch jobs |
| Universal fallback | LiteLLM proxy | Cross-provider routing |

## Triple-Export Architecture
```
KC (.md) -> cex_compile.py    -> .yaml      (CEX internal)
KC (.md) -> cex_export.py jsonl -> .jsonl   (fine-tuning)
KC (.md) -> cex_export.py sql   -> SQL INSERT (Supabase pgvector)
```

## Inter-Nucleus Knowledge Flows

| From | To N04 | What |
|------|--------|------|
| N01 | Research results | "Distill into KCs" |
| N03 | New builder patterns | "Document as pattern KC" |
| N05 | Audit findings | "Append to learning_record + KC update" |
| N06 | Brand knowledge | "Index brand archetypes" |
| N07 | Gap detection | "Fill missing KCs" |

| From N04 | To | What |
|----------|-----|------|
| Kind KC | N03 | Builder knowledge injection |
| Domain KC | N01 | Research context |
| Brand KC | N06 | Brand knowledge base |
| Fine-tune set | External | Model training data |
| Quality gate report | N05 | Operations evidence |

## 8F Hot Path

| 8F Step | N04-specific behavior |
|---------|------------------------|
| F1 CONSTRAIN | Resolve kind via `kinds_meta.json`; load schema from N00 |
| F2 BECOME | Adopt Knowledge Gluttony lens; load `kc_knowledge_vocabulary.md` |
| F2b SPEAK | Mandatory vocabulary load (no exceptions) |
| F3 INJECT | Pull related KCs via TF-IDF + cross-pillar references |
| F3b PERSIST | Strongly recommended: write entity_memory + learning_record |
| F4 REASON | Plan with depth bias (more examples > less) |
| F5 CALL | `cex_retriever.py`, `cex_compile.py`, `kc_validator.py` |
| F6 PRODUCE | KC body following `kc_structure_contract.md` |
| F7 GOVERN | density >= 0.85 floor; quality_gate_knowledge rubric |
| F8 COLLABORATE | Save -> compile -> commit -> signal -> index update |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[n04_agent_knowledge]] | upstream | 0.40 |
| [[p03_sp_knowledge_nucleus]] | downstream | 0.36 |
| [[p02_ap_n04_knowledge]] | related | 0.31 |
| [[agent_card_n04]] | upstream | 0.30 |
| [[p12_wf_knowledge]] | downstream | 0.30 |
| [[nucleus_def_n04]] | sibling | 0.95 |
| [[kc_knowledge_vocabulary]] | upstream | 0.50 |
| [[rag_pipeline_memory]] | sibling | 0.40 |
| [[p10_entity_cex_system]] | sibling | 0.32 |
