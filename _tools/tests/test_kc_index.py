"""Tests for cex_kc_index.py -- Knowledge Card indexer (filesystem-only)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_kc_index import (
    _content_hash,
    _parse_frontmatter,
    _parse_tags,
    discover_kcs,
)


class TestImport:
    def test_module_loads(self):
        assert callable(discover_kcs)
        assert callable(_parse_frontmatter)


class TestParseFrontmatter:
    def test_valid(self):
        content = "---\nid: test_kc\nkind: knowledge_card\npillar: P01\n---\n# Body"
        fm = _parse_frontmatter(content)
        assert fm["id"] == "test_kc"
        assert fm["kind"] == "knowledge_card"

    def test_no_frontmatter(self):
        content = "# Just a heading\nNo frontmatter here."
        fm = _parse_frontmatter(content)
        assert fm == {}

    def test_empty(self):
        fm = _parse_frontmatter("")
        assert fm == {}


class TestParseTags:
    def test_list_input(self):
        assert _parse_tags(["a", "b"]) == ["a", "b"]

    def test_string_brackets(self):
        result = _parse_tags("[tag1, tag2]")
        assert "tag1" in result
        assert "tag2" in result

    def test_string_no_brackets(self):
        result = _parse_tags("foo, bar")
        assert "foo" in result
        assert "bar" in result

    def test_none_input(self):
        assert _parse_tags(None) == []


class TestContentHash:
    def test_deterministic(self):
        h1 = _content_hash("hello world")
        h2 = _content_hash("hello world")
        assert h1 == h2

    def test_different_content(self):
        h1 = _content_hash("aaa")
        h2 = _content_hash("bbb")
        assert h1 != h2

    def test_length(self):
        h = _content_hash("test")
        assert len(h) == 16


class TestDiscoverKcs:
    def test_returns_list(self):
        kcs = discover_kcs()
        assert isinstance(kcs, list)
        # Repo has real KCs so this should find some
        if kcs:
            assert "id" in kcs[0]
            assert "kind" in kcs[0]
