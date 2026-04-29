"""Tests for cex_provider_discovery.py -- Provider availability detection."""
import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_provider_discovery import (
    _check_provider,
    _infer_provider,
    _load_router_config,
    discover_providers,
    get_best_provider,
)


class TestImport:
    def test_module_loads(self):
        assert callable(discover_providers)
        assert callable(get_best_provider)


class TestInferProvider:
    def test_claude(self):
        assert _infer_provider("claude-opus-4-6") == "anthropic"

    def test_sonnet(self):
        assert _infer_provider("claude-sonnet-4-6") == "anthropic"

    def test_gemini(self):
        assert _infer_provider("gemini-2.5-pro") == "google"

    def test_gpt(self):
        assert _infer_provider("gpt-4.1") == "openai"

    def test_llama(self):
        assert _infer_provider("llama3.1:8b") == "ollama"

    def test_default(self):
        assert _infer_provider("mystery-model") == "anthropic"


class TestCheckProvider:
    def test_no_key_required(self):
        cfg = {"api_key_env": "", "ping_url": "", "models": ["m1"]}
        result = _check_provider("ollama", cfg)
        assert result["provider"] == "ollama"
        assert result["has_key"] is True

    def test_missing_key(self):
        cfg = {"api_key_env": "NONEXISTENT_KEY_XYZ_123", "ping_url": "http://test",
               "models": []}
        result = _check_provider("test", cfg)
        assert result["status"] == "NO_KEY"
        assert result["has_key"] is False

    def test_no_ping_url(self):
        cfg = {"api_key_env": "", "ping_url": "", "models": []}
        result = _check_provider("noping", cfg)
        assert result["status"] == "NO_URL"


class TestDiscoverProviders:
    def test_returns_dict(self):
        with patch("cex_provider_discovery.CACHE_PATH", Path("/nonexistent/cache.json")):
            # Will try to check real providers; keys likely missing
            result = discover_providers(use_cache=False)
            assert isinstance(result, dict)

    def test_cached_result(self, tmp_path):
        import time
        cache_path = tmp_path / "cache.json"
        cached_data = {
            "timestamp": time.time(),
            "providers": {"fake": {"status": "OK", "has_key": True}},
        }
        cache_path.write_text(json.dumps(cached_data), encoding="utf-8")
        with patch("cex_provider_discovery.CACHE_PATH", cache_path):
            with patch("cex_provider_discovery.CACHE_TTL_SECONDS", 9999):
                result = discover_providers(use_cache=True)
                assert "fake" in result


class TestGetBestProvider:
    def test_returns_none_when_all_fail(self):
        providers = {
            "anthropic": {"status": "FAIL", "models": ["claude"]},
            "google": {"status": "FAIL", "models": ["gemini"]},
        }
        with patch("cex_provider_discovery.NUCLEUS_MODELS", Path("/nonexistent")):
            result = get_best_provider("n03", providers)
            assert result is None

    def test_returns_first_ok(self):
        providers = {
            "anthropic": {"status": "FAIL", "models": ["claude"]},
            "google": {"status": "OK", "models": ["gemini-2.5"]},
        }
        with patch("cex_provider_discovery.yaml", None):
            result = get_best_provider("n03", providers)
            assert result == "gemini-2.5"
