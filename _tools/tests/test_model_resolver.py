"""Tests for cex_model_resolver.py -- Runtime model resolution."""
import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import cex_model_resolver as mr


@pytest.fixture(autouse=True)
def _clear_cache():
    """Reset module cache before each test."""
    mr._invalidate_cache()
    yield
    mr._invalidate_cache()


class TestImport:
    def test_module_loads(self):
        assert hasattr(mr, "resolve_model")
        assert hasattr(mr, "get_preflight_model")
        assert hasattr(mr, "get_ollama_config")


class TestResolveModel:
    def test_default_when_no_yaml(self):
        with patch.object(mr, "_load_yaml", return_value={}):
            cfg = mr.resolve_model("n03")
            assert cfg["cli"] == "claude"
            assert cfg["model"] == "claude-opus-4-6"
            assert cfg["context"] == 1000000

    def test_reads_yaml(self, tmp_path):
        yaml_content = {
            "n03": {
                "cli": "gemini",
                "model": "gemini-2.5-pro",
                "context": 200000,
            }
        }
        with patch.object(mr, "_load_yaml", return_value=yaml_content):
            cfg = mr.resolve_model("n03")
            assert cfg["cli"] == "gemini"
            assert cfg["model"] == "gemini-2.5-pro"

    def test_unknown_nucleus_falls_back(self):
        with patch.object(mr, "_load_yaml", return_value={}):
            cfg = mr.resolve_model("n99")
            assert cfg["model"] == "claude-opus-4-6"

    def test_env_override(self):
        yaml_content = {
            "n03": {"cli": "claude", "model": "claude-opus-4-6", "context": 1000000}
        }
        with patch.object(mr, "_load_yaml", return_value=yaml_content):
            with patch.dict("os.environ", {"CEX_MODEL_OVERRIDE": "gemini-2.5-pro"}):
                cfg = mr.resolve_model("n03")
                assert cfg["model"] == "gemini-2.5-pro"
                assert cfg["cli"] == "gemini"


class TestGetPreflightModel:
    def test_local_defaults(self):
        with patch.object(mr, "_load_yaml", return_value={}):
            cfg = mr.get_preflight_model("local")
            assert cfg["cli"] == "ollama"
            assert "model" in cfg

    def test_cloud_defaults(self):
        with patch.object(mr, "_load_yaml", return_value={}):
            cfg = mr.get_preflight_model("cloud")
            assert cfg["cli"] == "claude"

    def test_unknown_phase(self):
        with patch.object(mr, "_load_yaml", return_value={}):
            cfg = mr.get_preflight_model("unknown")
            assert cfg["cli"] == "claude"


class TestGetOllamaConfig:
    def test_defaults(self):
        with patch.object(mr, "_load_yaml", return_value={}):
            cfg = mr.get_ollama_config()
            assert "base_url" in cfg
            assert "models" in cfg
            assert cfg["models"]["primary"] == "gemma4:26b"


class TestGetFallbackChain:
    def test_empty_when_missing(self):
        with patch.object(mr, "_load_yaml", return_value={}):
            chain = mr.get_fallback_chain("n03")
            assert chain == []

    def test_returns_list_of_dicts(self):
        yaml_content = {
            "n03": {
                "fallback_chain": [
                    {"cli": "gemini", "model": "gemini-2.5-pro", "flags": ""},
                ]
            }
        }
        with patch.object(mr, "_load_yaml", return_value=yaml_content):
            chain = mr.get_fallback_chain("n03")
            assert len(chain) == 1
            assert chain[0]["cli"] == "gemini"


class TestResolveModelForTool:
    def test_light_tier(self):
        with patch.object(mr, "_load_yaml", return_value={}):
            cfg = mr.resolve_model_for_tool("test_tool", "light")
            assert cfg["context"] == 200000

    def test_heavy_tier(self):
        with patch.object(mr, "_load_yaml", return_value={}):
            cfg = mr.resolve_model_for_tool("test_tool", "heavy")
            assert cfg["context"] >= 200000

    def test_standard_tier(self):
        with patch.object(mr, "_load_yaml", return_value={}):
            cfg = mr.resolve_model_for_tool("test_tool", "standard")
            assert "model" in cfg


class TestConvenienceFunctions:
    def test_get_model_string(self):
        with patch.object(mr, "_load_yaml", return_value={}):
            result = mr.get_model_string("n03")
            assert isinstance(result, str)

    def test_get_cli(self):
        with patch.object(mr, "_load_yaml", return_value={}):
            result = mr.get_cli("n03")
            assert isinstance(result, str)
