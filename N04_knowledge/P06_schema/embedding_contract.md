---
id: p06_schema_embedding
kind: schema
8f: F1_constrain
pillar: P06
title: "Embedding Contract"
version: 1.1.0
created: 2026-03-31
updated: "2026-05-02"
author: n07_orchestrator
domain: knowledge-management
quality: null
tags: [schema, n04, embedding, vector, chunking, rag, similarity, contract]
tldr: "Embedding config: model, dimensions, chunking strategy (fixed/semantic/sentence), similarity threshold, index type. Cross-pillar contract for any embedder_provider artifact."
keywords: [embedding contract, embedding config, chunking strategy, similarity threshold, index type, schema, embedding, vector, chunking, similarity, dimensions, ivfflat, hnsw, pgvector]
density_score: null
related:
  - p01_emb_openai_text_embedding_3_small
  - p01_kc_vector_embedding_model_selection
  - kno_embedder_provider_n02
  - bld_knowledge_card_embedding_config
  - kno_embedder_provider_n06
  - kno_embedder_provider_n04
  - p01_gl_embedding
  - p01_gl_rag
  - kc_structure_contract
  - freshness_contract
  - taxonomy_contract
---

# Embedding Contract

## Model Options

| Model | Provider | Dimensions | Cost | Quality | Multilingual? |
|-------|----------|-----------|------|---------|---------------|
| text-embedding-3-small | OpenAI | 1536 (configurable) | Low | Good | yes (100+ langs) |
| text-embedding-3-large | OpenAI | 3072 (configurable) | Medium | Best | yes |
| embed-english-v3.0 | Cohere | 1024 | Low | Good | en-only (separate multilingual model) |
| embed-multilingual-v3.0 | Cohere | 1024 | Low | Good | yes (100+ langs) |
| gecko (text-embedding-004) | Google | 768 | Free (quota) | Good | yes |
| voyage-3 | Voyage AI | 1024 | Low | Best (per-domain leaders) | yes |
| nomic-embed-text-v1.5 | Nomic / local | 768 | Free (local) | Good | yes |
| sentence-transformers (SBERT) | Local (HF) | 384-768 | Free (local) | Fair | per-model |

## Chunking Strategy

| Strategy | Chunk Size | Overlap | Best For |
|----------|-----------|---------|----------|
| Fixed | 500 tokens | 50 | General KCs |
| Semantic | By H2 section | Headers | Structured KCs with clear sections |
| Sentence-window | 1 sentence + 2 context | Full sentence | QA retrieval |
| Recursive | 1024 -> 512 -> 256 split if oversize | 50 | Long-form documents (PDFs, web pages) |
| Markdown-aware | Splits on H1/H2/H3 boundaries | Headers | CEX `.md` artifacts (default for N04) |

## Similarity Threshold

| Score | Interpretation | Action |
|-------|---------------|--------|
| >= 0.85 | Strong match | Include in prompt |
| 0.70-0.84 | Relevant | Include if budget allows |
| < 0.70 | Weak | Exclude |

## Selection Criteria

| Requirement | Model Choice | Chunking | Threshold |
|-------------|--------------|----------|-----------|
| Cost-sensitive prototype | gecko | fixed | 0.70 |
| Production RAG system | text-embedding-3-large | semantic | 0.75 |
| QA over docs | text-embedding-3-small | sentence-window | 0.80 |
| Large knowledge base | embed-english-v3.0 | fixed | 0.70 |
| Air-gapped / offline | nomic-embed-text-v1.5 | markdown-aware | 0.70 |
| Multilingual product | voyage-3 OR embed-multilingual-v3.0 | semantic | 0.75 |
| CEX internal index | nomic OR text-embedding-3-small | markdown-aware | 0.72 |

## Default Config
```yaml
model: text-embedding-3-small
dimensions: 1536
chunking: semantic
chunk_max_tokens: 500
overlap_tokens: 50
similarity_threshold: 0.70
index_type: ivfflat
distance_metric: cosine
```

## Index Types Compared

| Index | Backend | Build cost | Query speed | Recall | Use when |
|-------|---------|------------|-------------|--------|----------|
| `ivfflat` | pgvector | low | fast | medium | < 1M vectors, default |
| `hnsw` | pgvector / FAISS | high | very fast | high | > 1M vectors, latency-sensitive |
| `flat` (brute) | FAISS / NumPy | none | slow | perfect | < 10K vectors, dev/test |
| `ivfpq` | FAISS | medium | fast | good | RAM-constrained large indexes |
| `hnsw_pq` | FAISS | high | very fast | good | huge indexes with quantization |

## Distance Metrics

| Metric | Range | Best for | Notes |
|--------|-------|----------|-------|
| cosine | [-1, 1] (sim) | text similarity, default | requires L2-normalized vectors |
| dot product | unbounded | normalized embeddings | faster than cosine |
| L2 (euclidean) | >= 0 (distance) | image, audio embeddings | not interchangeable with cosine |
| Manhattan (L1) | >= 0 | sparse / count vectors | rare for transformer embeddings |

## Anti-Patterns

| Anti-pattern | Why wrong | Correct |
|--------------|-----------|---------|
| Mixing dimensions in one index | Schema breaks query | Pin one model per index, version-tag |
| Using cosine without L2 normalization | Skewed scores | Normalize on insert OR use dot product |
| Re-embedding full corpus on small change | Cost + drift | Incremental update via document hash |
| Same threshold across domains | Different domains differ | Calibrate per domain (FAQ vs KB vs code) |
| Using `text-embedding-3-small` with 3072 dims | 1536 max for small | Use `-large` for 3072 |

## Cross-Pillar Bindings

| Pillar | Artifact | Why it matters |
|--------|----------|----------------|
| P01 | [[p01_gl_embedding]] | Glossary (definition, models, properties) |
| P01 | [[p01_gl_rag]] | RAG pipeline that consumes embeddings |
| P10 | [[p10_bi_bm25_knowledge]] | Sparse counterpart for hybrid retrieval |
| P10 | [[rag_pipeline_memory]] | Current N04 RAG runtime state |
| P11 | [[quality_gate_knowledge]] | Recall gate consuming similarity scores |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_emb_openai_text_embedding_3_small]] | upstream | 0.44 |
| [[p01_kc_vector_embedding_model_selection]] | upstream | 0.43 |
| [[kno_embedder_provider_n02]] | upstream | 0.36 |
| [[bld_knowledge_card_embedding_config]] | upstream | 0.35 |
| [[kno_embedder_provider_n06]] | upstream | 0.35 |
| [[kno_embedder_provider_n04]] | sibling | 0.40 |
| [[p01_gl_embedding]] | upstream | 0.45 |
| [[p01_gl_rag]] | related | 0.30 |
| [[kc_structure_contract]] | sibling | 0.30 |
| [[freshness_contract]] | sibling | 0.28 |
