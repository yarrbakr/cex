"""Tests for cex_secretariat.py -- Secretariat pre-flight intelligence."""

import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_secretariat as sec


class TestLoadConfig:
    def test_missing_config(self, monkeypatch, tmp_path):
        sec._CONFIG_CACHE = None
        monkeypatch.setattr(sec, "ROOT", tmp_path)
        cfg = sec._load_config()
        assert cfg.get("enabled", False) is False
        sec._CONFIG_CACHE = None

    def test_caching(self, monkeypatch, tmp_path):
        sec._CONFIG_CACHE = {"cached": True}
        cfg = sec._load_config()
        assert cfg["cached"] is True
        sec._CONFIG_CACHE = None


class TestProbeProviders:
    @patch("cex_secretariat._load_config")
    @patch("cex_secretariat._probe_ollama")
    def test_with_ollama(self, mock_probe, mock_cfg):
        mock_cfg.return_value = {
            "fallback_chain": [
                {"provider": "ollama", "model": "test:8b",
                 "cost": "free", "capabilities": ["intent"]},
            ]
        }
        mock_probe.return_value = True
        results = sec.probe_providers()
        assert len(results) == 1
        assert results[0]["status"] == "healthy"

    @patch("cex_secretariat._load_config")
    def test_empty_chain(self, mock_cfg):
        mock_cfg.return_value = {"fallback_chain": []}
        results = sec.probe_providers()
        assert results == []


class TestResolveProvider:
    @patch("cex_secretariat._load_config")
    def test_local_fallback(self, mock_cfg):
        mock_cfg.return_value = {
            "fallback_chain": [
                {"provider": "local", "model": "regex",
                 "capabilities": ["intent"]},
            ]
        }
        result = sec.resolve_provider("intent")
        assert result["provider"] == "local"

    @patch("cex_secretariat._load_config")
    def test_degraded_when_no_match(self, mock_cfg):
        mock_cfg.return_value = {"fallback_chain": []}
        result = sec.resolve_provider("intent")
        assert result.get("degraded") is True
        assert result["provider"] == "local"


class TestParseJsonFromText:
    def test_valid_json(self):
        text = 'Some preamble {"kind": "agent", "pillar": "P02"} trailing'
        result = sec._parse_json_from_text(text)
        assert result["kind"] == "agent"
        assert result["pillar"] == "P02"

    def test_no_json(self):
        result = sec._parse_json_from_text("plain text no braces")
        assert result == {}

    def test_invalid_json(self):
        result = sec._parse_json_from_text("{not valid json}")
        assert result == {}


class TestClassifyIntent:
    @patch("cex_secretariat._load_config")
    @patch("cex_secretariat._load_intent_resolver")
    def test_local_resolver(self, mock_resolver_loader, mock_cfg):
        mock_cfg.return_value = {"intent_confidence_threshold": 0.6}
        mock_resolver = MagicMock()
        mock_resolver.return_value = {
            "kind": "agent", "pillar": "P02", "nucleus": "N03",
            "verb": "create", "confidence": 0.9,
        }
        mock_resolver_loader.return_value = mock_resolver
        result = sec.classify_intent("build an agent")
        assert result["kind"] == "agent"
        assert result["provider"] == "local/regex"
        assert result["escalated"] is False


class TestRankIsos:
    @patch("cex_secretariat.resolve_provider")
    def test_local_default(self, mock_resolve):
        mock_resolve.return_value = {"provider": "local", "model": "regex"}
        result = sec.rank_isos("knowledge_card", "RAG chunking")
        assert len(result) == 5
        assert result[0]["iso"] == "bld_model"

    def test_default_relevance_order(self):
        # Just test the structure via local fallback
        with patch("cex_secretariat.resolve_provider") as mock:
            mock.return_value = {"provider": "local", "model": "regex"}
            result = sec.rank_isos("agent", "build agent")
            for item in result:
                assert "iso" in item
                assert "relevance" in item


class TestSelectContext:
    @patch("cex_secretariat.resolve_provider")
    def test_local_default(self, mock_resolve):
        mock_resolve.return_value = {"provider": "local", "model": "regex"}
        result = sec.select_context("knowledge_card", "RAG strategies")
        assert len(result) >= 2
        assert result[0]["path"] == "kc_knowledge_card.md"
