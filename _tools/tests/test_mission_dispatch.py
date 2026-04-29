"""Tests for cex_mission_dispatch.py -- Unified mission dispatch engine."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_mission_dispatch import (DISPATCHERS, MISSIONS_DIR, RUNTIMES_DIR,
                                   list_missions, list_runtimes, load_yaml)


# =============================================================================
# Import
# =============================================================================


class TestImport:
    @pytest.mark.unit
    def test_imports_without_error(self):
        import cex_mission_dispatch
        assert hasattr(cex_mission_dispatch, "main")
        assert hasattr(cex_mission_dispatch, "dispatch_claude")
        assert hasattr(cex_mission_dispatch, "dispatch_ollama")
        assert hasattr(cex_mission_dispatch, "list_runtimes")
        assert hasattr(cex_mission_dispatch, "list_missions")


# =============================================================================
# Dispatcher registry
# =============================================================================


class TestDispatcherRegistry:
    @pytest.mark.unit
    def test_known_runtimes_have_dispatchers(self):
        expected = ["ollama-llama", "ollama-qwen-coder", "claude", "gemini", "codex"]
        for rt in expected:
            assert rt in DISPATCHERS, f"Missing dispatcher for {rt}"

    @pytest.mark.unit
    def test_all_dispatchers_are_callable(self):
        for name, fn in DISPATCHERS.items():
            assert callable(fn), f"Dispatcher {name} is not callable"


# =============================================================================
# list_runtimes / list_missions
# =============================================================================


class TestListFunctions:
    @pytest.mark.unit
    def test_list_runtimes_returns_list(self):
        result = list_runtimes()
        assert isinstance(result, list)

    @pytest.mark.unit
    def test_list_missions_returns_list(self):
        result = list_missions()
        assert isinstance(result, list)

    @pytest.mark.unit
    def test_list_runtimes_sorted(self):
        result = list_runtimes()
        assert result == sorted(result)


# =============================================================================
# load_yaml
# =============================================================================


class TestLoadYaml:
    @pytest.mark.unit
    def test_load_yaml_valid(self, tmp_path):
        f = tmp_path / "test.yaml"
        f.write_text("mission: TEST\nversion: 1\n", encoding="utf-8")
        data = load_yaml(f)
        assert data["mission"] == "TEST"
        assert data["version"] == 1

    @pytest.mark.unit
    def test_load_yaml_missing_raises(self, tmp_path):
        f = tmp_path / "missing.yaml"
        with pytest.raises((FileNotFoundError, OSError)):
            load_yaml(f)


# =============================================================================
# Nucleus assignment validation
# =============================================================================


class TestNucleusAssignment:
    @pytest.mark.unit
    def test_dispatchers_cover_multi_runtime(self):
        """Verify dispatchers cover all 4 runtime families."""
        families = set()
        for name in DISPATCHERS:
            if "ollama" in name:
                families.add("ollama")
            elif "claude" in name:
                families.add("claude")
            elif "gemini" in name:
                families.add("gemini")
            elif "codex" in name:
                families.add("codex")
        assert families == {"ollama", "claude", "gemini", "codex"}
