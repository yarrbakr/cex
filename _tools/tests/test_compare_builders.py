"""Tests for compare_builders.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from compare_builders import (
    extract_headers, lcs_length, structural_similarity,
    field_coverage, content_similarity, size_delta,
    file_verdict, builder_verdict, tokenize,
    extract_frontmatter_fields, match_files, compare,
    THRESHOLDS,
)


class TestExtractHeaders:
    def test_basic(self):
        text = "# Title\n## Section A\n## Section B\n### Sub\n"
        headers = extract_headers(text)
        assert headers == ["section a", "section b"]

    def test_no_headers(self):
        assert extract_headers("Just text") == []


class TestLcsLength:
    def test_identical(self):
        assert lcs_length(["a", "b", "c"], ["a", "b", "c"]) == 3

    def test_partial(self):
        assert lcs_length(["a", "b", "c"], ["a", "c"]) == 2

    def test_empty(self):
        assert lcs_length([], ["a"]) == 0


class TestStructuralSimilarity:
    def test_identical(self):
        text = "## A\n## B\n## C\n"
        assert structural_similarity(text, text) == 100.0

    def test_no_headers_in_orig(self):
        assert structural_similarity("no headers", "## A\n") == 100.0

    def test_partial_match(self):
        orig = "## A\n## B\n## C\n## D\n"
        gen = "## A\n## C\n"
        score = structural_similarity(orig, gen)
        assert 40 <= score <= 60  # 2/4 = 50%


class TestContentSimilarity:
    def test_identical(self):
        text = "---\nid: x\n---\nSome content here with words"
        assert content_similarity(text, text) == 1.0

    def test_different(self):
        a = "---\nid: x\n---\nalpha bravo charlie"
        b = "---\nid: y\n---\ndelta echo foxtrot"
        sim = content_similarity(a, b)
        assert sim < 0.3

    def test_both_empty(self):
        assert content_similarity("", "") == 1.0


class TestSizeDelta:
    def test_same_size(self, tmp_path):
        a = tmp_path / "a.md"
        b = tmp_path / "b.md"
        a.write_text("hello world", encoding="utf-8")
        b.write_text("hello world", encoding="utf-8")
        assert size_delta(a, b) == 0.0

    def test_different_size(self, tmp_path):
        a = tmp_path / "a.md"
        b = tmp_path / "b.md"
        a.write_text("x" * 100, encoding="utf-8")
        b.write_text("x" * 150, encoding="utf-8")
        assert size_delta(a, b) == 50.0


class TestFileVerdict:
    def test_all_pass(self):
        metrics = {"structural": 90.0, "fields": 95.0,
                   "content": 0.8, "size_delta": 10.0}
        assert file_verdict(metrics) == "PASS"

    def test_fail(self):
        metrics = {"structural": 50.0, "fields": 50.0,
                   "content": 0.3, "size_delta": 50.0}
        assert file_verdict(metrics) == "FAIL"


class TestBuilderVerdict:
    def test_all_pass(self):
        assert builder_verdict(["PASS"] * 13) == "PASS"

    def test_many_fails(self):
        assert builder_verdict(["FAIL"] * 5 + ["PASS"] * 8) == "FAIL"


class TestCompare:
    def test_identical_dirs(self, tmp_path):
        orig = tmp_path / "orig"
        gen = tmp_path / "gen"
        orig.mkdir()
        gen.mkdir()
        content = "---\nid: test\n---\n## A\nContent here.\n"
        (orig / "bld_manifest_test.md").write_text(content, encoding="utf-8")
        (gen / "bld_manifest_test.md").write_text(content, encoding="utf-8")
        result = compare(orig, gen)
        assert result["verdict"] in ("PASS", "WARN")
        assert result["summary"]["total_files"] == 1

    def test_missing_generated(self, tmp_path):
        orig = tmp_path / "orig"
        gen = tmp_path / "gen"
        orig.mkdir()
        gen.mkdir()
        (orig / "bld_schema_test.md").write_text("## Schema\n", encoding="utf-8")
        result = compare(orig, gen)
        assert result["summary"]["missing"] == 1
