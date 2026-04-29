"""Tests for cex_pipeline.py -- Pipeline stages and helpers."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_pipeline import (
    slugify,
    LP_DIRS,
    TYPE_ABBREV,
    capture_from_file,
)


class TestSlugify:
    @pytest.mark.unit
    def test_basic_slug(self):
        assert slugify("Hello World") == "hello_world"

    @pytest.mark.unit
    def test_special_chars(self):
        assert slugify("error-handling & more!") == "error_handling_more"

    @pytest.mark.unit
    def test_leading_trailing_stripped(self):
        result = slugify("  --test-- ")
        assert not result.startswith("_")
        assert not result.endswith("_")

    @pytest.mark.unit
    def test_max_length(self):
        long = "a" * 100
        assert len(slugify(long)) <= 50

    @pytest.mark.unit
    def test_empty_string(self):
        assert slugify("") == ""


class TestLPDirs:
    @pytest.mark.unit
    def test_all_12_pillars(self):
        assert len(LP_DIRS) == 12
        for i in range(1, 13):
            key = f"P{i:02d}"
            assert key in LP_DIRS, f"Missing {key}"

    @pytest.mark.unit
    def test_pillar_dir_names(self):
        assert LP_DIRS["P01"] == "P01_knowledge"
        assert LP_DIRS["P12"] == "P12_orchestration"


class TestTypeAbbrev:
    @pytest.mark.unit
    def test_known_abbreviations(self):
        assert TYPE_ABBREV["knowledge_card"] == "kc"
        assert TYPE_ABBREV["agent"] == "agent"
        assert TYPE_ABBREV["workflow"] == "w"

    @pytest.mark.unit
    def test_all_values_are_strings(self):
        for kind, abbr in TYPE_ABBREV.items():
            assert isinstance(abbr, str), f"{kind} abbreviation is not str"
            assert len(abbr) > 0


class TestCaptureFromFile:
    @pytest.mark.unit
    def test_file_with_frontmatter(self, tmp_path):
        f = tmp_path / "input.md"
        f.write_text(
            "---\nkind: knowledge_card\ntopic: testing\npillar: P01\n---\n\n# Body\n\nContent here.\n",
            encoding="utf-8",
        )
        result = capture_from_file(str(f))
        assert result["type"] == "knowledge_card"
        assert result["pillar"] == "P01"
        assert "Content here" in result["content"]

    @pytest.mark.unit
    def test_file_without_frontmatter(self, tmp_path):
        f = tmp_path / "plain.md"
        f.write_text("# Just a heading\n\nSome text.", encoding="utf-8")
        result = capture_from_file(str(f))
        assert result["type"] == ""
        assert "Some text" in result["content"]

    @pytest.mark.unit
    def test_missing_file_exits(self):
        with pytest.raises(SystemExit):
            capture_from_file("/nonexistent/path/file.md")
