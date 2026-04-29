"""Tests for cex_research.py -- Research prompt generator."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_research as res


class TestSlugify:
    def test_basic(self):
        assert res.slugify("chunking") == "chunking"

    def test_spaces(self):
        assert res.slugify("RAG Strategies") == "rag_strategies"

    def test_special_chars(self):
        assert res.slugify("eval & test!") == "eval_test"

    def test_leading_trailing(self):
        assert res.slugify("  hello world  ") == "hello_world"

    def test_empty(self):
        assert res.slugify("") == ""


class TestLoadIndex:
    def test_missing_file(self, monkeypatch, tmp_path):
        monkeypatch.setattr(res, "INDEX_PATH", tmp_path / "nonexistent.yaml")
        idx = res.load_index()
        assert "version" in idx
        assert "sources" in idx

    def test_existing_file(self, monkeypatch, tmp_path):
        index_file = tmp_path / "index.yaml"
        index_file.write_text("version: '2.0'\nsources:\n  src_foo:\n    path: foo\n",
                              encoding="utf-8")
        monkeypatch.setattr(res, "INDEX_PATH", index_file)
        idx = res.load_index()
        assert idx["version"] == "2.0"
        assert "src_foo" in idx["sources"]


class TestSaveIndex:
    def test_writes_yaml(self, monkeypatch, tmp_path):
        index_file = tmp_path / "sub" / "index.yaml"
        monkeypatch.setattr(res, "INDEX_PATH", index_file)
        res.save_index({"version": "1.0", "sources": {}})
        assert index_file.exists()
        content = index_file.read_text(encoding="utf-8")
        assert "version" in content


class TestBuildPrompt:
    def test_contains_topic(self):
        prompt = res.build_prompt("chunking", ["langchain"], res.DEFAULT_CATEGORIES)
        assert "chunking" in prompt

    def test_contains_sources(self):
        prompt = res.build_prompt("eval", ["ragas", "deepeval"], res.DEFAULT_CATEGORIES)
        assert "ragas" in prompt
        assert "deepeval" in prompt

    def test_contains_categories(self):
        prompt = res.build_prompt("foo", ["bar"], ["Cat1", "Cat2"])
        assert "Cat1" in prompt
        assert "Cat2" in prompt


class TestBuildSourceScaffold:
    def test_returns_string(self):
        scaffold = res.build_source_scaffold("eval", ["ragas", "deepeval"],
                                             res.DEFAULT_CATEGORIES)
        assert isinstance(scaffold, str)
        assert len(scaffold) > 0

    def test_contains_table_header(self):
        scaffold = res.build_source_scaffold("test", ["src1"], ["Cat1"])
        assert "Term" in scaffold
        assert "Category" in scaffold

    def test_has_sections_per_source(self):
        scaffold = res.build_source_scaffold("test", ["src1", "src2"], ["Cat1"])
        # Two sources means two table sections separated by ---
        assert scaffold.count("_TODO_") == 2


class TestUpdateIndex:
    def test_registers_source(self, monkeypatch, tmp_path):
        index_file = tmp_path / "index.yaml"
        monkeypatch.setattr(res, "INDEX_PATH", index_file)
        key = res.update_index("chunking", "chunking", ["langchain"], 5)
        assert key == "src_chunking"
        idx = res.load_index()
        assert "src_chunking" in idx["sources"]
        assert idx["sources"]["src_chunking"]["size_kb"] == 5


class TestConstants:
    def test_default_categories(self):
        assert len(res.DEFAULT_CATEGORIES) >= 4
        assert "Core Concept" in res.DEFAULT_CATEGORIES

    def test_research_prompt_template(self):
        assert "{topic}" in res.RESEARCH_PROMPT
        assert "{sources_list}" in res.RESEARCH_PROMPT
