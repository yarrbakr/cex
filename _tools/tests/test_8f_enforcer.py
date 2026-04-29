"""Tests for cex_8f_enforcer.py -- 8F compliance tracking."""

import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_8f_enforcer import (STAGES, _load_state, _save_state, _state_path,
                              check_session, mark_stage, parse_transcript)


class TestMarkStage:
    """mark_stage records F-stage markers for a session."""

    @pytest.mark.unit
    def test_mark_valid_stage(self, tmp_path):
        with patch("cex_8f_enforcer.STATE_DIR", tmp_path):
            state = mark_stage("test_session_1", "F1", kind="agent")
            assert "F1" in state["stages"]
            assert state["kind"] == "agent"
            assert state["session_id"] == "test_session_1"

    @pytest.mark.unit
    def test_mark_multiple_stages(self, tmp_path):
        with patch("cex_8f_enforcer.STATE_DIR", tmp_path):
            mark_stage("sess_multi", "F1")
            mark_stage("sess_multi", "F3")
            state = mark_stage("sess_multi", "F6")
            assert "F1" in state["stages"]
            assert "F3" in state["stages"]
            assert "F6" in state["stages"]

    @pytest.mark.unit
    def test_mark_invalid_stage_raises(self, tmp_path):
        with patch("cex_8f_enforcer.STATE_DIR", tmp_path):
            with pytest.raises(ValueError, match="Invalid stage"):
                mark_stage("sess_bad", "F99")

    @pytest.mark.unit
    def test_mark_lowercase_normalized(self, tmp_path):
        with patch("cex_8f_enforcer.STATE_DIR", tmp_path):
            state = mark_stage("sess_case", "f2")
            assert "F2" in state["stages"]


class TestCheckSession:
    """check_session validates compliance for a session."""

    @pytest.mark.unit
    def test_complete_session(self, tmp_path):
        with patch("cex_8f_enforcer.STATE_DIR", tmp_path), \
             patch("cex_8f_enforcer.COMPLIANCE_LOG", tmp_path / "log.jsonl"):
            for stage in STAGES:
                mark_stage("sess_complete", stage)
            report = check_session("sess_complete")
            assert report["complete"] is True
            assert report["compliance_pct"] == 100.0
            assert report["stages_missing"] == []

    @pytest.mark.unit
    def test_incomplete_session(self, tmp_path):
        with patch("cex_8f_enforcer.STATE_DIR", tmp_path), \
             patch("cex_8f_enforcer.COMPLIANCE_LOG", tmp_path / "log.jsonl"):
            mark_stage("sess_partial", "F1")
            mark_stage("sess_partial", "F6")
            report = check_session("sess_partial")
            assert report["complete"] is False
            assert report["compliance_pct"] == 25.0
            assert "F2" in report["stages_missing"]

    @pytest.mark.unit
    def test_empty_session(self, tmp_path):
        with patch("cex_8f_enforcer.STATE_DIR", tmp_path), \
             patch("cex_8f_enforcer.COMPLIANCE_LOG", tmp_path / "log.jsonl"):
            report = check_session("sess_empty")
            assert report["complete"] is False
            assert report["compliance_pct"] == 0.0
            assert len(report["stages_missing"]) == 8


class TestParseTranscript:
    """parse_transcript extracts F-stage markers from transcript files."""

    @pytest.mark.unit
    def test_parse_finds_markers(self, tmp_path):
        transcript = tmp_path / "transcript.txt"
        transcript.write_text(
            "=== F1 CONSTRAIN ===\nSome text\n"
            "=== F2 BECOME ===\nMore text\n"
            "=== F6 PRODUCE ===\nOutput here\n",
            encoding="utf-8",
        )
        with patch("cex_8f_enforcer.STATE_DIR", tmp_path), \
             patch("cex_8f_enforcer.COMPLIANCE_LOG", tmp_path / "log.jsonl"):
            report = parse_transcript(str(transcript), "sess_parse")
            assert "F1" in report["stages_fired"]
            assert "F2" in report["stages_fired"]
            assert "F6" in report["stages_fired"]

    @pytest.mark.unit
    def test_parse_nonexistent_file(self, tmp_path):
        result = parse_transcript(str(tmp_path / "nope.txt"), "sess_nope")
        assert "error" in result
