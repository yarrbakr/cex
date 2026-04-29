"""Tests for cex_preflight.py -- Hybrid local/cloud context pre-compiler."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_preflight import (cache_stats, count_tokens, dedup_context,
                            extract_task_info, load_preflight_config,
                            task_hash, tfidf_similarity, tokenize)


# =============================================================================
# Import
# =============================================================================


class TestImport:
    @pytest.mark.unit
    def test_imports_without_error(self):
        import cex_preflight
        assert hasattr(cex_preflight, "preflight")
        assert hasattr(cex_preflight, "run_local_phase")
        assert hasattr(cex_preflight, "run_cloud_phase")
        assert hasattr(cex_preflight, "tokenize")
        assert hasattr(cex_preflight, "tfidf_similarity")


# =============================================================================
# tokenize
# =============================================================================


class TestTokenize:
    @pytest.mark.unit
    def test_tokenize_basic(self):
        tokens = tokenize("build an agent for sales pipeline")
        assert "build" in tokens
        assert "agent" in tokens
        assert "sales" in tokens
        assert "pipeline" in tokens

    @pytest.mark.unit
    def test_tokenize_removes_stopwords(self):
        tokens = tokenize("the is are for an this that")
        assert tokens == []

    @pytest.mark.unit
    def test_tokenize_lowercases(self):
        tokens = tokenize("Agent BUILDER Pipeline")
        assert "agent" in tokens
        assert "builder" in tokens


# =============================================================================
# tfidf_similarity
# =============================================================================


class TestTfidfSimilarity:
    @pytest.mark.unit
    def test_identical_documents_high_score(self):
        tokens = ["agent", "builder", "sales"]
        score = tfidf_similarity(tokens, tokens)
        assert score > 0.99

    @pytest.mark.unit
    def test_disjoint_documents_zero_score(self):
        score = tfidf_similarity(["agent", "builder"], ["deploy", "server"])
        assert score == 0.0

    @pytest.mark.unit
    def test_partial_overlap_positive_score(self):
        score = tfidf_similarity(["agent", "sales", "pipeline"],
                                  ["agent", "deploy", "monitor"])
        assert 0.0 < score < 1.0

    @pytest.mark.unit
    def test_empty_tokens_returns_zero(self):
        assert tfidf_similarity([], ["agent"]) == 0.0
        assert tfidf_similarity(["agent"], []) == 0.0


# =============================================================================
# extract_task_info
# =============================================================================


class TestExtractTaskInfo:
    @pytest.mark.unit
    def test_extract_from_frontmatter(self):
        text = "---\nkind: agent\npillar: P02\ndomain: sales\n---\n# Task\nBuild agent"
        info = extract_task_info(text)
        assert info["kind"] == "agent"
        assert info["pillar"] == "P02"
        assert info["domain"] == "sales"

    @pytest.mark.unit
    def test_extract_from_body_pattern(self):
        text = "Build a kind=knowledge_card for the project"
        info = extract_task_info(text)
        assert info["kind"] == "knowledge_card"

    @pytest.mark.unit
    def test_extract_task_description(self):
        text = "---\nkind: agent\n---\n# Header\nBuild the sales agent"
        info = extract_task_info(text)
        assert info["task"] != ""


# =============================================================================
# dedup_context
# =============================================================================


class TestDedupContext:
    @pytest.mark.unit
    def test_dedup_removes_exact_duplicates(self):
        texts = [
            "Line one is fairly long for dedup.\nLine two is also long enough.",
            "Line one is fairly long for dedup.\nLine three is unique.",
        ]
        result = dedup_context(texts)
        lines = [l for l in result.split("\n") if l.strip()]
        # "Line one..." should appear only once
        long_lines = [l for l in lines if "line one" in l.lower()]
        assert len(long_lines) == 1

    @pytest.mark.unit
    def test_dedup_empty_input(self):
        assert dedup_context([]) == ""


# =============================================================================
# task_hash + count_tokens + config
# =============================================================================


class TestUtilities:
    @pytest.mark.unit
    def test_task_hash_deterministic(self):
        h1 = task_hash("n03", "build agent")
        h2 = task_hash("n03", "build agent")
        assert h1 == h2
        assert len(h1) == 12

    @pytest.mark.unit
    def test_task_hash_different_inputs(self):
        h1 = task_hash("n03", "build agent")
        h2 = task_hash("n05", "deploy service")
        assert h1 != h2

    @pytest.mark.unit
    def test_count_tokens_positive(self):
        n = count_tokens("This is a sample text with several words in it")
        assert n > 0

    @pytest.mark.unit
    def test_load_config_returns_dict(self):
        cfg = load_preflight_config()
        assert isinstance(cfg, dict)
        # Should have key structure
        assert "enabled" in cfg or "strategy" in cfg or "local" in cfg
