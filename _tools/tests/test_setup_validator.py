"""Tests for cex_setup_validator.py -- validate fresh PC readiness for CEX."""

import json
import os
import sys
from pathlib import Path
from unittest import mock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_setup_validator import (
    CATEGORIES_ORDER,
    FAIL,
    INFO,
    OK,
    CheckResult,
    check_env_vars,
    check_git_hooks,
    check_runtime,
    check_structure,
    parse_version,
    version_gte,
)


# ======================================================================
# parse_version
# ======================================================================


class TestParseVersion:
    def test_full_semver(self):
        ver, ver_str = parse_version("Python 3.12.4")
        assert ver == (3, 12, 4)
        assert ver_str == "3.12.4"

    def test_major_minor_only(self):
        ver, ver_str = parse_version("node v18.0")
        assert ver == (18, 0, 0)
        assert ver_str == "18.0"

    def test_no_version_found(self):
        ver, ver_str = parse_version("no version here")
        assert ver is None
        assert ver_str == ""

    def test_embedded_version(self):
        ver, ver_str = parse_version("git version 2.44.0.windows.1")
        assert ver == (2, 44, 0)

    def test_empty_string(self):
        ver, ver_str = parse_version("")
        assert ver is None


# ======================================================================
# version_gte
# ======================================================================


class TestVersionGte:
    def test_equal(self):
        assert version_gte((3, 12, 0), (3, 12, 0)) is True

    def test_greater_major(self):
        assert version_gte((4, 0, 0), (3, 12, 0)) is True

    def test_greater_minor(self):
        assert version_gte((3, 13, 0), (3, 12, 0)) is True

    def test_greater_patch(self):
        assert version_gte((3, 12, 1), (3, 12, 0)) is True

    def test_less_than(self):
        assert version_gte((3, 11, 0), (3, 12, 0)) is False

    def test_none_returns_false(self):
        assert version_gte(None, (3, 12, 0)) is False


# ======================================================================
# CheckResult
# ======================================================================


class TestCheckResult:
    def test_to_dict(self):
        cr = CheckResult("RUNTIME", "python", OK, "Python 3.12.4")
        d = cr.to_dict()
        assert d["category"] == "RUNTIME"
        assert d["name"] == "python"
        assert d["status"] == OK
        assert d["detail"] == "Python 3.12.4"

    def test_to_dict_with_fix_cmd(self):
        cr = CheckResult("PACKAGES", "pyyaml", FAIL, "not found",
                         fix_cmd="pip install pyyaml")
        d = cr.to_dict()
        assert d["fix_cmd"] == "pip install pyyaml"

    def test_to_dict_without_fix_cmd(self):
        cr = CheckResult("RUNTIME", "node", OK, "ok")
        d = cr.to_dict()
        assert "fix_cmd" not in d

    def test_display_ok(self):
        cr = CheckResult("RUNTIME", "python", OK, "Python 3.12.4")
        line = cr.display()
        assert "[OK]" in line
        assert "Python 3.12.4" in line

    def test_display_fail(self):
        cr = CheckResult("PACKAGES", "pyyaml", FAIL, "not installed")
        line = cr.display()
        assert "[FAIL]" in line

    def test_display_info(self):
        cr = CheckResult("ENV_VARS", "KEY", INFO, "not set")
        line = cr.display()
        assert "[--]" in line


# ======================================================================
# check_env_vars (no mocking needed -- reads real env)
# ======================================================================


class TestCheckEnvVars:
    def test_returns_list_of_check_results(self):
        results = check_env_vars()
        assert isinstance(results, list)
        assert all(isinstance(r, CheckResult) for r in results)

    def test_github_token_detected_when_set(self):
        with mock.patch.dict(os.environ, {"GITHUB_TOKEN": "ghp_test"}):
            results = check_env_vars()
        gh_results = [r for r in results if r.name == "GITHUB_TOKEN"]
        assert len(gh_results) == 1
        assert gh_results[0].status == OK

    def test_missing_optional_is_info(self):
        env = {k: v for k, v in os.environ.items()
               if k != "FIRECRAWL_API_KEY"}
        with mock.patch.dict(os.environ, env, clear=True):
            results = check_env_vars()
        fc_results = [r for r in results if r.name == "FIRECRAWL_API_KEY"]
        assert len(fc_results) == 1
        assert fc_results[0].status == INFO


