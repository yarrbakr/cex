"""Tests for cex_preflight_runtime.py -- runtime health probes."""

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_preflight_runtime import (
    PROBES,
    ProbeResult,
    _which,
    _run,
    probe_claude,
    probe_gemini,
    probe_codex,
    probe_ollama,
)


# =============================================================================
# ProbeResult
# =============================================================================


class TestProbeResult:
    @pytest.mark.unit
    def test_construction(self):
        pr = ProbeResult(runtime="claude", ok=True, detail="ok", elapsed_ms=42)
        assert pr.runtime == "claude"
        assert pr.ok is True
        assert pr.elapsed_ms == 42

    @pytest.mark.unit
    def test_failed_probe(self):
        pr = ProbeResult(runtime="gemini", ok=False, detail="not found",
                         elapsed_ms=0)
        assert pr.ok is False


# =============================================================================
# PROBES registry
# =============================================================================


class TestProbesRegistry:
    @pytest.mark.unit
    def test_all_runtimes_registered(self):
        for rt in ("claude", "gemini", "codex", "ollama"):
            assert rt in PROBES
            assert callable(PROBES[rt])

    @pytest.mark.unit
    def test_no_extra_runtimes(self):
        assert set(PROBES.keys()) == {"claude", "gemini", "codex", "ollama"}


# =============================================================================
# _run (mocked)
# =============================================================================


class TestRunHelper:
    @pytest.mark.unit
    def test_binary_not_found(self):
        code, out = _run(["__nonexistent_binary_xyz__"])
        assert code == 127
        assert "not found" in out

    @pytest.mark.unit
    def test_timeout_handling(self):
        # Use a command that would hang, with very short timeout
        code, out = _run([sys.executable, "-c",
                          "import time; time.sleep(60)"], timeout=1)
        assert code == 124
        assert "timeout" in out


# =============================================================================
# probe_claude (mocked)
# =============================================================================


class TestProbeClaude:
    @pytest.mark.unit
    def test_not_in_path(self):
        with patch("cex_preflight_runtime._which", return_value=None):
            result = probe_claude()
        assert result.ok is False
        assert "not in PATH" in result.detail

    @pytest.mark.unit
    def test_version_success(self):
        with patch("cex_preflight_runtime._which",
                    return_value="/usr/bin/claude"):
            with patch("cex_preflight_runtime._run",
                        return_value=(0, "claude 1.2.3")):
                result = probe_claude()
        assert result.ok is True
        assert "claude 1.2.3" in result.detail

    @pytest.mark.unit
    def test_version_failure(self):
        with patch("cex_preflight_runtime._which",
                    return_value="/usr/bin/claude"):
            with patch("cex_preflight_runtime._run",
                        return_value=(1, "error")):
                result = probe_claude()
        assert result.ok is False


# =============================================================================
# probe_ollama (mocked)
# =============================================================================


class TestProbeOllama:
    @pytest.mark.unit
    def test_no_requests_module(self):
        with patch.dict(sys.modules, {"requests": None}):
            with patch("builtins.__import__", side_effect=ImportError):
                result = probe_ollama()
        assert result.ok is False
        assert "requests" in result.detail

    @pytest.mark.unit
    def test_model_not_loaded(self):
        import requests as real_requests

        mock_resp = type("Resp", (), {
            "raise_for_status": lambda s: None,
            "json": lambda s: {"models": [{"name": "llama3:8b"}]},
        })()
        with patch.object(real_requests, "get", return_value=mock_resp):
            result = probe_ollama(model="qwen3:14b")
        assert result.ok is False
        assert "qwen3:14b" in result.detail
