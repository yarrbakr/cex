"""Tests for cex_memory_select.py -- TF-IDF memory selection and formatting."""

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_memory_select import (
    SelectedMemory,
    _cache_key,
    _select_via_keywords,
    format_memory_injection,
)


class TestImport:
    @pytest.mark.unit
    def test_import_module(self):
        import cex_memory_select
        assert hasattr(cex_memory_select, "select_relevant_memories")
        assert hasattr(cex_memory_select, "SelectedMemory")


class TestCacheKey:
    @pytest.mark.unit
    def test_deterministic(self):
        k1 = _cache_key("search text", "agent-builder")
        k2 = _cache_key("search text", "agent-builder")
        assert k1 == k2

    @pytest.mark.unit
    def test_different_inputs_different_keys(self):
        k1 = _cache_key("search A", "agent-builder")
        k2 = _cache_key("search B", "agent-builder")
        assert k1 != k2

    @pytest.mark.unit
    def test_none_builder(self):
        key = _cache_key("query", None)
        assert isinstance(key, str) and len(key) > 0


class TestKeywordSelector:
    @pytest.mark.unit
    def test_no_headers_returns_empty(self):
        assert _select_via_keywords("test query", [], top_k=5) == []

    @pytest.mark.unit
    def test_empty_query_returns_empty(self):
        assert _select_via_keywords("", [], top_k=5) == []


class TestFormatMemoryInjection:
    @pytest.mark.unit
    def test_empty_list(self):
        assert format_memory_injection([]) == ""

    @pytest.mark.unit
    def test_with_memories(self):
        memories = [
            SelectedMemory(
                path="test/mem.md",
                content="---\nobservation: test obs\noutcome: SUCCESS\n---\nbody",
                type="feedback",
                confidence=0.9,
                builder_id="agent-builder",
            )
        ]
        result = format_memory_injection(memories, total_observations=10)
        assert "Builder Memory" in result
        assert "top-1" in result
        assert "10 observations" in result

    @pytest.mark.unit
    def test_with_plain_content(self):
        memories = [
            SelectedMemory(
                path="test/mem.md",
                content="Just plain text without frontmatter",
                type="project",
                confidence=0.7,
                builder_id="kb-builder",
            )
        ]
        result = format_memory_injection(memories)
        assert "Builder Memory" in result
