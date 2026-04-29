"""Tests for cex_seed_heuristic.py -- Heuristic seed scoring functions."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_seed_heuristic as sh


class TestParseFrontmatter:
    def test_valid(self):
        fm, body = sh.parse_frontmatter("---\nid: t\nkind: kc\n---\nBody")
        assert fm["id"] == "t"
        assert "Body" in body

    def test_no_frontmatter(self):
        fm, body = sh.parse_frontmatter("No frontmatter here")
        assert fm == {}
        assert "No frontmatter" in body


class TestExtractKeywordsHeuristic:
    def test_from_tags(self):
        fm = {"tags": "retrieval, augmented, generation"}
        body = "Some body text about vector databases."
        keywords = sh.extract_keywords_heuristic(fm, body)
        assert any("retrieval" in kw for kw in keywords)

    def test_from_backticks(self):
        fm = {}
        body = "Use `vector_database` and `embedding_model` for search."
        keywords = sh.extract_keywords_heuristic(fm, body)
        assert any("vector_database" in kw for kw in keywords)

    def test_from_purpose(self):
        # Phrase must be 2-4 words, > 5 chars, and not in STOP_WORDS
        fm = {"purpose": "semantic search engine"}
        body = "Body text here."
        keywords = sh.extract_keywords_heuristic(fm, body)
        # "semantic search engine" is 3 words, 22 chars -> passes filter
        assert any("semantic search" in kw for kw in keywords)

    def test_max_10_keywords(self):
        fm = {"tags": "a, b, c, d, e, f, g, h, i, j, k, l, m"}
        body = "`term1` `term2` `term3` `term4` `term5` `term6` " * 5
        keywords = sh.extract_keywords_heuristic(fm, body)
        assert len(keywords) <= 10

    def test_stop_words_excluded(self):
        fm = {}
        body = "The system data file code type that should not appear."
        keywords = sh.extract_keywords_heuristic(fm, body)
        for kw in keywords:
            assert kw not in sh.STOP_WORDS

    def test_kind_as_keyword(self):
        fm = {"kind": "circuit_breaker"}
        body = "Implementation of resilience patterns."
        keywords = sh.extract_keywords_heuristic(fm, body)
        assert any("circuit breaker" in kw for kw in keywords)


class TestInjectField:
    def test_injects(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("---\nid: t1\n---\n# Body\n", encoding="utf-8")
        result = sh.inject_field(f, "keywords", ["x", "y"])
        assert result is True
        assert "keywords: [x, y]" in f.read_text(encoding="utf-8")

    def test_skips_existing(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("---\nid: t1\nkeywords: [old]\n---\n# Body\n", encoding="utf-8")
        result = sh.inject_field(f, "keywords", ["new"])
        assert result is False

    def test_dry_run(self, tmp_path):
        f = tmp_path / "test.md"
        original = "---\nid: t1\n---\n# Body\n"
        f.write_text(original, encoding="utf-8")
        result = sh.inject_field(f, "keywords", ["x"], dry_run=True)
        assert result is True
        assert f.read_text(encoding="utf-8") == original


class TestCheckGaps:
    def test_counts(self, tmp_path, monkeypatch):
        d = tmp_path / "kcs"
        d.mkdir()
        (d / "kc_a.md").write_text("---\nid: a\nkeywords: [x]\n---\n", encoding="utf-8")
        (d / "kc_b.md").write_text("---\nid: b\n---\n", encoding="utf-8")
        monkeypatch.setattr(sh, "KC_DIR", d)
        monkeypatch.setattr(sh, "BUILDERS_DIR", tmp_path / "no")
        monkeypatch.setattr(sh, "NUCLEUS_DIRS", [])
        missing = sh.check_gaps("kind-kcs")
        assert missing == 1
