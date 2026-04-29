"""Tests for cex_hygiene.py -- Artifact CRUD hygiene scanner."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_hygiene import (
    Issue,
    ScanResult,
    rule_r01_temp_files,
    rule_r02_empty_dirs,
    rule_r03_nested_duplicates,
    USER_PROJECT_RE,
    NUCLEUS_RE,
    PILLAR_RE,
    TASK_FILE_RE,
)


class TestIssue:
    @pytest.mark.unit
    def test_to_dict(self):
        i = Issue(
            rule_id="R01", rule_name="TEMP_FILES",
            path="tmp_test.txt", action="DELETE",
            reason="Temp file in root",
        )
        d = i.to_dict()
        assert d["rule"] == "R01"
        assert d["action"] == "DELETE"
        assert d["path"] == "tmp_test.txt"

    @pytest.mark.unit
    def test_all_fields_in_dict(self):
        i = Issue("R02", "EMPTY_DIRS", "some/path", "WARN", "empty")
        d = i.to_dict()
        assert set(d.keys()) == {"rule", "rule_name", "path", "action", "reason"}


class TestScanResult:
    @pytest.mark.unit
    def test_counts(self):
        sr = ScanResult(issues=[
            Issue("R01", "A", "p1", "DELETE", "r"),
            Issue("R02", "B", "p2", "ARCHIVE", "r"),
            Issue("R03", "C", "p3", "WARN", "r"),
            Issue("R04", "D", "p4", "SKIP", "r"),
        ])
        assert sr.critical_count == 2
        assert sr.warn_count == 1
        assert sr.skip_count == 1

    @pytest.mark.unit
    def test_empty_result(self):
        sr = ScanResult()
        assert sr.critical_count == 0
        assert sr.warn_count == 0

    @pytest.mark.unit
    def test_by_rule(self):
        sr = ScanResult(issues=[
            Issue("R01", "A", "p1", "DELETE", "r"),
            Issue("R01", "A", "p2", "DELETE", "r"),
            Issue("R02", "B", "p3", "WARN", "r"),
        ])
        grouped = sr.by_rule()
        assert len(grouped["R01"]) == 2
        assert len(grouped["R02"]) == 1

    @pytest.mark.unit
    def test_to_dict(self):
        sr = ScanResult(issues=[
            Issue("R01", "A", "p1", "DELETE", "r"),
        ])
        d = sr.to_dict()
        assert d["total"] == 1
        assert d["critical"] == 1


class TestRuleR01TempFiles:
    @pytest.mark.unit
    def test_detects_temp_files(self, tmp_path):
        (tmp_path / "_tmp_test.txt").write_text("temp", encoding="utf-8")
        (tmp_path / "tmp_data.csv").write_text("data", encoding="utf-8")
        issues = rule_r01_temp_files(tmp_path)
        assert len(issues) == 2
        assert all(i.action == "DELETE" for i in issues)

    @pytest.mark.unit
    def test_no_temp_files(self, tmp_path):
        (tmp_path / "real_file.md").write_text("content", encoding="utf-8")
        issues = rule_r01_temp_files(tmp_path)
        assert len(issues) == 0


class TestRuleR02EmptyDirs:
    @pytest.mark.unit
    def test_detects_empty_dir(self, tmp_path):
        (tmp_path / "empty_dir").mkdir()
        issues = rule_r02_empty_dirs(tmp_path)
        assert any(i.rule_id == "R02" for i in issues)

    @pytest.mark.unit
    def test_skips_git_dirs(self, tmp_path):
        (tmp_path / ".git" / "objects").mkdir(parents=True)
        issues = rule_r02_empty_dirs(tmp_path)
        git_issues = [i for i in issues if ".git" in i.path]
        assert len(git_issues) == 0


class TestRuleR03NestedDuplicates:
    @pytest.mark.unit
    def test_detects_nested_duplicate(self, tmp_path):
        outer = tmp_path / "N01_intelligence"
        inner = outer / "N01_intelligence"
        inner.mkdir(parents=True)
        issues = rule_r03_nested_duplicates(tmp_path)
        assert any(i.rule_id == "R03" for i in issues)


class TestRegexPatterns:
    @pytest.mark.unit
    def test_user_project_re(self):
        assert USER_PROJECT_RE.search("pet shop online")
        assert USER_PROJECT_RE.search("landing page para clinica")
        assert not USER_PROJECT_RE.search("knowledge card about python")

    @pytest.mark.unit
    def test_nucleus_re(self):
        assert NUCLEUS_RE.match("N01_intelligence")
        assert NUCLEUS_RE.match("N07_admin")
        assert not NUCLEUS_RE.match("P01_knowledge")

    @pytest.mark.unit
    def test_pillar_re(self):
        assert PILLAR_RE.match("P01_knowledge")
        assert PILLAR_RE.match("P12_orchestration")
        assert not PILLAR_RE.match("P13_invalid")
        assert not PILLAR_RE.match("N01_intelligence")

    @pytest.mark.unit
    def test_task_file_re(self):
        assert TASK_FILE_RE.match("n01_task.md")
        assert TASK_FILE_RE.match("n07_task.md")
        assert not TASK_FILE_RE.match("n08_task.md")
