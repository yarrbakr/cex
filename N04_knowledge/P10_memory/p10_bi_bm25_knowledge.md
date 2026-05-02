---
id: p10_bi_bm25_knowledge
kind: knowledge_index
8f: F3_inject
pillar: P10
title: "BM25 Knowledge Index -- Sparse Retrieval Baseline"
version: 1.1.0
created: 2026-04-07
updated: "2026-05-02"
author: n04_knowledge
domain: knowledge-retrieval
quality: null
tags: [knowledge-index, bm25, sparse-retrieval, tf-idf, baseline, retrieval]
tldr: "BM25/TF-IDF sparse index over ~3612 CEX artifacts. Baseline for retrieval; enables benchmarking against future dense + hybrid indexes."
keywords: [knowledge index, sparse retrieval baseline, sparse index over, cex artifacts, knowledge-index, bm25, sparse-retrieval, tf-idf, baseline, okapi, k1, b, recall, precision]
density_score: null
related:
  - p10_bi_n07_orchestration
  - mem_knowledge_index_n05
  - knowledge_index_n01
  - mem_knowledge_index_n03
  - knowledge-index-builder
  - rag_pipeline_memory
  - p01_gl_rag
  - p01_gl_embedding
  - embedding_contract
  - kc_knowledge_vocabulary
  - p10_entity_cex_system
---

# BM25 Knowledge Index

## Configuration

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| Algorithm | BM25 (Okapi) -- TF-IDF in current scikit-learn impl | Industry-standard sparse retrieval |
| k1 | 1.5 | Default term saturation -- balanced for mixed doc lengths |
| b | 0.75 | Default length normalization -- penalizes very long docs |
| Corpus size | ~3,612 artifacts | All `.md` with valid frontmatter (matches `cex_doctor.py` total) |
| Vocabulary | ~14-16K terms | After stop-word removal + lowercasing (grows with new kinds) |
| Tokenizer | Whitespace + punctuation split | Simple, language-agnostic |
| Stop words | English standard (NLTK) + CEX-specific (`---`, `yaml`, `md`, frontmatter keys) | Reduce noise |
| Storage | `.cex/retriever_index.json` (~10-12 MB) | In-process JSON; planned move to pickle/sqlite |

## Index Scope (current corpus breakdown)

| Source | Approximate Count | Content |
|--------|------------------:|---------|
| `archetypes/builders/{kind}-builder/` | ~3,624 ISOs | 12 ISOs x 302 builders -- backbone |
| `N00_genesis/P{01-12}_*/` | ~150 | Pillar schemas + kind KCs |
| `N{01-07}_*/` (all subdirs) | ~600+ | Nucleus artifacts -- agents, prompts, schemas, KCs |
| `_docs/specs/` | ~40 | Specification documents |
| `examples/` | ~30 | Live examples |
| `compiled/*.yaml` | N/A | Excluded -- redundant with source `.md` |

## CEX Implementation

The current implementation lives in `cex_retriever.py`:
- Builds TF-IDF matrix (scikit-learn `TfidfVectorizer`)
- Stores sparse matrix in memory; persists to `.cex/retriever_index.json`
- Query: vectorize -> cosine similarity -> top-K
- Rebuild: triggered manually via `--rebuild` flag OR auto on stale-index detection
- Used by: `cex_preflight.py` (Phase 1), `/build` skill, /grid spec compiler

## BM25 vs TF-IDF (current limitation)

scikit-learn's `TfidfVectorizer` is TF-IDF, not strictly BM25. Difference:
- TF-IDF: `tf(t,d) * idf(t)` -- linear in tf
- BM25: `((k1+1) * tf) / (k1 * ((1-b) + b * (|d| / avg_dl)) + tf) * idf(t)` -- saturates tf

Practical impact:
- TF-IDF over-weights common terms in long docs
- BM25 better balances doc-length normalization
- For CEX artifacts (short, mostly tabular), the gap is small (<5% recall delta)
- Real BM25 implementation pending (`rank_bm25` Python package option)

## Performance Baseline (sampled 2026-05-02)

| Metric | Value | Context |
|--------|-------|---------|
| Index build time | ~3-4s | ~3,612 docs, 14-16K vocab, single-threaded |
| Query latency P50 | <50ms | Top-10 retrieval (in-process) |
| Query latency P99 | <200ms | Cold cache, includes JSON load |
| Memory footprint | ~12-15 MB | Sparse matrix + vocabulary in RAM |
| Recall@5 (estimated) | ~0.65 | Keyword-heavy queries only |
| Recall@10 (estimated) | ~0.78 | Broader net catches more |
| Precision@5 (estimated) | ~0.82 | High when query terms are CEX-specific |

## Planned Upgrades

| Upgrade | Kind | Impact | Status |
|---------|------|--------|--------|
| Persistent index (pickle) | `knowledge_index` | Skip rebuild on restart | partial (JSON impl) |
| Dense counterpart (pgvector / Chroma) | `vector_store` | Semantic retrieval | adapter exists, unwired |
| Hybrid fusion (RRF, k=60) | `retriever_config` | Best of sparse + dense | gap |
| Incremental updates | Tool enhancement | No full rebuild on single KC add | gap |
| BM25 (real, not TF-IDF) | retriever swap | +5% recall on long docs | gap |
| Query expansion (synonyms) | `retriever_config` | Handle vocab mismatches | gap |
| Rerank layer (Cohere or local) | `reranker` kind | Boost precision@5 | builder exists |

## Failure Modes

| Failure | Symptom | Mitigation |
|---------|---------|------------|
| Stale index | Recent KCs absent from results | Auto-rebuild on git commit (planned hook) |
| Cold start | First query slow (5-8s) | Pre-warm on session boot |
| Vocab mismatch | Query terms not in corpus | Query expansion + spell correction |
| Frontmatter drift | Index includes broken artifacts | `cex_doctor.py` quarantine before index |
| Long-doc bias | Long ISOs dominate top-K | Length normalization tuning (b parameter) |

## Cross-Pillar References

| Pillar | Artifact | Why it matters |
|--------|----------|----------------|
| P01 | [[p01_gl_rag]] | RAG glossary -- recall benchmarks reference these numbers |
| P01 | [[p01_gl_embedding]] | Dense counterpart context |
| P06 | [[embedding_contract]] | Schema for the planned dense index |
| P10 | [[rag_pipeline_memory]] | Runtime state companion |
| P10 | [[p10_entity_cex_system]] | Entity snapshot referencing artifact count |

## Related Files

- `cex_retriever.py` -- current TF-IDF implementation
- `cex_preflight.py` -- consumes this index (Phase 1)
- `rag_pipeline_architecture.md` -- end-to-end pipeline context
- `p01_gl_rag.md` -- RAG glossary entry

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p10_bi_n07_orchestration]] | sibling | 0.38 |
| [[mem_knowledge_index_n05]] | sibling | 0.35 |
| [[knowledge_index_n01]] | sibling | 0.33 |
| [[mem_knowledge_index_n03]] | sibling | 0.32 |
| [[knowledge-index-builder]] | related | 0.32 |
| [[rag_pipeline_memory]] | sibling | 0.40 |
| [[p01_gl_rag]] | upstream | 0.40 |
| [[p01_gl_embedding]] | related | 0.30 |
| [[embedding_contract]] | downstream | 0.30 |
| [[p10_entity_cex_system]] | sibling | 0.30 |
| [[kc_knowledge_vocabulary]] | related | 0.32 |
