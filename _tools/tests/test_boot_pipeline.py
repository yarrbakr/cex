"""Tests for cex_boot_pipeline.py -- boot pipeline resolution."""

import json
import sys
import time
from pathlib import Path
from unittest.mock import patch, MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_boot_pipeline


class TestHashTask:
    @pytest.mark.unit
    def test_no_task(self):
        assert cex_boot_pipeline._hash_task(None) == "no-task"

    @pytest.mark.unit
    def test_deterministic(self):
        h1 = cex_boot_pipeline._hash_task("build agent")
        h2 = cex_boot_pipeline._hash_task("build agent")
        assert h1 == h2
        assert len(h1) == 12

    @pytest.mark.unit
    def test_different_tasks(self):
        h1 = cex_boot_pipeline._hash_task("a")
        h2 = cex_boot_pipeline._hash_task("b")
        assert h1 != h2


class TestResolveFromYaml:
    @pytest.mark.unit
    def test_basic_resolution(self):
        yaml_data = {"n03": {"cli": "claude", "model": "sonnet", "context": 200000}}
        result = cex_boot_pipeline._resolve_from_yaml("n03", yaml_data)
        assert result["cli"] == "claude"
        assert result["model"] == "sonnet"
        assert result["context"] == 200000

    @pytest.mark.unit
    def test_missing_nucleus_defaults(self):
        result = cex_boot_pipeline._resolve_from_yaml("n99", {})
        assert result["cli"] == "claude"
        assert result["model"] == "opus"


class TestCacheOps:
    @pytest.mark.unit
    def test_cache_roundtrip(self, tmp_path):
        with patch.object(cex_boot_pipeline, "CACHE_DIR", tmp_path):
            payload = {"cli": "claude", "model": "opus"}
            cex_boot_pipeline._cache_store("n03", "abc123", payload)
            loaded = cex_boot_pipeline._cache_load("n03", "abc123")
            assert loaded is not None
            assert loaded["cli"] == "claude"

    @pytest.mark.unit
    def test_cache_miss(self, tmp_path):
        with patch.object(cex_boot_pipeline, "CACHE_DIR", tmp_path):
            loaded = cex_boot_pipeline._cache_load("n03", "nonexistent")
            assert loaded is None

    @pytest.mark.unit
    def test_cache_expired(self, tmp_path):
        with patch.object(cex_boot_pipeline, "CACHE_DIR", tmp_path):
            payload = {"cli": "claude", "_cached_at": time.time() - 999}
            path = tmp_path / "n03_abc.json"
            path.write_text(json.dumps(payload), encoding="utf-8")
            with patch.object(cex_boot_pipeline, "TTL_SECONDS", 10):
                loaded = cex_boot_pipeline._cache_load("n03", "abc")
                assert loaded is None


class TestResolveBoot:
    @pytest.mark.unit
    def test_invalid_nucleus_raises(self):
        with pytest.raises(ValueError, match="Invalid nucleus"):
            cex_boot_pipeline.resolve_boot("n99")

    @pytest.mark.unit
    def test_basic_resolution(self, tmp_path):
        cfg = tmp_path / "nucleus_models.yaml"
        cfg.write_text("n03:\n  cli: claude\n  model: sonnet\n", encoding="utf-8")
        with patch.object(cex_boot_pipeline, "CONFIG", cfg), \
             patch.object(cex_boot_pipeline, "CACHE_DIR", tmp_path / "cache"), \
             patch.object(cex_boot_pipeline, "BOOT_LOG", tmp_path / "log.jsonl"), \
             patch("cex_boot_pipeline._run_intent_resolver", return_value=None), \
             patch("cex_boot_pipeline._run_router", return_value=None):
            result = cex_boot_pipeline.resolve_boot("n03", use_cache=False)
        assert result["cli"] == "claude"
        assert result["source"] == "pipeline"


class TestLog:
    @pytest.mark.unit
    def test_log_creates_file(self, tmp_path):
        log_path = tmp_path / "log.jsonl"
        with patch.object(cex_boot_pipeline, "BOOT_LOG", log_path):
            cex_boot_pipeline._log("test_event", {"key": "value"})
        assert log_path.exists()
        data = json.loads(log_path.read_text(encoding="utf-8").strip())
        assert data["event"] == "test_event"
