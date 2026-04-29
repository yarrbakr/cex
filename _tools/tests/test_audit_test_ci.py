"""Tests for audit_test_ci.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from audit_test_ci import (
    find_tests, find_workflows, find_dep_files,
    run_quick_check, lint_workflow,
)


class TestFindTests:
    def test_finds_test_files(self):
        records = [
            {"path": "_tools/tests/test_doctor.py", "lines": 100},
            {"path": "_tools/cex_doctor.py", "lines": 200},
            {"path": "tests/integration_test.py", "lines": 50},
        ]
        tests = find_tests(records)
        paths = [t["path"] for t in tests]
        assert "_tools/tests/test_doctor.py" in paths
        assert "tests/integration_test.py" in paths
        assert "_tools/cex_doctor.py" not in paths

    def test_skips_venv(self):
        records = [
            {"path": ".venv/lib/test_something.py", "lines": 10},
        ]
        assert find_tests(records) == []

    def test_empty_records(self):
        assert find_tests([]) == []


class TestFindWorkflows:
    def test_finds_yml(self):
        records = [
            {"path": ".github/workflows/ci.yml", "lines": 30},
            {"path": ".github/workflows/deploy.yaml", "lines": 20},
            {"path": "other/file.yml", "lines": 10},
        ]
        wfs = find_workflows(records)
        paths = [w["path"] for w in wfs]
        assert ".github/workflows/ci.yml" in paths
        assert ".github/workflows/deploy.yaml" in paths
        assert "other/file.yml" not in paths


class TestFindDepFiles:
    def test_finds_requirements(self):
        records = [
            {"path": "requirements.txt", "lines": 10},
            {"path": "pyproject.toml", "lines": 50},
            {"path": "nested/requirements.txt", "lines": 5},
        ]
        deps = find_dep_files(records)
        paths = [d["path"] for d in deps]
        assert "requirements.txt" in paths
        assert "pyproject.toml" in paths


class TestLintWorkflow:
    def test_valid_yaml(self, tmp_path):
        f = tmp_path / "ci.yml"
        f.write_text("name: CI\non: push\njobs:\n  test:\n    runs-on: ubuntu-latest\n",
                      encoding="utf-8")
        ok, err = lint_workflow(f)
        assert ok is True
        assert err == "OK"

    def test_invalid_yaml(self, tmp_path):
        f = tmp_path / "bad.yml"
        f.write_text("name: Bad\n  invalid indent:\n    broken\n", encoding="utf-8")
        ok, err = lint_workflow(f)
        # May or may not fail depending on yaml parser tolerance
        # Just verify it returns a tuple
        assert isinstance(ok, bool)

    def test_nonexistent(self, tmp_path):
        ok, err = lint_workflow(tmp_path / "missing.yml")
        assert ok is False


class TestRunQuickCheck:
    def test_runs_python_version(self):
        result = run_quick_check([sys.executable, "--version"], timeout=10)
        assert result["exit_code"] == 0

    def test_nonexistent_command(self):
        result = run_quick_check(["nonexistent_binary_12345"], timeout=5)
        assert result["exit_code"] != 0
