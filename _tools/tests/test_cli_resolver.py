"""Tests for cex_cli_resolver.py -- YAML-driven CLI selection with fallback chain."""

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_cli_resolver import build_entry, probe_cli, resolve_nucleus


class TestBuildEntry:
    @pytest.mark.unit
    def test_basic(self):
        entry = build_entry("claude", "opus-4-6", "--verbose")
        assert entry["cli"] == "claude"
        assert entry["model"] == "opus-4-6"
        assert entry["flags"] == "--verbose"

    @pytest.mark.unit
    def test_empty_flags(self):
        entry = build_entry("gemini", "flash", "")
        assert entry["flags"] == ""


class TestProbeCli:
    @pytest.mark.unit
    def test_unknown_cli(self):
        ok, reason = probe_cli("nonexistent_cli_xyz")
        assert ok is False
        assert "unknown CLI" in reason

    @pytest.mark.unit
    def test_known_cli_not_on_path(self):
        with patch("shutil.which", return_value=None):
            ok, reason = probe_cli("claude")
            assert ok is False
            assert "not on PATH" in reason

    @pytest.mark.unit
    def test_known_cli_found(self):
        with patch("shutil.which", return_value="/usr/bin/claude"):
            ok, reason = probe_cli("claude")
            assert ok is True
            assert reason == "/usr/bin/claude"


class TestResolveNucleus:
    @pytest.mark.unit
    def test_nucleus_not_in_config(self):
        config = {}
        result = resolve_nucleus(config, "n99")
        assert result.get("error")
        assert result["cli"] == ""

    @pytest.mark.unit
    def test_basic_resolution(self):
        config = {
            "n03": {
                "cli": "claude",
                "model": "opus-4-6",
                "flags": "",
            }
        }
        result = resolve_nucleus(config, "n03")
        assert result["cli"] == "claude"
        assert result["model"] == "opus-4-6"
        assert result["chain_step"] == "primary"

    @pytest.mark.unit
    def test_prefer_override(self):
        config = {
            "n03": {
                "cli": "claude",
                "model": "opus-4-6",
                "fallback_chain": [
                    {"cli": "gemini", "model": "flash", "flags": ""},
                ],
            }
        }
        result = resolve_nucleus(config, "n03", prefer="gemini")
        assert result["cli"] == "gemini"

    @pytest.mark.unit
    def test_precheck_all_fail(self):
        config = {
            "n03": {
                "cli": "nonexist_a",
                "model": "m",
                "fallback_chain": [
                    {"cli": "nonexist_b", "model": "m2", "flags": ""},
                ],
            }
        }
        with patch("cex_cli_resolver.probe_cli", return_value=(False, "missing")):
            result = resolve_nucleus(config, "n03", pre_check=True)
            assert result.get("error")
            assert "available" in result

    @pytest.mark.unit
    def test_legacy_fallback(self):
        config = {
            "n01": {
                "cli": "claude",
                "model": "opus",
                "fallback": {"cli": "ollama", "model": "qwen3:8b", "flags": ""},
            }
        }
        # Without prefer, should pick primary
        result = resolve_nucleus(config, "n01")
        assert result["cli"] == "claude"
