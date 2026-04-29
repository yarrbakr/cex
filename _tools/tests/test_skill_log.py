"""Tests for cex_skill_log.py -- Skill auto-fire telemetry logging."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_skill_log


class TestLogFire:
    @pytest.mark.unit
    def test_writes_jsonl(self, tmp_path, monkeypatch):
        log_path = tmp_path / "skill_log.jsonl"
        monkeypatch.setattr(cex_skill_log, "LOG", log_path)
        rc = cex_skill_log.log_fire("test_skill", note="hello", session="s123")
        assert rc == 0
        assert log_path.exists()
        line = json.loads(log_path.read_text(encoding="utf-8").strip())
        assert line["skill"] == "test_skill"
        assert line["note"] == "hello"
        assert line["session"] == "s123"

    @pytest.mark.unit
    def test_truncates_note(self, tmp_path, monkeypatch):
        log_path = tmp_path / "skill_log.jsonl"
        monkeypatch.setattr(cex_skill_log, "LOG", log_path)
        long_note = "x" * 1000
        cex_skill_log.log_fire("skill2", note=long_note)
        line = json.loads(log_path.read_text(encoding="utf-8").strip())
        assert len(line["note"]) == 500

    @pytest.mark.unit
    def test_default_nucleus(self, tmp_path, monkeypatch):
        log_path = tmp_path / "skill_log.jsonl"
        monkeypatch.setattr(cex_skill_log, "LOG", log_path)
        monkeypatch.delenv("CEX_NUCLEUS", raising=False)
        cex_skill_log.log_fire("skill3")
        line = json.loads(log_path.read_text(encoding="utf-8").strip())
        assert line["nucleus"] == "n07"

    @pytest.mark.unit
    def test_custom_nucleus(self, tmp_path, monkeypatch):
        log_path = tmp_path / "skill_log.jsonl"
        monkeypatch.setattr(cex_skill_log, "LOG", log_path)
        monkeypatch.setenv("CEX_NUCLEUS", "n03")
        cex_skill_log.log_fire("skill4")
        line = json.loads(log_path.read_text(encoding="utf-8").strip())
        assert line["nucleus"] == "n03"

    @pytest.mark.unit
    def test_never_raises(self, monkeypatch):
        # Even with a broken path, log_fire should return 0 (never raises)
        monkeypatch.setattr(cex_skill_log, "LOG", Path("/nonexistent/deep/path/log.jsonl"))
        rc = cex_skill_log.log_fire("skill5")
        assert rc == 0


class TestMain:
    @pytest.mark.unit
    def test_basic_invocation(self, tmp_path, monkeypatch):
        log_path = tmp_path / "skill_log.jsonl"
        monkeypatch.setattr(cex_skill_log, "LOG", log_path)
        rc = cex_skill_log.main(["my_skill", "--note", "test note"])
        assert rc == 0
        assert log_path.exists()
