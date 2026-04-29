"""Tests for cex_orchestrate.py -- between-wave consolidation helper."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_orchestrate import (
    WaveReport,
    archive_signals,
    count_artifacts,
    safety_net_signals,
)


# ======================================================================
# WaveReport
# ======================================================================

class TestWaveReport:
    def test_str_pass(self):
        wr = WaveReport(
            mission="TEST", wave=1, signals_found=3, signals_expected=3,
            artifacts=3, archived=3, committed=True,
            wrappers_surviving=0, status="PASS", elapsed_s=10.0,
        )
        s = str(wr)
        assert "PASS" in s
        assert "TEST" in s
        assert "W1" in s

    def test_str_fail(self):
        wr = WaveReport(
            mission="M1", wave=2, signals_found=0, signals_expected=3,
            artifacts=0, archived=0, committed=False,
            wrappers_surviving=2, status="FAIL", elapsed_s=5.0,
        )
        s = str(wr)
        assert "FAIL" in s
        assert "0/3" in s

    def test_str_partial(self):
        wr = WaveReport(
            mission="M1", wave=1, signals_found=1, signals_expected=3,
            artifacts=1, archived=1, committed=True,
            wrappers_surviving=0, status="PARTIAL", elapsed_s=20.0,
        )
        assert "PARTIAL" in str(wr)


# ======================================================================
# count_artifacts
# ======================================================================

class TestCountArtifacts:
    def test_empty_dir(self, tmp_path):
        assert count_artifacts(tmp_path) == 0

    def test_nonexistent_dir(self, tmp_path):
        assert count_artifacts(tmp_path / "nope") == 0

    def test_counts_md_only(self, tmp_path):
        (tmp_path / "a.md").write_text("hello", encoding="utf-8")
        (tmp_path / "b.md").write_text("world", encoding="utf-8")
        (tmp_path / "c.txt").write_text("skip", encoding="utf-8")
        assert count_artifacts(tmp_path) == 2


# ======================================================================
# archive_signals
# ======================================================================

class TestArchiveSignals:
    def test_archive_matching_mission(self, tmp_path, monkeypatch):
        import cex_orchestrate
        monkeypatch.setattr(cex_orchestrate, "SIGNAL_DIR", tmp_path / "signals")
        monkeypatch.setattr(cex_orchestrate, "ARCHIVE_DIR", tmp_path / "archive")

        sig_dir = tmp_path / "signals"
        sig_dir.mkdir()

        # Matching signal
        sig1 = sig_dir / "signal_n01_12345.json"
        sig1.write_text(json.dumps({"mission": "TEST_M"}), encoding="utf-8")

        # Non-matching signal
        sig2 = sig_dir / "signal_n02_12345.json"
        sig2.write_text(json.dumps({"mission": "OTHER"}), encoding="utf-8")

        archived = archive_signals("TEST_M")
        assert archived == 1
        assert not sig1.exists()
        assert sig2.exists()

    def test_archive_no_signals(self, tmp_path, monkeypatch):
        import cex_orchestrate
        monkeypatch.setattr(cex_orchestrate, "SIGNAL_DIR", tmp_path / "empty")
        assert archive_signals("NONEXIST") == 0


# ======================================================================
# safety_net_signals
# ======================================================================

class TestSafetyNetSignals:
    def test_nonexistent_dir(self, tmp_path):
        found = set()
        result = safety_net_signals("M", tmp_path / "nope", found)
        assert result == 0
