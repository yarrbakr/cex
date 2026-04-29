"""Tests for signal_writer.py."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from signal_writer import write_signal, VALID_NUCLEI


class TestWriteSignal:
    def test_valid_signal(self, tmp_path, monkeypatch):
        monkeypatch.setattr("signal_writer.SIGNAL_DIR", tmp_path)
        path = write_signal("n03", "complete", 9.0)
        assert Path(path).exists()
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        assert data["nucleus"] == "n03"
        assert data["status"] == "complete"
        assert data["quality_score"] == 9.0

    def test_mission_phase(self, tmp_path, monkeypatch):
        monkeypatch.setattr("signal_writer.SIGNAL_DIR", tmp_path)
        path = write_signal("w1", "complete", 8.5, mission="TEST_MISSION", wave=1)
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        assert data["mission_phase"] == "w1"
        assert data["wave"] == 1
        assert data["mission"] == "TEST_MISSION"
        assert "test_mission" in Path(path).name.lower()

    def test_invalid_nucleus_raises(self):
        with pytest.raises(ValueError, match="Invalid nucleus"):
            write_signal("invalid_nucleus", "complete", 9.0)

    def test_invalid_quality_raises(self, tmp_path, monkeypatch):
        monkeypatch.setattr("signal_writer.SIGNAL_DIR", tmp_path)
        with pytest.raises(ValueError, match="quality_score"):
            write_signal("n03", "complete", 15.0)

    def test_invalid_status_raises(self, tmp_path, monkeypatch):
        monkeypatch.setattr("signal_writer.SIGNAL_DIR", tmp_path)
        with pytest.raises(ValueError, match="Invalid status"):
            write_signal("n03", "INVALID STATUS!", 9.0)

    def test_extra_fields(self, tmp_path, monkeypatch):
        monkeypatch.setattr("signal_writer.SIGNAL_DIR", tmp_path)
        path = write_signal("n05", "complete", 8.0, custom_field="test_value")
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        assert data["custom_field"] == "test_value"

    def test_uppercase_nucleus_normalized(self, tmp_path, monkeypatch):
        monkeypatch.setattr("signal_writer.SIGNAL_DIR", tmp_path)
        path = write_signal("N03", "complete", 9.0)
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        assert data["nucleus"] == "n03"


class TestValidNuclei:
    def test_all_seven(self):
        assert len(VALID_NUCLEI) == 7
        for i in range(1, 8):
            assert f"n{i:02d}" in VALID_NUCLEI
