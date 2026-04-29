"""Tests for cex_media_produce.py -- media production pipeline."""

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_media_produce


class TestImport:
    @pytest.mark.unit
    def test_importable(self):
        assert hasattr(cex_media_produce, "render_template")
        assert hasattr(cex_media_produce, "resolve_concept")
        assert hasattr(cex_media_produce, "strip_frontmatter")


class TestRenderTemplate:
    @pytest.mark.unit
    def test_simple_substitution(self):
        tpl = "Hello {{name}}, welcome to {{place}}."
        result = cex_media_produce.render_template(tpl, {"name": "Alice", "place": "CEX"})
        assert result == "Hello Alice, welcome to CEX."

    @pytest.mark.unit
    def test_conditional_section_true(self):
        tpl = "{{#show_detail}}Details here{{/show_detail}}"
        result = cex_media_produce.render_template(tpl, {"show_detail": True})
        assert "Details here" in result

    @pytest.mark.unit
    def test_conditional_section_false(self):
        tpl = "Before{{#show_detail}}Details{{/show_detail}}After"
        result = cex_media_produce.render_template(tpl, {"show_detail": ""})
        assert result == "BeforeAfter"

    @pytest.mark.unit
    def test_missing_var(self):
        tpl = "Hello {{name}}"
        result = cex_media_produce.render_template(tpl, {"name": None})
        assert result == "Hello "


class TestStripFrontmatter:
    @pytest.mark.unit
    def test_with_frontmatter(self):
        text = "---\nid: test\nkind: kc\n---\n\nBody content."
        result = cex_media_produce.strip_frontmatter(text)
        assert result == "Body content."

    @pytest.mark.unit
    def test_without_frontmatter(self):
        text = "# Just a heading\n\nBody."
        result = cex_media_produce.strip_frontmatter(text)
        assert result == text


class TestResolveConcept:
    @pytest.mark.unit
    def test_known_concept(self):
        key, ctype, desc = cex_media_produce.resolve_concept("8f_pipeline")
        assert ctype == "pipeline"
        assert "F1" in desc or "8" in desc

    @pytest.mark.unit
    def test_nucleus_concept(self):
        key, ctype, desc = cex_media_produce.resolve_concept("n03")
        assert ctype == "nucleus"

    @pytest.mark.unit
    def test_unknown_concept(self):
        key, ctype, desc = cex_media_produce.resolve_concept("xyzzy_unknown")
        assert ctype == "concept"


class TestResolveLocale:
    @pytest.mark.unit
    def test_english(self):
        result = cex_media_produce.resolve_locale({}, "en")
        assert "English" in result

    @pytest.mark.unit
    def test_ptbr(self):
        result = cex_media_produce.resolve_locale({}, "pt-br")
        assert "portugues" in result.lower() or "brasileiro" in result.lower()

    @pytest.mark.unit
    def test_unknown_lang(self):
        result = cex_media_produce.resolve_locale({}, "de")
        assert result == ""


class TestExtractLensMappings:
    @pytest.mark.unit
    def test_with_table(self):
        content = "## Mappings\n| CEX | Factory |\n|---|---|\n| Kind | Part |\n"
        result = cex_media_produce._extract_lens_mappings(content, "8f")
        assert "|" in result

    @pytest.mark.unit
    def test_empty_content(self):
        result = cex_media_produce._extract_lens_mappings("", "8f")
        assert result == ""

    @pytest.mark.unit
    def test_none_content(self):
        result = cex_media_produce._extract_lens_mappings(None, "8f")
        assert result == ""
