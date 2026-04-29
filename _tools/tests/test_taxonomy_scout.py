"""Tests for cex_taxonomy_scout.py -- Taxonomy discovery engine."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_taxonomy_scout import (
    build_tfidf_vectors,
    cosine_sim,
    extract_candidates_from_text,
    is_duplicate,
    load_kinds_meta,
    score_candidate,
    tokenize,
)


class TestImport:
    def test_module_loads(self):
        assert callable(score_candidate)
        assert callable(is_duplicate)
        assert callable(extract_candidates_from_text)


class TestTokenize:
    def test_basic(self):
        tokens = tokenize("Agent Protocol Schema")
        assert "agent" in tokens
        assert "protocol" in tokens
        assert "schema" in tokens

    def test_filters_short(self):
        tokens = tokenize("a b cd efg")
        assert "cd" in tokens
        assert "efg" in tokens


class TestScoreCandidate:
    def test_neutral(self):
        score = score_candidate(5, 5, 5, 5)
        assert abs(score - 5.0) < 0.01

    def test_high_adoption(self):
        score = score_candidate(10, 5, 5, 5)
        assert score > 5.0

    def test_range(self):
        low = score_candidate(0, 0, 0, 0)
        high = score_candidate(10, 10, 10, 10)
        assert low == 0.0
        assert high == 10.0


class TestCosineSim:
    def test_identical(self):
        v = {"a": 1.0, "b": 2.0}
        assert abs(cosine_sim(v, v) - 1.0) < 0.001

    def test_orthogonal(self):
        a = {"x": 1.0}
        b = {"y": 1.0}
        assert cosine_sim(a, b) == 0.0

    def test_empty(self):
        assert cosine_sim({}, {"a": 1}) == 0.0


class TestBuildTfidfVectors:
    def test_basic(self):
        docs = ["agent protocol", "workflow schema"]
        vectors = build_tfidf_vectors(docs)
        assert len(vectors) == 2
        assert isinstance(vectors[0], dict)


class TestIsDuplicate:
    def test_no_duplicates(self):
        kinds = {"agent": {"description": "Agent definition", "boundary": "context"}}
        is_dup, _, _ = is_duplicate("completely unrelated concept", kinds)
        assert is_dup is False

    def test_similar(self):
        kinds = {"agent": {"description": "Agent definition and configuration", "boundary": "context"}}
        is_dup, similar, score = is_duplicate("agent definition and configuration setup", kinds)
        # Should be flagged as similar
        assert similar == "agent"
        assert score > 0

    def test_empty_meta(self):
        is_dup, _, _ = is_duplicate("anything", {})
        assert is_dup is False


class TestExtractCandidates:
    def test_basic_extraction(self):
        text = "class AgentProtocol:\n    pass"
        patterns = [r"class\s+([A-Z][a-zA-Z]+)"]
        candidates = extract_candidates_from_text(text, patterns, "test", "http://test")
        assert len(candidates) >= 1
        assert candidates[0]["kind_name"] == "agent_protocol"

    def test_no_match(self):
        candidates = extract_candidates_from_text("nothing here", [r"XYZZY(\w+)"], "test", "")
        assert candidates == []

    def test_short_match_filtered(self):
        candidates = extract_candidates_from_text("class AB:", [r"class\s+(\w+)"], "test", "")
        # "AB" is too short (< 4 chars)
        assert all(len(c["kind_name"]) >= 4 for c in candidates) or candidates == []
