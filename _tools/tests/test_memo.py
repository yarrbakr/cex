"""Tests for cex_memo.py -- SHA256 prompt hash memoization cache."""

import json
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_memo


class TestMemoSetGet:
    @pytest.mark.unit
    def test_set_and_get(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_memo, "CACHE_DIR", tmp_path)
        prompt = "What is 2+2?"
        key = cex_memo.memo_set(prompt, "4", model="test-model")
        result = cex_memo.memo_get(prompt)
        assert result is not None
        assert result["response"] == "4"
        assert result["model"] == "test-model"
        assert result["hash"] == key

    @pytest.mark.unit
    def test_cache_miss(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_memo, "CACHE_DIR", tmp_path)
        assert cex_memo.memo_get("nonexistent prompt") is None

    @pytest.mark.unit
    def test_expired_ttl(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_memo, "CACHE_DIR", tmp_path)
        prompt = "expire me"
        cex_memo.memo_set(prompt, "val")
        # Manually backdate the timestamp
        key = cex_memo._hash_prompt(prompt)
        path = tmp_path / f"{key}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["timestamp"] = time.time() - 200000
        path.write_text(json.dumps(data), encoding="utf-8")
        assert cex_memo.memo_get(prompt, ttl=86400) is None

    @pytest.mark.unit
    def test_metadata_stored(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_memo, "CACHE_DIR", tmp_path)
        cex_memo.memo_set("p", "r", metadata={"extra": "info"})
        result = cex_memo.memo_get("p")
        assert result["metadata"]["extra"] == "info"


class TestMemoWrap:
    @pytest.mark.unit
    def test_caches_result(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_memo, "CACHE_DIR", tmp_path)
        calls = []

        def fake_llm(prompt):
            calls.append(prompt)
            return "llm response"

        resp1, cached1 = cex_memo.memo_wrap("q1", fake_llm, model="test")
        assert resp1 == "llm response"
        assert cached1 is False
        assert len(calls) == 1

        resp2, cached2 = cex_memo.memo_wrap("q1", fake_llm, model="test")
        assert resp2 == "llm response"
        assert cached2 is True
        assert len(calls) == 1  # no second call


class TestMemoClear:
    @pytest.mark.unit
    def test_clear_all(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_memo, "CACHE_DIR", tmp_path)
        cex_memo.memo_set("a", "1")
        cex_memo.memo_set("b", "2")
        removed, remaining = cex_memo.memo_clear(all_entries=True)
        assert removed == 2
        assert remaining == 0

    @pytest.mark.unit
    def test_clear_expired_only(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_memo, "CACHE_DIR", tmp_path)
        cex_memo.memo_set("fresh", "val")
        # Create an expired entry
        key = cex_memo._hash_prompt("old")
        old_data = {"timestamp": time.time() - 200000, "response": "old"}
        (tmp_path / f"{key}.json").write_text(json.dumps(old_data), encoding="utf-8")
        removed, remaining = cex_memo.memo_clear(all_entries=False, ttl=86400)
        assert removed == 1
        assert remaining == 1


class TestMemoStats:
    @pytest.mark.unit
    def test_empty_nonexistent_dir(self, tmp_path, monkeypatch):
        # memo_stats returns zeroes when CACHE_DIR does not exist
        monkeypatch.setattr(cex_memo, "CACHE_DIR", tmp_path / "nonexistent")
        stats = cex_memo.memo_stats()
        assert stats["total"] == 0
        assert stats["active"] == 0

    @pytest.mark.unit
    def test_hash_prompt_deterministic(self):
        h1 = cex_memo._hash_prompt("test")
        h2 = cex_memo._hash_prompt("test")
        assert h1 == h2
        assert len(h1) == 32
