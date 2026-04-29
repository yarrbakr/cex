"""Tests for cex_prompt_layers.py -- Compiled artifact prompt layers."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_prompt_layers import (
    PromptLayers,
    _parse_simple_meta,
    _parse_yaml_frontmatter,
    get_layers,
)


class TestImport:
    def test_module_loads(self):
        assert callable(get_layers)


class TestParseSimpleMeta:
    def test_basic(self):
        text = "id: test_id\nkind: agent\npillar: P02"
        meta = _parse_simple_meta(text)
        assert meta["id"] == "test_id"
        assert meta["kind"] == "agent"
        assert meta["pillar"] == "P02"

    def test_quoted_values(self):
        text = 'title: "My Title"'
        meta = _parse_simple_meta(text)
        assert meta["title"] == "My Title"

    def test_null_value(self):
        text = "quality: null"
        meta = _parse_simple_meta(text)
        assert meta["quality"] is None

    def test_bool_values(self):
        text = "active: true\ndisabled: false"
        meta = _parse_simple_meta(text)
        assert meta["active"] is True
        assert meta["disabled"] is False

    def test_numeric_values(self):
        text = "count: 42\nscore: 8.5"
        meta = _parse_simple_meta(text)
        assert meta["count"] == 42
        assert meta["score"] == 8.5

    def test_list_values(self):
        text = "tags: [a, b, c]"
        meta = _parse_simple_meta(text)
        assert meta["tags"] == ["a", "b", "c"]

    def test_empty(self):
        assert _parse_simple_meta("") == {}


class TestParseYamlFrontmatter:
    def test_delimited(self):
        text = "---\nid: test\nkind: agent\n---\n# Body"
        meta, body = _parse_yaml_frontmatter(text)
        assert meta.get("id") == "test"
        assert "Body" in body

    def test_no_frontmatter(self):
        text = "just text"
        meta, body = _parse_yaml_frontmatter(text)
        # Should still return something
        assert isinstance(meta, dict)


class TestPromptLayers:
    def test_singleton(self):
        l1 = get_layers()
        l2 = get_layers()
        # Singleton behavior -- both return PromptLayers
        assert isinstance(l1, PromptLayers)
        assert isinstance(l2, PromptLayers)

    def test_get_missing(self):
        layers = PromptLayers()
        result = layers.get("nonexistent_artifact_xyz")
        assert result == ""

    def test_get_meta_missing(self):
        layers = PromptLayers()
        result = layers.get_meta("nonexistent_artifact_xyz")
        assert result == {}

    def test_by_kind_missing(self):
        layers = PromptLayers()
        result = layers.by_kind("nonexistent_kind")
        assert result == []

    def test_stats(self):
        layers = PromptLayers()
        s = layers.stats()
        assert "total" in s
        assert "by_kind" in s

    def test_list_all(self):
        layers = PromptLayers()
        result = layers.list_all()
        assert isinstance(result, dict)
