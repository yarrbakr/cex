"""Tests for audit_codex_review.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from audit_codex_review import check_sentinel, line_count, review_nucleus, EXPECTED


class TestCheckSentinel:
    def test_sentinel_present(self, tmp_path):
        f = tmp_path / "report.md"
        f.write_text("# Report\n\nDOC_ALIGNMENT_PASS\n", encoding="utf-8")
        assert check_sentinel(f, "DOC_ALIGNMENT_PASS") is True

    def test_sentinel_absent(self, tmp_path):
        f = tmp_path / "report.md"
        f.write_text("# Report\n\nNo sentinel here.\n", encoding="utf-8")
        assert check_sentinel(f, "DOC_ALIGNMENT_PASS") is False

    def test_nonexistent_file(self, tmp_path):
        assert check_sentinel(tmp_path / "missing.md", "PASS") is False


class TestLineCount:
    def test_counts_lines(self, tmp_path):
        f = tmp_path / "file.md"
        f.write_text("line1\nline2\nline3\n", encoding="utf-8")
        assert line_count(f) == 3

    def test_empty_file(self, tmp_path):
        f = tmp_path / "empty.md"
        f.write_text("", encoding="utf-8")
        assert line_count(f) == 0

    def test_nonexistent(self, tmp_path):
        assert line_count(tmp_path / "nope.md") == 0


class TestExpectedConfig:
    def test_all_nuclei_present(self):
        assert "n01" in EXPECTED
        assert "n03" in EXPECTED
        assert "n04" in EXPECTED
        assert "n05" in EXPECTED

    def test_each_has_required_keys(self):
        for nuc, spec in EXPECTED.items():
            assert "deliverables" in spec, f"{nuc} missing deliverables"
            assert "sentinel" in spec, f"{nuc} missing sentinel"
            assert "min_lines" in spec, f"{nuc} missing min_lines"
