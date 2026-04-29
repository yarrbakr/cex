"""Tests for cex_stats_inject.py -- Dynamic stat counter injection."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_stats_inject as si


class TestFmtComma:
    def test_small_number(self):
        assert si.fmt_comma(42) == "42"

    def test_thousands(self):
        assert si.fmt_comma(3647) == "3,647"

    def test_millions(self):
        assert si.fmt_comma(1234567) == "1,234,567"

    def test_zero(self):
        assert si.fmt_comma(0) == "0"


class TestFmtPlain:
    def test_basic(self):
        assert si.fmt_plain(3647) == "3647"

    def test_zero(self):
        assert si.fmt_plain(0) == "0"


class TestAboveThreshold:
    def test_above(self):
        assert si._above_threshold("100", 90) is True

    def test_below(self):
        assert si._above_threshold("50", 90) is False

    def test_equal(self):
        assert si._above_threshold("90", 90) is True

    def test_comma_formatted(self):
        assert si._above_threshold("1,234", 1000) is True

    def test_invalid(self):
        assert si._above_threshold("abc", 10) is False


class TestComputeStats:
    def test_with_repo_structure(self, tmp_path):
        # Set up minimal repo structure
        cex_dir = tmp_path / ".cex"
        cex_dir.mkdir()
        import json
        kinds = {"kind1": {}, "kind2": {}, "kind3": {}}
        (cex_dir / "kinds_meta.json").write_text(
            json.dumps(kinds), encoding="utf-8"
        )

        agents_dir = tmp_path / ".claude" / "agents"
        agents_dir.mkdir(parents=True)
        (agents_dir / "foo-builder.md").write_text("x", encoding="utf-8")
        (agents_dir / "bar-builder.md").write_text("x", encoding="utf-8")

        builders_dir = tmp_path / "archetypes" / "builders" / "foo-builder"
        builders_dir.mkdir(parents=True)
        (builders_dir / "bld_model_foo.md").write_text("x", encoding="utf-8")

        tools_dir = tmp_path / "_tools"
        tools_dir.mkdir()
        (tools_dir / "cex_test.py").write_text("x", encoding="utf-8")

        stats = si.compute_stats(tmp_path)
        assert stats["KIND_COUNT"] == 3
        assert stats["BUILDER_COUNT"] == 2
        assert stats["ISO_COUNT"] == 1
        assert stats["TOOL_COUNT"] == 1
        assert stats["PILLAR_COUNT"] == 12
        assert stats["NUCLEUS_COUNT"] == 8

    def test_missing_dirs(self, tmp_path):
        stats = si.compute_stats(tmp_path)
        assert stats["KIND_COUNT"] == 0
        assert stats["BUILDER_COUNT"] == 0
        assert stats["PILLAR_COUNT"] == 12


class TestBuildPatterns:
    def test_returns_list(self):
        stats = {
            "KIND_COUNT": 300, "BUILDER_COUNT": 305,
            "ISO_COUNT": 3660, "TOOL_COUNT": 153,
            "PILLAR_COUNT": 12, "NUCLEUS_COUNT": 8,
        }
        patterns = si.build_patterns(stats)
        assert len(patterns) > 0
        for name, pat, fn in patterns:
            assert isinstance(name, str)
            assert hasattr(pat, "search")  # compiled regex

    def test_kind_pattern_matches(self):
        stats = {
            "KIND_COUNT": 300, "BUILDER_COUNT": 305,
            "ISO_COUNT": 3660, "TOOL_COUNT": 153,
            "PILLAR_COUNT": 12, "NUCLEUS_COUNT": 8,
        }
        patterns = si.build_patterns(stats)
        # Find the KIND_COUNT pattern that matches "NNN kinds"
        kind_pats = [(n, p, f) for n, p, f in patterns if n == "KIND_COUNT"]
        assert len(kind_pats) >= 1
        # First pattern should match "250 kinds"
        m = kind_pats[0][1].search("250 kinds")
        assert m is not None


class TestBuildMustachePatterns:
    def test_basic(self):
        stats = {"KIND_COUNT": 300, "TOOL_COUNT": 50}
        patterns = si.build_mustache_patterns(stats)
        assert len(patterns) == 2
        for name, pat, fn in patterns:
            assert "{{" not in name  # name is clean

    def test_replacement(self):
        stats = {"KIND_COUNT": 300}
        patterns = si.build_mustache_patterns(stats)
        name, pat, fn = patterns[0]
        m = pat.search("We have {{KIND_COUNT}} kinds")
        assert m is not None


class TestCollectFiles:
    def test_collects_md_files(self, tmp_path):
        (tmp_path / "test.md").write_text("content", encoding="utf-8")
        (tmp_path / "test.py").write_text("code", encoding="utf-8")
        (tmp_path / "test.html").write_text("<html>", encoding="utf-8")
        files = si.collect_files(tmp_path)
        extensions = {f.suffix for f in files}
        assert ".md" in extensions
        assert ".html" in extensions
        assert ".py" not in extensions

    def test_skips_git_dir(self, tmp_path):
        git_dir = tmp_path / ".git"
        git_dir.mkdir()
        (git_dir / "config.yaml").write_text("x", encoding="utf-8")
        (tmp_path / "readme.md").write_text("x", encoding="utf-8")
        files = si.collect_files(tmp_path)
        assert all(".git" not in str(f) for f in files)

    def test_skips_pycache(self, tmp_path):
        cache = tmp_path / "__pycache__"
        cache.mkdir()
        (cache / "notes.md").write_text("x", encoding="utf-8")
        files = si.collect_files(tmp_path)
        assert all("__pycache__" not in str(f) for f in files)


class TestRunCheck:
    def test_fresh_counts(self, tmp_path):
        (tmp_path / "test.md").write_text(
            "We have 300 kinds and 305 builders", encoding="utf-8"
        )
        stats = {
            "KIND_COUNT": 300, "BUILDER_COUNT": 305,
            "ISO_COUNT": 3660, "TOOL_COUNT": 153,
            "PILLAR_COUNT": 12, "NUCLEUS_COUNT": 8,
        }
        stale = si.run_check(tmp_path, stats)
        assert stale == 0

    def test_stale_counts(self, tmp_path):
        (tmp_path / "test.md").write_text(
            "We have 200 kinds available", encoding="utf-8"
        )
        stats = {
            "KIND_COUNT": 300, "BUILDER_COUNT": 305,
            "ISO_COUNT": 3660, "TOOL_COUNT": 153,
            "PILLAR_COUNT": 12, "NUCLEUS_COUNT": 8,
        }
        stale = si.run_check(tmp_path, stats)
        assert stale >= 1


class TestRunFix:
    def test_fixes_stale(self, tmp_path):
        md_file = tmp_path / "test.md"
        md_file.write_text("We have 200 kinds available", encoding="utf-8")
        stats = {
            "KIND_COUNT": 300, "BUILDER_COUNT": 305,
            "ISO_COUNT": 3660, "TOOL_COUNT": 153,
            "PILLAR_COUNT": 12, "NUCLEUS_COUNT": 8,
        }
        fixes = si.run_fix(tmp_path, stats, dry_run=False)
        assert fixes >= 1
        content = md_file.read_text(encoding="utf-8")
        assert "300 kinds" in content

    def test_dry_run_no_write(self, tmp_path):
        md_file = tmp_path / "test.md"
        md_file.write_text("We have 200 kinds available", encoding="utf-8")
        stats = {
            "KIND_COUNT": 300, "BUILDER_COUNT": 305,
            "ISO_COUNT": 3660, "TOOL_COUNT": 153,
            "PILLAR_COUNT": 12, "NUCLEUS_COUNT": 8,
        }
        fixes = si.run_fix(tmp_path, stats, dry_run=True)
        assert fixes >= 1
        # Original file unchanged
        content = md_file.read_text(encoding="utf-8")
        assert "200 kinds" in content
