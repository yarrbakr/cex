"""Tests for cex_sanitize.py -- ASCII enforcement for executable code."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_sanitize import (collect_files, fix_file, has_non_ascii,
                           sanitize_char, sanitize_text, scan_file)


class TestHasNonAscii:
    """has_non_ascii detects non-ASCII characters in text."""

    @pytest.mark.unit
    def test_pure_ascii_passes(self):
        assert has_non_ascii("Hello, world! 123 #@$") is False

    @pytest.mark.unit
    def test_empty_string_passes(self):
        assert has_non_ascii("") is False

    @pytest.mark.unit
    def test_em_dash_detected(self):
        assert has_non_ascii("this — that") is True

    @pytest.mark.unit
    def test_smart_quotes_detected(self):
        assert has_non_ascii("“quoted”") is True

    @pytest.mark.unit
    def test_accented_char_detected(self):
        assert has_non_ascii("missão") is True


class TestSanitizeChar:
    """sanitize_char replaces non-ASCII with ASCII equivalents."""

    @pytest.mark.unit
    def test_ascii_unchanged(self):
        assert sanitize_char("A") == "A"
        assert sanitize_char("5") == "5"

    @pytest.mark.unit
    def test_em_dash_to_double_dash(self):
        assert sanitize_char("—") == "--"

    @pytest.mark.unit
    def test_smart_quotes_to_straight(self):
        assert sanitize_char("“") == '"'
        assert sanitize_char("”") == '"'

    @pytest.mark.unit
    def test_accented_a_tilde(self):
        assert sanitize_char("ã") == "a"

    @pytest.mark.unit
    def test_right_arrow(self):
        assert sanitize_char("→") == "->"

    @pytest.mark.unit
    def test_check_mark_emoji(self):
        assert sanitize_char("✅") == "[OK]"


class TestSanitizeText:
    """sanitize_text replaces all non-ASCII in a string."""

    @pytest.mark.unit
    def test_mixed_text(self):
        result = sanitize_text("missão — visão")
        assert result == "missao -- visao"

    @pytest.mark.unit
    def test_pure_ascii_unchanged(self):
        text = "def hello(): return 42"
        assert sanitize_text(text) == text


class TestScanFile:
    """scan_file finds non-ASCII characters in files."""

    @pytest.mark.unit
    def test_clean_file_no_issues(self, tmp_path):
        f = tmp_path / "clean.py"
        f.write_text("# Pure ASCII\nprint('hello')\n", encoding="utf-8")
        issues = scan_file(str(f))
        assert issues == []

    @pytest.mark.unit
    def test_dirty_file_finds_issues(self, tmp_path):
        f = tmp_path / "dirty.py"
        f.write_text("# Smart dash — here\n", encoding="utf-8")
        issues = scan_file(str(f))
        assert len(issues) == 1
        line_num, col, char, codepoint, replacement = issues[0]
        assert line_num == 1
        assert codepoint == 0x2014
        assert replacement == "--"

    @pytest.mark.unit
    def test_empty_file_no_issues(self, tmp_path):
        f = tmp_path / "empty.py"
        f.write_text("", encoding="utf-8")
        issues = scan_file(str(f))
        assert issues == []


class TestFixFile:
    """fix_file replaces non-ASCII in files."""

    @pytest.mark.unit
    def test_fix_replaces_em_dash(self, tmp_path):
        f = tmp_path / "fixme.py"
        f.write_text("x = 'a — b'\n", encoding="utf-8")
        original_count, fixed_count, new_content = fix_file(str(f))
        assert original_count == 1
        assert fixed_count == 1
        assert "--" in new_content
        # Verify file was written
        assert "--" in f.read_text(encoding="utf-8")

    @pytest.mark.unit
    def test_fix_dry_run_does_not_write(self, tmp_path):
        f = tmp_path / "dryrun.py"
        original = "x = '—'\n"
        f.write_text(original, encoding="utf-8")
        _orig, fixed, new_content = fix_file(str(f), dry_run=True)
        assert fixed == 1
        # File should NOT have been modified
        assert f.read_text(encoding="utf-8") == original

    @pytest.mark.unit
    def test_fix_clean_file_returns_zero(self, tmp_path):
        f = tmp_path / "already_clean.py"
        f.write_text("print('hello')\n", encoding="utf-8")
        original_count, fixed_count, _ = fix_file(str(f))
        assert original_count == 0
        assert fixed_count == 0


class TestCollectFiles:
    """collect_files discovers scannable files by extension."""

    @pytest.mark.unit
    def test_collects_py_files(self, tmp_path):
        (tmp_path / "a.py").write_text("pass", encoding="utf-8")
        (tmp_path / "b.md").write_text("# doc", encoding="utf-8")
        (tmp_path / "c.py").write_text("pass", encoding="utf-8")
        files = collect_files(tmp_path)
        names = [f.name for f in files]
        assert "a.py" in names
        assert "c.py" in names
        assert "b.md" not in names  # .md is not in SCAN_EXTENSIONS

    @pytest.mark.unit
    def test_nonexistent_scope_returns_empty(self, tmp_path):
        files = collect_files(tmp_path / "nope")
        assert files == []
