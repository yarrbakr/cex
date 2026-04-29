"""Tests for cex_signal_watch.py -- signal polling and detection."""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_signal_watch import find_signals, load_pids, log


# =============================================================================
# Fixtures
# =============================================================================


@pytest.fixture
def signal_dir(tmp_path, monkeypatch):
    """Isolated signal directory."""
    sdir = tmp_path / ".cex" / "runtime" / "signals"
    sdir.mkdir(parents=True)
    monkeypatch.setattr("cex_signal_watch.SIGNAL_DIR", sdir)
    return sdir


def _write_signal(sdir, nucleus, status="complete", score=9.0, ts=None):
    """Helper: write a valid signal JSON file."""
    if ts is None:
        ts = datetime.now(timezone.utc).isoformat()
    data = {
        "nucleus": nucleus,
        "status": status,
        "quality_score": score,
        "timestamp": ts,
    }
    fname = f"signal_{nucleus}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    path = sdir / fname
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


# =============================================================================
# find_signals
# =============================================================================


class TestFindSignals:
    @pytest.mark.unit
    def test_detects_signal_file(self, signal_dir):
        _write_signal(signal_dir, "n03")
        found = find_signals({"n03"}, "")
        assert "n03" in found
        assert found["n03"]["status"] == "complete"

    @pytest.mark.unit
    def test_empty_directory(self, signal_dir):
        found = find_signals({"n01", "n02"}, "")
        assert len(found) == 0

    @pytest.mark.unit
    def test_filters_by_nucleus(self, signal_dir):
        _write_signal(signal_dir, "n01")
        _write_signal(signal_dir, "n05")
        found = find_signals({"n01"}, "")
        assert "n01" in found
        assert "n05" not in found

    @pytest.mark.unit
    def test_since_filter(self, signal_dir):
        old_ts = "2020-01-01T00:00:00+00:00"
        _write_signal(signal_dir, "n02", ts=old_ts)
        found = find_signals({"n02"}, "2025-01-01T00:00:00+00:00")
        assert len(found) == 0

    @pytest.mark.unit
    def test_ignores_malformed_json(self, signal_dir):
        bad = signal_dir / "signal_n03_20260101_000000.json"
        bad.write_text("{invalid json", encoding="utf-8")
        found = find_signals({"n03"}, "")
        assert len(found) == 0

    @pytest.mark.unit
    def test_missing_signal_dir(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_signal_watch.SIGNAL_DIR",
                            tmp_path / "nonexistent")
        found = find_signals({"n01"}, "")
        assert found == {}


# =============================================================================
# load_pids
# =============================================================================


class TestLoadPids:
    @pytest.mark.unit
    def test_valid_pid_file(self, tmp_path):
        pf = tmp_path / "spawn_pids.txt"
        pf.write_text("12345 n03 claude sess1 2026-04-01\n", encoding="utf-8")
        pids = load_pids(str(pf))
        assert pids["n03"] == 12345

    @pytest.mark.unit
    def test_missing_pid_file(self, tmp_path):
        pids = load_pids(str(tmp_path / "missing.txt"))
        assert pids == {}
