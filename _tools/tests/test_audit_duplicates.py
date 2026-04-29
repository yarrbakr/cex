"""Tests for audit_duplicates.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from audit_duplicates import (
    shingles, jaccard, md_body, py_function_hashes,
)


class TestShingles:
    def test_basic_shingles(self):
        text = "one two three four five six"
        result = shingles(text, k=5)
        assert len(result) == 2
        assert "one two three four five" in result

    def test_short_text(self):
        result = shingles("one two", k=5)
        assert len(result) == 1

    def test_empty_text(self):
        assert shingles("", k=5) == set()


class TestJaccard:
    def test_identical_sets(self):
        s = {"a", "b", "c"}
        assert jaccard(s, s) == 1.0

    def test_disjoint_sets(self):
        assert jaccard({"a", "b"}, {"c", "d"}) == 0.0

    def test_partial_overlap(self):
        a = {"a", "b", "c"}
        b = {"b", "c", "d"}
        # intersection=2, union=4
        assert jaccard(a, b) == 0.5

    def test_empty_sets(self):
        assert jaccard(set(), set()) == 0.0
        assert jaccard({"a"}, set()) == 0.0


class TestMdBody:
    def test_strips_frontmatter(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("---\nid: test\n---\n# Body\nContent here.\n", encoding="utf-8")
        body = md_body(f)
        assert "body" in body
        assert "id:" not in body

    def test_nonexistent_file(self, tmp_path):
        assert md_body(tmp_path / "missing.md") == ""


class TestPyFunctionHashes:
    def test_extracts_functions(self, tmp_path):
        f = tmp_path / "sample.py"
        code = '''
def long_function(a, b, c):
    """A function with enough body text to pass the 50-char threshold."""
    result = a + b + c
    data = {"key": "value", "other": result}
    return data

def short(x):
    return x
'''
        f.write_text(code, encoding="utf-8")
        results = py_function_hashes(f)
        # Only long_function should appear (short is < 50 chars body)
        names = [r[0] for r in results]
        assert "long_function" in names

    def test_syntax_error(self, tmp_path):
        f = tmp_path / "bad.py"
        f.write_text("def broken(\n", encoding="utf-8")
        assert py_function_hashes(f) == []
