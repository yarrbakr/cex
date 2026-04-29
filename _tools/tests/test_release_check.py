"""Tests for cex_release_check.py -- Release readiness validation."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_release_check import check, warn


class TestCheckFunction:
    @pytest.mark.unit
    def test_pass_increments_global(self):
        import cex_release_check as mod
        orig_pass = mod.PASS
        orig_fail = mod.FAIL
        mod.PASS = 0
        mod.FAIL = 0
        try:
            check("test_check", True)
            assert mod.PASS == 1
            assert mod.FAIL == 0
        finally:
            mod.PASS = orig_pass
            mod.FAIL = orig_fail

    @pytest.mark.unit
    def test_fail_increments_global(self):
        import cex_release_check as mod
        orig_pass = mod.PASS
        orig_fail = mod.FAIL
        mod.PASS = 0
        mod.FAIL = 0
        try:
            check("test_check", False, "missing file")
            assert mod.FAIL == 1
            assert mod.PASS == 0
        finally:
            mod.PASS = orig_pass
            mod.FAIL = orig_fail


class TestWarnFunction:
    @pytest.mark.unit
    def test_warn_increments_global(self):
        import cex_release_check as mod
        orig_warn = mod.WARN
        mod.WARN = 0
        try:
            warn("test_warn", "advisory note")
            assert mod.WARN == 1
        finally:
            mod.WARN = orig_warn


class TestRequiredFiles:
    @pytest.mark.unit
    def test_readme_exists(self):
        root = Path(__file__).resolve().parent.parent.parent
        assert (root / "README.md").exists()

    @pytest.mark.unit
    def test_claude_md_exists(self):
        root = Path(__file__).resolve().parent.parent.parent
        assert (root / "CLAUDE.md").exists()

    @pytest.mark.unit
    def test_license_exists(self):
        root = Path(__file__).resolve().parent.parent.parent
        assert (root / "LICENSE").exists()
