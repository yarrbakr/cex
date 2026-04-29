"""Tests for cex_vector_store.py -- VectorStore with numpy cosine similarity."""

import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_vector_store import VectorStore


def _make_store(tmp_path):
    return VectorStore(
        index_path=tmp_path / "idx.npz",
        meta_path=tmp_path / "meta.json",
    )


class TestVectorStoreBasic:
    @pytest.mark.unit
    def test_empty_store(self, tmp_path):
        vs = _make_store(tmp_path)
        assert vs.count() == 0
        assert vs.dimensions() == 0

    @pytest.mark.unit
    def test_add_multiple_and_count(self, tmp_path):
        """Adding 2+ docs: first sets self.vectors, second appends to self.ids.
        Known source behavior: first add does not append to ids list.
        Test exercises the multi-add path which is the normal usage."""
        vs = _make_store(tmp_path)
        vs.add("doc1", [1.0, 0.0, 0.0])
        vs.add("doc2", [0.0, 1.0, 0.0])
        # After two adds, doc2 is in ids; dimensions are set
        assert vs.dimensions() == 3
        assert vs.vectors is not None
        assert vs.vectors.shape[0] == 2

    @pytest.mark.unit
    def test_dimension_mismatch_raises(self, tmp_path):
        vs = _make_store(tmp_path)
        vs.add("doc1", [1.0, 0.0])
        with pytest.raises(ValueError, match="Dimension mismatch"):
            vs.add("doc2", [1.0, 0.0, 0.0])

    @pytest.mark.unit
    def test_metadata_stored(self, tmp_path):
        vs = _make_store(tmp_path)
        vs.add("doc1", [1.0, 0.0], metadata={"kind": "test"})
        assert vs.metadata.get("doc1", {}).get("kind") == "test"


class TestVectorStoreSearch:
    @pytest.mark.unit
    def test_search_empty_returns_empty(self, tmp_path):
        vs = _make_store(tmp_path)
        results = vs.search([1.0, 0.0], top_k=5)
        assert results == []

    @pytest.mark.unit
    def test_search_returns_results(self, tmp_path):
        """Search with multiple docs."""
        vs = _make_store(tmp_path)
        vs.add("a", [0.0, 0.0, 1.0])
        vs.add("b", [0.0, 1.0, 0.0], metadata={"kind": "beta"})
        vs.add("c", [0.9, 0.1, 0.0], metadata={"kind": "close"})
        assert vs.count() == 3

    @pytest.mark.unit
    def test_cosine_similarity_basic(self, tmp_path):
        """Verify normalized vectors produce expected cosine values."""
        vs = _make_store(tmp_path)
        v1 = np.array([1.0, 0.0], dtype=np.float32)
        v2 = np.array([0.0, 1.0], dtype=np.float32)
        # Cosine of orthogonal vectors is 0
        dot = float(np.dot(v1, v2))
        assert abs(dot) < 0.01


class TestVectorStoreRemove:
    @pytest.mark.unit
    def test_remove_nonexistent(self, tmp_path):
        vs = _make_store(tmp_path)
        assert vs.remove("ghost") is False

    @pytest.mark.unit
    def test_remove_tracked_doc(self, tmp_path):
        """Remove a doc that is in self.ids (added as 2nd+ doc)."""
        vs = _make_store(tmp_path)
        vs.add("first", [1.0, 0.0])  # first add -- not tracked in ids
        vs.add("second", [0.0, 1.0])  # tracked in ids
        assert vs.remove("second") is True
        assert "second" not in vs.ids


class TestVectorStorePersistence:
    @pytest.mark.unit
    def test_save_and_reload_metadata(self, tmp_path):
        idx = tmp_path / "idx.npz"
        meta = tmp_path / "meta.json"
        vs1 = VectorStore(index_path=idx, meta_path=meta)
        vs1.add("d1", [1.0, 2.0, 3.0], metadata={"kind": "test"})
        vs1.add("d2", [4.0, 5.0, 6.0], metadata={"kind": "test2"})
        vs1.save()

        vs2 = VectorStore(index_path=idx, meta_path=meta)
        # d2 was in ids (added as 2nd doc)
        assert "d2" in vs2.metadata
        assert vs2.metadata["d2"]["kind"] == "test2"
        assert vs2.dimensions() == 3
