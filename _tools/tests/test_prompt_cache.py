"""Tests for cex_prompt_cache.py -- Builder ISO prompt cache."""
import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_prompt_cache import (
    _iso_hash,
    _max_mtime,
    _parse_frontmatter,
    compile_builder,
    get_cached,
    get_sections,
    list_builder_kinds,
)


class TestImport:
    def test_module_loads(self):
        assert callable(compile_builder)
        assert callable(get_cached)
        assert callable(list_builder_kinds)


class TestParseFrontmatter:
    def test_valid(self):
        raw = "---\nid: test\nkind: agent\n---\n# Body content"
        fm, body = _parse_frontmatter(raw)
        assert fm.get("id") == "test" or fm.get("kind") == "agent"
        assert "Body content" in body

    def test_no_frontmatter(self):
        raw = "just plain text"
        fm, body = _parse_frontmatter(raw)
        assert fm == {}
        assert body == raw


class TestIsoHash:
    def test_deterministic(self, tmp_path):
        f1 = tmp_path / "a.md"
        f1.write_text("content a", encoding="utf-8")
        f2 = tmp_path / "b.md"
        f2.write_text("content b", encoding="utf-8")
        h1 = _iso_hash([f1, f2])
        h2 = _iso_hash([f1, f2])
        assert h1 == h2

    def test_different_content(self, tmp_path):
        f1 = tmp_path / "a.md"
        f1.write_text("aaa", encoding="utf-8")
        f2 = tmp_path / "b.md"
        f2.write_text("bbb", encoding="utf-8")
        h1 = _iso_hash([f1])
        h2 = _iso_hash([f2])
        assert h1 != h2


class TestMaxMtime:
    def test_returns_float(self, tmp_path):
        f = tmp_path / "test.txt"
        f.write_text("test", encoding="utf-8")
        result = _max_mtime([f])
        assert isinstance(result, float)
        assert result > 0

    def test_empty_list(self):
        assert _max_mtime([]) == 0.0


class TestListBuilderKinds:
    def test_returns_list(self):
        kinds = list_builder_kinds()
        assert isinstance(kinds, list)
        # Repo should have builders
        assert len(kinds) > 0

    def test_known_kind(self):
        kinds = list_builder_kinds()
        assert "knowledge-card" in kinds or "agent" in kinds


class TestCompileBuilder:
    def test_nonexistent(self):
        result = compile_builder("nonexistent_kind_xyz")
        assert result is None

    def test_compiles_real_builder(self):
        kinds = list_builder_kinds()
        if kinds:
            result = compile_builder(kinds[0])
            if result:
                assert "kind" in result
                assert "prompt_sections" in result
                assert "total_bytes" in result


class TestGetSections:
    def test_nonexistent_kind(self):
        result = get_sections("nonexistent_xyz_kind")
        assert result == {}

    def test_filter_by_name(self):
        kinds = list_builder_kinds()
        if kinds:
            all_sections = get_sections(kinds[0])
            if all_sections:
                first_name = next(iter(all_sections))
                filtered = get_sections(kinds[0], [first_name])
                assert first_name in filtered
