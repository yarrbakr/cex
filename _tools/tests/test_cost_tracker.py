"""Tests for cex_cost_tracker.py -- Token + USD cost tracking."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_cost_tracker


class TestEstimateUsd:
    @pytest.mark.unit
    def test_known_model(self):
        usd = cex_cost_tracker.estimate_usd("claude-opus-4-6", 1_000_000, 100_000)
        assert usd > 0

    @pytest.mark.unit
    def test_unknown_model(self):
        usd = cex_cost_tracker.estimate_usd("unknown-model-xyz", 1000, 500)
        assert usd == 0.0

    @pytest.mark.unit
    def test_local_model_free(self):
        usd = cex_cost_tracker.estimate_usd("ollama/qwen3:14b", 500_000, 100_000)
        assert usd == 0.0


class TestRecord:
    @pytest.mark.unit
    def test_appends_to_log(self, tmp_path, monkeypatch):
        log_path = tmp_path / "cost_log.jsonl"
        monkeypatch.setattr(cex_cost_tracker, "COST_LOG", log_path)
        entry = cex_cost_tracker.record(
            provider="claude", model="claude-opus-4-6",
            input_tokens=1000, output_tokens=500,
            session="test_sess",
        )
        assert entry["provider"] == "claude"
        assert entry["input_tokens"] == 1000
        assert log_path.exists()
        line = json.loads(log_path.read_text(encoding="utf-8").strip())
        assert line["session"] == "test_sess"

    @pytest.mark.unit
    def test_manual_usd(self, tmp_path, monkeypatch):
        log_path = tmp_path / "cost_log.jsonl"
        monkeypatch.setattr(cex_cost_tracker, "COST_LOG", log_path)
        entry = cex_cost_tracker.record(
            provider="test", model="test", input_tokens=0,
            output_tokens=0, usd=1.23,
        )
        assert entry["usd"] == 1.23


class TestRoiDelta:
    @pytest.mark.unit
    def test_empty_rows(self):
        delta = cex_cost_tracker.roi_delta([])
        assert delta["baseline_usd"] == 0.0
        assert delta["actual_usd"] == 0.0
        assert delta["reduction"] == 0.0

    @pytest.mark.unit
    def test_with_rows(self):
        rows = [
            {"usd": 0.10},
            {"usd": 0.05},
        ]
        delta = cex_cost_tracker.roi_delta(rows)
        assert delta["baseline_usd"] == 0.60  # 2 * 0.30
        assert delta["actual_usd"] == 0.15
        assert delta["reduction"] > 0


class TestSessionSummary:
    @pytest.mark.unit
    def test_no_log_file(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_cost_tracker, "COST_LOG", tmp_path / "nope.jsonl")
        report = cex_cost_tracker.session_summary("s1")
        assert report["calls"] == 0
        assert report["total_usd"] == 0.0

    @pytest.mark.unit
    def test_with_data(self, tmp_path, monkeypatch):
        log_path = tmp_path / "cost_log.jsonl"
        monkeypatch.setattr(cex_cost_tracker, "COST_LOG", log_path)
        cex_cost_tracker.record("p", "m", 100, 50, usd=0.01, session="s2")
        cex_cost_tracker.record("p", "m", 200, 100, usd=0.02, session="s2")
        cex_cost_tracker.record("p", "m", 300, 150, usd=0.03, session="other")
        report = cex_cost_tracker.session_summary("s2")
        assert report["calls"] == 2
        assert report["total_usd"] == pytest.approx(0.03, abs=0.001)


class TestAggregate:
    @pytest.mark.unit
    def test_empty_log(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_cost_tracker, "COST_LOG", tmp_path / "nope.jsonl")
        report = cex_cost_tracker.aggregate(days=30)
        assert report["calls"] == 0
        assert report["total_usd"] == 0.0