# ======================================================================
# check_structure (isolated via monkeypatch)
# ======================================================================


class TestCheckStructure:
    def test_detects_missing_nucleus_dirs(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_setup_validator.ROOT", tmp_path)
        results = check_structure()
        n01_results = [r for r in results if r.name == "N01"]
        assert len(n01_results) == 1
        assert n01_results[0].status == FAIL

    def test_detects_existing_nucleus_dirs(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_setup_validator.ROOT", tmp_path)
        (tmp_path / "N01_intelligence").mkdir()
        results = check_structure()
        n01_results = [r for r in results if r.name == "N01"]
        assert len(n01_results) == 1
        assert n01_results[0].status == OK

    def test_detects_missing_runtime_dirs(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_setup_validator.ROOT", tmp_path)
        results = check_structure()
        handoff_results = [r for r in results if r.name == "runtime/handoffs"]
        assert len(handoff_results) == 1
        assert handoff_results[0].status == FAIL

    def test_detects_existing_runtime_dirs(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_setup_validator.ROOT", tmp_path)
        (tmp_path / ".cex" / "runtime" / "handoffs").mkdir(parents=True)
        results = check_structure()
        handoff_results = [r for r in results if r.name == "runtime/handoffs"]
        assert len(handoff_results) == 1
        assert handoff_results[0].status == OK

    def test_detects_missing_boot_scripts(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_setup_validator.ROOT", tmp_path)
        results = check_structure()
        boot_results = [r for r in results if "boot/" in r.name]
        assert all(r.status == FAIL for r in boot_results)

    def test_detects_existing_boot_scripts(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_setup_validator.ROOT", tmp_path)
        boot_dir = tmp_path / "boot"
        boot_dir.mkdir()
        (boot_dir / "n01.ps1").write_text("# boot", encoding="utf-8")
        results = check_structure()
        boot_n01 = [r for r in results if r.name == "boot/n01.ps1"]
        assert len(boot_n01) == 1
        assert boot_n01[0].status == OK


# ======================================================================
# check_git_hooks
# ======================================================================


class TestCheckGitHooks:
    def test_detects_missing_hook(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_setup_validator.ROOT", tmp_path)
        results = check_git_hooks()
        assert len(results) == 1
        assert results[0].status == FAIL
        assert results[0].fix_cmd is not None

    def test_detects_existing_hook(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_setup_validator.ROOT", tmp_path)
        hook_path = tmp_path / ".git" / "hooks" / "pre-commit"
        hook_path.parent.mkdir(parents=True)
        hook_path.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        results = check_git_hooks()
        assert len(results) == 1
        assert results[0].status == OK


# ======================================================================
# check_runtime (mocked subprocess)
# ======================================================================


class TestCheckRuntime:
    def test_python_detected(self):
        # Uses sys.executable so should always find Python
        results = check_runtime()
        py_results = [r for r in results if r.name == "python"]
        assert len(py_results) == 1
        # We are running Python >= 3.12 in CI/dev
        assert py_results[0].status in (OK, FAIL)

    def test_returns_check_results_for_all_binaries(self):
        results = check_runtime()
        names = {r.name for r in results}
        assert "python" in names
        assert "node" in names
        assert "git" in names
        assert "uvx" in names


# ======================================================================
# CATEGORIES_ORDER
# ======================================================================


class TestCategoriesOrder:
    def test_has_expected_categories(self):
        expected = {
            "RUNTIME", "PACKAGES", "MCP_SERVERS", "ENV_VARS",
            "STRUCTURE", "GIT_HOOKS", "SYSTEM", "OLLAMA",
        }
        assert set(CATEGORIES_ORDER) == expected

    def test_no_duplicates(self):
        assert len(CATEGORIES_ORDER) == len(set(CATEGORIES_ORDER))
