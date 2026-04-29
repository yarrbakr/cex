"""Tests for cex_runtime_health.py -- Runtime health telemetry."""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_runtime_health import (
    _iter_jsonl,
    hook_layer,
    boot_layer,
    f8_layer,
    skill_layer,
    cost_layer,
    collect,
    _verdict,
    EXPECTED_F,
    TARGET_8F_COMPLIANCE,
)


class TestIterJsonl:
    @pytest.mark.unit
    def test_nonexistent_file(self, tmp_path):
        result = _iter_jsonl(tmp_path / "nope.jsonl")
        assert result == []

    @pytest.mark.unit
    def test_valid_jsonl(self, tmp_path):
        f = tmp_path / "data.jsonl"
        lines = [
            json.dumps({"event": "resolve", "nucleus": "n03"}),
            json.dumps({"event": "cache_hit"}),
        ]
        f.write_text("\n".join(lines), encoding="utf-8")
        result = _iter_jsonl(f)
        assert len(result) == 2
        assert result[0]["event"] == "resolve"

    @pytest.mark.unit
    def test_skips_blank_lines(self, tmp_path):
        f = tmp_path / "data.jsonl"
        f.write_text('{"a":1}\n\n\n{"b":2}\n', encoding="utf-8")
        result = _iter_jsonl(f)
        assert len(result) == 2

    @pytest.mark.unit
    def test_skips_invalid_json(self, tmp_path):
        f = tmp_path / "data.jsonl"
        f.write_text('{"ok":1}\nnot json\n{"ok":2}\n', encoding="utf-8")
        result = _iter_jsonl(f)
        assert len(result) == 2


class TestF8Layer:
    @pytest.mark.unit
    def test_no_state_dir(self, tmp_path, monkeypatch):
        import cex_runtime_health as mod
        monkeypatch.setattr(mod, "F8_STATE", tmp_path / "nonexistent")
        result = f8_layer()
        assert result["sessions"] == 0
        assert result["compliance"] == 0.0

    @pytest.mark.unit
    def test_complete_sessions(self, tmp_path, monkeypatch):
        import cex_runtime_health as mod
        state_dir = tmp_path / "8f_state"
        state_dir.mkdir()
        # Write a complete session
        stages = {f: {"status": "done"} for f in EXPECTED_F}
        (state_dir / "sess1.json").write_text(
            json.dumps({"stages": stages}), encoding="utf-8"
        )
        # Write an incomplete session
        (state_dir / "sess2.json").write_text(
            json.dumps({"stages": {"F1": {}, "F2": {}}}), encoding="utf-8"
        )
        monkeypatch.setattr(mod, "F8_STATE", state_dir)
        result = f8_layer()
        assert result["sessions"] == 2
        assert result["complete"] == 1
        assert result["compliance"] == 0.5


class TestVerdict:
    @pytest.mark.unit
    def test_green_when_all_active(self):
        report = {
            "hook": {"total": 5, "events": {}, "degraded": 0},
            "boot": {"resolves": 3, "cache_hits": 1, "errors": 0},
            "f8": {"sessions": 10, "complete": 9, "compliance": 0.9,
                   "target": TARGET_8F_COMPLIANCE},
            "skill": {"total": 2, "by_skill": {}},
            "cost": {"calls": 1, "total_usd": 0.01, "by_provider": {}},
        }
        status, warns = _verdict(report)
        assert status == "GREEN"
        assert len(warns) == 0

    @pytest.mark.unit
    def test_red_when_multiple_issues(self):
        report = {
            "hook": {"total": 0, "events": {}, "degraded": 0},
            "boot": {"resolves": 0, "cache_hits": 0, "errors": 0},
            "f8": {"sessions": 10, "complete": 1, "compliance": 0.1,
                   "target": TARGET_8F_COMPLIANCE},
            "skill": {"total": 0, "by_skill": {}},
            "cost": {"calls": 0, "total_usd": 0, "by_provider": {}},
        }
        status, warns = _verdict(report)
        assert status == "RED"
        assert len(warns) >= 3

    @pytest.mark.unit
    def test_yellow_partial_issues(self):
        report = {
            "hook": {"total": 5, "events": {}, "degraded": 0},
            "boot": {"resolves": 0, "cache_hits": 0, "errors": 0},
            "f8": {"sessions": 10, "complete": 9, "compliance": 0.9,
                   "target": TARGET_8F_COMPLIANCE},
            "skill": {"total": 2, "by_skill": {}},
            "cost": {"calls": 1, "total_usd": 0.01, "by_provider": {}},
        }
        status, warns = _verdict(report)
        assert status == "YELLOW"


class TestCollect:
    @pytest.mark.unit
    def test_collect_returns_all_layers(self):
        report = collect(1)
        assert "hook" in report
        assert "boot" in report
        assert "f8" in report
        assert "skill" in report
        assert "cost" in report
        assert "window_days" in report
