"""Tests for cex_source_harvester.py -- Repo-wide source reference extractor."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_source_harvester import (
    _fuzzy_dup,
    _levenshtein,
    _name_from_url,
    canonical_url,
    classify_url,
    harvest,
    is_skip_url,
    scan_file,
    url_domain,
)


class TestImport:
    def test_module_loads(self):
        assert callable(harvest)
        assert callable(scan_file)
        assert callable(classify_url)


class TestCanonicalUrl:
    def test_strips_trailing_slash(self):
        assert canonical_url("https://example.com/") == "https://example.com"

    def test_strips_fragment(self):
        assert canonical_url("https://example.com#section") == "https://example.com"

    def test_strips_utm(self):
        result = canonical_url("https://example.com?utm_source=test&other=1")
        assert "utm_source" not in result

    def test_lowercase_domain(self):
        result = canonical_url("https://EXAMPLE.COM/Path")
        assert "example.com" in result
        assert "/Path" in result


class TestUrlDomain:
    def test_basic(self):
        assert url_domain("https://example.com/path") == "example.com"

    def test_with_www(self):
        assert url_domain("https://www.example.com") == "www.example.com"

    def test_empty(self):
        assert url_domain("") == ""


class TestIsSkipUrl:
    def test_shields(self):
        assert is_skip_url("https://img.shields.io/badge/test") is True

    def test_localhost(self):
        assert is_skip_url("http://localhost") is True

    def test_valid_url(self):
        assert is_skip_url("https://github.com/org/repo") is False


class TestClassifyUrl:
    def test_github(self):
        assert classify_url("https://github.com/org/repo") == "github"

    def test_arxiv(self):
        assert classify_url("https://arxiv.org/abs/1234.5678") == "arxiv"

    def test_w3c(self):
        assert classify_url("https://www.w3.org/TR/webauthn") == "w3c"

    def test_generic(self):
        assert classify_url("https://example.com") == "website"

    def test_huggingface(self):
        assert classify_url("https://huggingface.co/org/model") == "huggingface"


class TestLevenshtein:
    def test_identical(self):
        assert _levenshtein("hello", "hello") == 0

    def test_one_edit(self):
        assert _levenshtein("hello", "hallo") == 1

    def test_empty(self):
        assert _levenshtein("", "abc") == 3
        assert _levenshtein("abc", "") == 3

    def test_both_empty(self):
        assert _levenshtein("", "") == 0


class TestFuzzyDup:
    def test_exact_dup(self):
        assert _fuzzy_dup("https://example.com", {"https://example.com"}) is True

    def test_not_dup(self):
        assert _fuzzy_dup("https://example.com", {"https://other.com/different"}) is False

    def test_close_match(self):
        seen = {"https://github.com/org/repo-v1"}
        assert _fuzzy_dup("https://github.com/org/repo-v2", seen, threshold=5) is True


class TestNameFromUrl:
    def test_github(self):
        name = _name_from_url("https://github.com/org/repo", "github")
        assert "org" in name or "repo" in name

    def test_generic(self):
        name = _name_from_url("https://example.com/docs", "website")
        assert len(name) > 0


class TestScanFile:
    def test_finds_urls(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("See https://github.com/org/repo for details.", encoding="utf-8")
        results = scan_file(f)
        assert len(results) >= 1
        assert results[0][0] == "github"

    def test_skips_bad_urls(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("Visit https://img.shields.io/badge/x", encoding="utf-8")
        results = scan_file(f)
        assert len(results) == 0

    def test_empty_file(self, tmp_path):
        f = tmp_path / "empty.md"
        f.write_text("", encoding="utf-8")
        assert scan_file(f) == []
