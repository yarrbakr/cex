"""Tests for changelog_gen.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from changelog_gen import group_by_lp, format_changelog, LP_PATTERN


class TestGroupByLp:
    def test_groups_by_pillar(self):
        commits = [
            {"message": "add knowledge card", "lps": {"P01_knowledge"}},
            {"message": "fix schema", "lps": {"P06_schema"}},
            {"message": "update readme", "lps": set()},
        ]
        groups = group_by_lp(commits)
        assert "P01_knowledge" in groups
        assert "P06_schema" in groups
        assert "_general" in groups

    def test_empty_commits(self):
        assert group_by_lp([]) == {}

    def test_multi_lp_commit(self):
        commits = [
            {"message": "cross-pillar change", "lps": {"P01_knowledge", "P02_model"}},
        ]
        groups = group_by_lp(commits)
        assert "P01_knowledge" in groups
        assert "P02_model" in groups


class TestFormatChangelog:
    def test_basic_format(self):
        groups = {
            "P01_knowledge": ["added kc_test"],
            "_general": ["fixed typo"],
        }
        result = format_changelog(groups, "1.5.0")
        assert "## [1.5.0]" in result
        assert "### P01_knowledge" in result
        assert "### General" in result
        assert "- added kc_test" in result
        assert "- fixed typo" in result

    def test_empty_groups(self):
        result = format_changelog({}, "1.0.0")
        assert "## [1.0.0]" in result


class TestLpPattern:
    def test_matches_pillar(self):
        m = LP_PATTERN.search("N01_intelligence/P01_knowledge/kc_test.md")
        assert m is not None
        assert m.group(1) == "P01_knowledge"

    def test_no_match(self):
        assert LP_PATTERN.search("random/path/file.md") is None
