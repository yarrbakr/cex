"""Tests for cex_seed_enrich.py -- Seed enrichment functions."""

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_seed_enrich as se


class TestParseFrontmatter:
    def test_valid(self):
        text = "---\nid: t1\nkind: kc\n---\nBody here"
        fm_text, body, fm = se.parse_frontmatter(text)
        assert fm["id"] == "t1"
        assert fm["kind"] == "kc"
        assert "Body" in body

    def test_no_frontmatter(self):
        fm_text, body, fm = se.parse_frontmatter("Just text")
        assert fm_text == ""
        assert fm == {}

    def test_multiline_body(self):
        text = "---\nid: x\n---\nLine 1\nLine 2"
        _, body, _ = se.parse_frontmatter(text)
        assert "Line 1" in body
        assert "Line 2" in body


class TestInjectField:
    def test_injects_new_field(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("---\nid: t1\nkind: kc\n---\n# Body\n", encoding="utf-8")
        result = se.inject_field(f, "keywords", ["a", "b"])
        assert result is True
        content = f.read_text(encoding="utf-8")
        assert "keywords: [a, b]" in content

    def test_skips_existing_field(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("---\nid: t1\nkeywords: [x]\n---\n# Body\n", encoding="utf-8")
        result = se.inject_field(f, "keywords", ["a", "b"])
        assert result is False

    def test_dry_run(self, tmp_path):
        f = tmp_path / "test.md"
        original = "---\nid: t1\nkind: kc\n---\n# Body\n"
        f.write_text(original, encoding="utf-8")
        result = se.inject_field(f, "keywords", ["a"], dry_run=True)
        assert result is True
        assert f.read_text(encoding="utf-8") == original

    def test_no_frontmatter(self, tmp_path):
        f = tmp_path / "plain.md"
        f.write_text("# Just text\nNo frontmatter.", encoding="utf-8")
        result = se.inject_field(f, "keywords", ["a"])
        assert result is False

    def test_string_value(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("---\nid: t1\n---\n# Body\n", encoding="utf-8")
        result = se.inject_field(f, "8f", "F6_produce")
        assert result is True
        content = f.read_text(encoding="utf-8")
        assert '8f: "F6_produce"' in content


class TestExtractKeywordsOllama:
    @patch("cex_seed_enrich.ollama_generate")
    def test_parses_json_array(self, mock_gen):
        mock_gen.return_value = '["vector search", "cosine similarity"]'
        # Body must be >= 50 chars to pass the length check
        body = "This is a long enough text about vector embeddings and cosine similarity in RAG systems"
        result = se.extract_keywords_ollama(body)
        assert "vector search" in result
        assert "cosine similarity" in result

    @patch("cex_seed_enrich.ollama_generate")
    def test_empty_response(self, mock_gen):
        mock_gen.return_value = ""
        body = "A" * 60  # pass length check
        result = se.extract_keywords_ollama(body)
        assert result == []

    @patch("cex_seed_enrich.ollama_generate")
    def test_filters_generic_words(self, mock_gen):
        mock_gen.return_value = '["system", "data", "real keyword"]'
        body = "A" * 60  # pass length check
        result = se.extract_keywords_ollama(body)
        assert "system" not in result
        assert "data" not in result

    def test_short_text(self):
        result = se.extract_keywords_ollama("hi")
        assert result == []


class TestFuncTo8F:
    def test_all_functions_mapped(self):
        expected = {"CONSTRAIN", "BECOME", "INJECT", "REASON",
                    "CALL", "PRODUCE", "GOVERN", "COLLABORATE"}
        assert set(se.FUNC_TO_8F.keys()) == expected

    def test_values_format(self):
        for val in se.FUNC_TO_8F.values():
            assert val.startswith("F")
            assert "_" in val


class TestCheckGaps:
    def test_counts_missing(self, tmp_path, monkeypatch):
        # Create test files
        d = tmp_path / "kind-kcs"
        d.mkdir()
        f1 = d / "kc_test1.md"
        f1.write_text("---\nid: t1\nkeywords: [a]\n---\n# T1\n", encoding="utf-8")
        f2 = d / "kc_test2.md"
        f2.write_text("---\nid: t2\n---\n# T2\n", encoding="utf-8")

        monkeypatch.setattr(se, "KC_DIR", d)
        monkeypatch.setattr(se, "BUILDERS_DIR", tmp_path / "no_builders")
        monkeypatch.setattr(se, "NUCLEUS_DIRS", [])

        missing_kw, missing_8f = se.check_gaps("kind-kcs")
        assert missing_kw == 1
