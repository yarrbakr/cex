---
id: n04_rag_pipeline_memory
kind: memory_scope
8f: F3_inject
nucleus: N04
pillar: P10
domain: rag_pipeline
quality: null
created: 2026-04-02
type: technical_memory
scope: rag_components
keywords: [rag pipeline memory, memory_scope, knowledge, memory-scope, pipeline technical memory, current architecture, index size, document count, query performance, component status, hybrid retrieval, dense retrieval, sparse retrieval, BM25, cosine similarity, RRF fusion]
density_score: null
title: "Rag Pipeline Memory"
version: 1.1.0
author: N04
tags: [memory_scope, knowledge, memory-scope, cex, artifact, retrieval, rag]
tldr: "Persistent technical memory of N04 RAG pipeline state: components, sizes, performance, gaps, and improvement roadmap. Refreshed periodically; updates trigger cex_index.py rebuild."
updated: 2026-05-02
related:
  - n04_knowledge_memory_index
  - p01_kc_rag_hybrid
  - self_review_2026-04-02
  - agent_card_n04
  - bld_collaboration_vector_store
  - p10_bi_bm25_knowledge
  - p01_gl_rag
  - p01_gl_embedding
  - rag_pipeline_architecture
  - kc_knowledge_vocabulary
---

# RAG Pipeline Technical Memory

## Current Architecture
- **Retriever**: TF-IDF based via `cex_retriever.py` (sparse, in-process)
- **Preflight reranker**: Haiku rerank (Phase 2) for token efficiency, see `cex_preflight.py`
- **Index Size**: ~10-12 MB (`.cex/retriever_index.json`, depends on commit churn)
- **Document Count**: ~3,612 artifacts indexed (matches `cex_doctor.py` total)
- **Query Performance**: 5 results typical, <1s response
- **Storage**: Local JSON file with vocabulary and TF-IDF matrix
- **Stop words**: English NLTK + CEX-specific (`---`, `yaml`, `md`, frontmatter keys)

## Component Status
| Component | Status | Notes |
|-----------|--------|-------|
| Document Loader | OK Functional | Processes .md files; respects `.gitignore` and `compiled/` exclusion |
| Chunking Strategy | OK Basic | File-level chunks; section-level upgrade pending |
| Embedding Generator | GAP Missing | Only TF-IDF available; embedder_provider artifacts ready, no runtime |
| Vector Store | GAP Missing | JSON file storage only; pgvector adapter exists in cex_sdk/vectordb/ but unwired |
| Retriever (sparse) | OK Functional | TF-IDF cosine similarity |
| Retriever (dense) | GAP Missing | Awaits vector store wiring |
| Hybrid fusion (RRF) | GAP Missing | Requires both retrievers operational |
| Memory Selector | FIXED | cex_memory_select.py replaced by cex_retriever.py + cex_preflight.py |
| Reranker (Cohere) | OPTIONAL | bld present (cohere-reranker); needs API key |

## Knowledge Sources
- Builder ISOs (12 per builder x 302 builders = 3624 ISOs total)
- Knowledge Cards (~150 KCs spread across N00..N07)
- Nucleus artifacts (N01-N07 fractals)
- Compiled artifacts (.yaml versions, excluded from index by default)
- Example artifacts in `examples/` (live examples for builders)
- Spec documents under `_docs/specs/`

## Retrieval Patterns
```bash
# Functional pattern (sparse)
python _tools/cex_retriever.py --query "knowledge card" --top-k 5

# Preflight (Phase 1 sparse + Phase 2 Haiku rerank)
python _tools/cex_preflight.py --query "rag" --limit 3 --rerank haiku

# MCP gather (N07 only, Phase 0 external context)
python _tools/cex_preflight_mcp.py --kind knowledge_card --task "..." --budget 8192
```

## Performance Baseline (last sampled 2026-05-02)
- Query: "knowledge card" -> 5 results in ~0.36 relevance score
- Best match: bld_collaboration_knowledge_card (0.3596 score)
- Vocabulary size: ~14-16K terms (grew with HERMES + WAVE8 assimilation)
- Memory usage: ~12 MB for full index
- Rebuild time: ~3-4s on Ryzen-class CPU, single-thread
- Top-K=10 P50 latency: <50ms (in-process), no network round-trip

## Recall Targets (from p01_gl_rag and benchmarks)
| Mode | Recall@5 | Recall@10 | Status |
|------|----------|-----------|--------|
| Sparse-only (current) | ~0.65 | ~0.78 | implemented |
| Dense-only (planned) | ~0.78 | ~0.92 | gap |
| Hybrid RRF (target) | ~0.85 | ~0.95 | gap |

## Improvement Roadmap
1. **Semantic Layer**: Add embedding-based retrieval via `cex_sdk/vectordb/chroma.py`
2. **Hybrid Search**: Combine TF-IDF + embeddings via Reciprocal Rank Fusion (RRF, k=60)
3. **Memory Injection**: F3b PERSIST auto-wire (see [[kc_f3b_persist_gap]])
4. **Chunking**: Implement section-level chunking (H2 boundaries, sentence windows for QA)
5. **Persistence**: Move from JSON to ChromaDB or Supabase pgvector
6. **Evaluation**: Add `eval_metric_n04` benchmarks per upgrade step
7. **Cache layer**: Prompt cache integration via `cex_prompt_cache.py`

## Cross-Pillar References

| Pillar | Artifact | Why it matters |
|--------|----------|----------------|
| P01 | [[p01_gl_rag]] | RAG glossary (definition + recall benchmarks) |
| P01 | [[p01_gl_embedding]] | Embedding glossary (model choices, dimensions) |
| P06 | [[embedding_contract]] | Embedding config schema (model, chunking, threshold) |
| P08 | [[rag_pipeline_architecture]] | End-to-end pipeline diagram + component responsibilities |
| P10 | [[p10_bi_bm25_knowledge]] | BM25 sparse index baseline (companion technical brief) |
| P11 | [[quality_gate_knowledge]] | Quality gate that consumes retrieval recall metrics |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[n04_knowledge_memory_index]] | related | 0.40 |
| [[p01_kc_rag_hybrid]] | upstream | 0.32 |
| [[p10_bi_bm25_knowledge]] | sibling | 0.32 |
| [[self_review_2026-04-02]] | upstream | 0.28 |
| [[agent_card_n04]] | upstream | 0.26 |
| [[bld_collaboration_vector_store]] | upstream | 0.25 |
| [[p01_gl_rag]] | related | 0.30 |
| [[p01_gl_embedding]] | related | 0.27 |
| [[rag_pipeline_architecture]] | upstream | 0.40 |
| [[kc_knowledge_vocabulary]] | related | 0.30 |
