"""Tests for cex_router.py -- Smart router with provider health tracking."""
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_router import (
    CexRouter,
    Provider,
    _infer_provider,
    check_ollama_health,
    load_nucleus_models,
    resolve_default_model,
    resolve_model_for,
)


class TestProviderDataclass:
    def test_provider_creation(self):
        p = Provider(
            name="test", ping_url="http://test", api_key_env="",
            cost_per_1k=0.01, models={"opus": "model-a"}
        )
        assert p.name == "test"
        assert p.healthy is True
        assert p.request_count == 0

    def test_error_rate_zero(self):
        p = Provider(name="x", ping_url="", api_key_env="", cost_per_1k=0, models={})
        assert p.error_rate == 0.0

    def test_error_rate_computed(self):
        p = Provider(name="x", ping_url="", api_key_env="", cost_per_1k=0, models={})
        p.request_count = 10
        p.error_count = 3
        assert abs(p.error_rate - 0.3) < 0.001

    def test_is_configured_no_key(self):
        p = Provider(name="cloud", ping_url="", api_key_env="MISSING_ENV_XYZ",
                     cost_per_1k=0, models={})
        assert p.is_configured is False

    def test_is_configured_ollama(self):
        p = Provider(name="ollama", ping_url="", api_key_env="", cost_per_1k=0, models={})
        assert p.is_configured is True

    def test_score_unhealthy_returns_inf(self):
        p = Provider(name="x", ping_url="", api_key_env="", cost_per_1k=0, models={})
        p.healthy = False
        assert p.score("balanced") == float("inf")

    def test_score_strategies(self):
        p = Provider(name="ollama", ping_url="", api_key_env="", cost_per_1k=0.05,
                     models={})
        p.avg_latency_ms = 100
        s1 = p.score("latency")
        s2 = p.score("cost")
        s3 = p.score("balanced")
        assert s1 >= 0
        assert s2 >= 0
        assert s3 >= 0


class TestCexRouter:
    def test_init_empty_config(self, tmp_path):
        cfg = tmp_path / "empty.yaml"
        cfg.write_text("{}", encoding="utf-8")
        router = CexRouter(config_path=cfg)
        assert router.providers == {}

    def test_init_missing_config(self, tmp_path):
        router = CexRouter(config_path=tmp_path / "nonexistent.yaml")
        assert router.providers == {}

    def test_resolve_model_from_provider(self):
        p = Provider(name="test", ping_url="", api_key_env="",
                     cost_per_1k=0, models={"opus": "model-a", "sonnet": "model-b"})
        router = CexRouter.__new__(CexRouter)
        router.providers = {"test": p}
        result = router._resolve_model(p, "opus")
        assert result == "model-a"

    def test_resolve_model_fallback(self):
        p = Provider(name="test", ping_url="", api_key_env="",
                     cost_per_1k=0, models={"opus": "model-a"})
        router = CexRouter.__new__(CexRouter)
        result = router._resolve_model(p, "unknown_tier")
        assert result == "model-a"

    def test_record_result_success(self):
        p = Provider(name="test", ping_url="", api_key_env="",
                     cost_per_1k=0, models={})
        p.avg_latency_ms = 500.0
        router = CexRouter.__new__(CexRouter)
        router.providers = {"test": p}
        router.record_result("test", True, 200.0)
        assert p.request_count == 1
        assert p.avg_latency_ms < 500.0

    def test_record_result_failure(self):
        p = Provider(name="test", ping_url="", api_key_env="",
                     cost_per_1k=0, models={})
        router = CexRouter.__new__(CexRouter)
        router.providers = {"test": p}
        router.record_result("test", False, 1000.0)
        assert p.error_count == 1

    def test_status_returns_list(self, tmp_path):
        cfg = tmp_path / "r.yaml"
        cfg.write_text("{}", encoding="utf-8")
        router = CexRouter(config_path=cfg)
        assert isinstance(router.status(), list)


class TestInferProvider:
    def test_claude(self):
        assert _infer_provider("claude-opus-4-6") == "anthropic"

    def test_gemini(self):
        assert _infer_provider("gemini-2.5-pro") == "google"

    def test_gpt(self):
        assert _infer_provider("gpt-4.1") == "openai"

    def test_ollama_model(self):
        assert _infer_provider("qwen3:14b") == "ollama"

    def test_llama(self):
        assert _infer_provider("llama3.1:8b") == "ollama"

    def test_default(self):
        assert _infer_provider("unknown-model") == "anthropic"


class TestNucleusModelFunctions:
    def test_resolve_model_for_returns_fallback(self):
        # When YAML missing, should return fallback
        with patch("cex_router._nucleus_models", {}):
            result = resolve_model_for("n03", "my-fallback")
            assert result == "my-fallback"

    def test_resolve_default_model(self):
        result = resolve_default_model("test-fallback")
        assert isinstance(result, str)

    def test_check_ollama_health_offline(self):
        result = check_ollama_health(timeout=0.5)
        assert "healthy" in result
        assert "models" in result
        assert "error" in result
