"""Tests for cex_auto_research.py -- versioned self-improving artifact evolution."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_auto_research import load_state, save_state, append_log


# ======================================================================
# State Management
# ======================================================================

class TestLoadState:
    def test_default_when_no_file(self, tmp_path, monkeypatch):
        import cex_auto_research
        monkeypatch.setattr(cex_auto_research, "STATE_FILE",
                            tmp_path / "nonexistent.json")
        state = load_state()
        assert state["cycle"] == 0
        assert state["total_improved"] == 0
        assert state["mode"] == "preflight"
        assert state["history"] == []

    def test_loads_existing_state(self, tmp_path, monkeypatch):
        import cex_auto_research
        sf = tmp_path / "state.json"
        sf.write_text(json.dumps({
            "cycle": 5,
            "last_run": "2026-01-01",
            "total_improved": 10,
            "total_rejected": 2,
            "total_scanned": 50,
            "model": "qwen3:14b",
            "mode": "yolo",
            "history": [{"cycle": 1}],
        }), encoding="utf-8")
        monkeypatch.setattr(cex_auto_research, "STATE_FILE", sf)
        state = load_state()
        assert state["cycle"] == 5
        assert state["total_improved"] == 10
        assert state["mode"] == "yolo"

    def test_handles_corrupt_json(self, tmp_path, monkeypatch):
        import cex_auto_research
        sf = tmp_path / "bad.json"
        sf.write_text("NOT JSON", encoding="utf-8")
        monkeypatch.setattr(cex_auto_research, "STATE_FILE", sf)
        state = load_state()
        assert state["cycle"] == 0


class TestSaveState:
    def test_writes_json(self, tmp_path, monkeypatch):
        import cex_auto_research
        sf = tmp_path / "runtime" / "state.json"
        monkeypatch.setattr(cex_auto_research, "STATE_FILE", sf)
        state = {"cycle": 3, "total_improved": 7}
        save_state(state)
        assert sf.exists()
        loaded = json.loads(sf.read_text(encoding="utf-8"))
        assert loaded["cycle"] == 3

    def test_creates_parent_dirs(self, tmp_path, monkeypatch):
        import cex_auto_research
        sf = tmp_path / "deep" / "nested" / "state.json"
        monkeypatch.setattr(cex_auto_research, "STATE_FILE", sf)
        save_state({"cycle": 0})
        assert sf.exists()


class TestAppendLog:
    def test_appends_jsonl(self, tmp_path, monkeypatch):
        import cex_auto_research
        lf = tmp_path / "log.jsonl"
        monkeypatch.setattr(cex_auto_research, "LOG_FILE", lf)
        append_log({"event": "scan", "count": 5})
        append_log({"event": "build", "count": 1})
        lines = lf.read_text(encoding="utf-8").strip().split("\n")
        assert len(lines) == 2
        assert json.loads(lines[0])["event"] == "scan"
        assert json.loads(lines[1])["event"] == "build"

    def test_creates_parent_dirs(self, tmp_path, monkeypatch):
        import cex_auto_research
        lf = tmp_path / "deep" / "log.jsonl"
        monkeypatch.setattr(cex_auto_research, "LOG_FILE", lf)
        append_log({"x": 1})
        assert lf.exists()
