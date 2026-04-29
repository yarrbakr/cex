"""Tests for cex_quota_check.py -- CLI quota probing."""
import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_quota_check import classify_error, load_cache, probe, save_cache


class TestImport:
    def test_module_loads(self):
        assert callable(probe)
        assert callable(classify_error)


class TestClassifyError:
    def test_quota(self):
        assert classify_error("rate limit exceeded", ["rate limit"], []) == "quota"

    def test_auth(self):
        assert classify_error("401 unauthorized", [], ["unauthorized"]) == "auth"

    def test_timeout(self):
        assert classify_error("request timed out", [], []) == "timeout"

    def test_missing(self):
        assert classify_error("command not found", [], []) == "missing"

    def test_generic_error(self):
        assert classify_error("something weird", [], []) == "error"

    def test_case_insensitive(self):
        assert classify_error("RATE LIMIT", ["rate limit"], []) == "quota"


class TestProbe:
    def test_unknown_cli(self):
        result = probe("nonexistent_cli_xyz")
        assert result["status"] == "unknown"

    def test_missing_binary(self):
        with patch("shutil.which", return_value=None):
            result = probe("claude")
            assert result["status"] == "missing"
            assert result["elapsed_ms"] == 0

    def test_ollama_missing(self):
        with patch("shutil.which", return_value=None):
            result = probe("ollama")
            assert result["status"] == "missing"


class TestCache:
    def test_save_and_load(self, tmp_path):
        cache_path = tmp_path / "quota_cache.json"
        with patch("cex_quota_check.CACHE_PATH", cache_path):
            data = {"claude": {"status": "healthy"}, "_timestamp": 12345}
            save_cache(data)
            loaded = load_cache()
            assert loaded["claude"]["status"] == "healthy"

    def test_load_missing(self, tmp_path):
        with patch("cex_quota_check.CACHE_PATH", tmp_path / "nope.json"):
            result = load_cache()
            assert result == {}
