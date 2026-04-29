"""Tests for cex_reranker.py -- BM25 reranking."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_reranker import bm25_score, rerank, tokenize


class TestImport:
    def test_module_loads(self):
        assert callable(rerank)
        assert callable(bm25_score)
        assert callable(tokenize)


class TestTokenize:
    def test_basic(self):
        tokens = tokenize("Hello World 123")
        assert "hello" in tokens
        assert "world" in tokens
        assert "123" in tokens

    def test_strips_punctuation(self):
        tokens = tokenize("foo-bar! baz.")
        assert "foo" in tokens
        assert "bar" in tokens

    def test_empty(self):
        assert tokenize("") == []


class TestBm25Score:
    def test_perfect_match(self):
        query = ["hello", "world"]
        doc = ["hello", "world", "extra"]
        score = bm25_score(query, doc, avg_len=5, doc_freqs={"hello": 1, "world": 1}, n_docs=3)
        assert score > 0

    def test_no_match(self):
        query = ["alpha"]
        doc = ["beta", "gamma"]
        score = bm25_score(query, doc, avg_len=5, doc_freqs={"alpha": 0}, n_docs=3)
        assert score == 0.0

    def test_empty_doc(self):
        score = bm25_score(["hello"], [], avg_len=5, doc_freqs={}, n_docs=3)
        assert score == 0.0


class TestRerank:
    def test_basic_rerank(self, tmp_path):
        # Create test docs
        doc1 = tmp_path / "agent_card.md"
        doc1.write_text("This is about agent cards and deployment.", encoding="utf-8")
        doc2 = tmp_path / "knowledge_card.md"
        doc2.write_text("Knowledge card for RAG chunking strategy.", encoding="utf-8")
        doc3 = tmp_path / "random.md"
        doc3.write_text("Nothing relevant here at all.", encoding="utf-8")

        results = rerank("agent card", [doc1, doc2, doc3], top_k=3)
        assert len(results) == 3
        # Agent card should rank first (content + title match)
        assert results[0][1] == doc1

    def test_empty_paths(self):
        results = rerank("test", [], top_k=5)
        assert results == []

    def test_nonexistent_file(self, tmp_path):
        fake = tmp_path / "ghost.md"
        results = rerank("test", [fake], top_k=5)
        assert results == []

    def test_title_boost(self, tmp_path):
        doc1 = tmp_path / "rag_source.md"
        doc1.write_text("Information about rag source retrieval.", encoding="utf-8")
        doc2 = tmp_path / "other.md"
        doc2.write_text("Information about rag source retrieval.", encoding="utf-8")

        results = rerank("rag source", [doc1, doc2], top_k=2)
        # Same content, but doc1 gets title boost for matching filename
        assert results[0][1] == doc1
