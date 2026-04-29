"""Tests for cex_skill_autocreate.py -- Auto-generate skills from task traces."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_skill_autocreate import (
    compute_trace_hash,
    count_unique_tools,
    derive_auto_name,
    derive_prerequisites,
    derive_task_goal,
    detect_task_error,
    extract_successful_calls,
    is_registered,
    load_index,
    load_trace,
    process_trace,
    summarize_calls,
)


def _write_trace(path, events):
    with open(path, "w", encoding="ascii") as f:
        for ev in events:
            f.write(json.dumps(ev) + "\n")


class TestLoadTrace:
    @pytest.mark.unit
    def test_load_valid(self, tmp_path):
        trace = tmp_path / "trace.jsonl"
        _write_trace(trace, [{"tool": "Read", "status": "success"}])
        events = load_trace(trace)
        assert len(events) == 1

    @pytest.mark.unit
    def test_skip_malformed_lines(self, tmp_path):
        trace = tmp_path / "trace.jsonl"
        trace.write_text('{"ok": true}\nnot json\n{"ok": false}\n', encoding="ascii")
        events = load_trace(trace)
        assert len(events) == 2


class TestDetectTaskError:
    @pytest.mark.unit
    def test_no_error(self):
        assert detect_task_error([{"status": "success"}]) is False

    @pytest.mark.unit
    def test_with_error(self):
        assert detect_task_error([{"status": "error"}]) is True

    @pytest.mark.unit
    def test_terminal_error(self):
        assert detect_task_error([{"error": "boom", "terminal": True}]) is True


class TestExtractSuccessfulCalls:
    @pytest.mark.unit
    def test_filters_tools(self):
        events = [
            {"tool": "Read", "status": "success"},
            {"tool": "Write", "status": "error"},
            {"tool": "Edit", "status": "ok"},
            {"type": "message"},  # no tool
        ]
        calls = extract_successful_calls(events)
        assert len(calls) == 2


class TestDeriveTaskGoal:
    @pytest.mark.unit
    def test_from_goal_field(self):
        events = [{"goal": "Build a knowledge card for testing"}]
        goal, conf = derive_task_goal(events)
        assert "knowledge card" in goal.lower()
        assert conf == 1.0

    @pytest.mark.unit
    def test_from_user_message(self):
        events = [{"user_message": "Create an agent for sales pipeline"}]
        goal, conf = derive_task_goal(events)
        assert conf == 0.8


class TestDeriveAutoName:
    @pytest.mark.unit
    def test_slug_generation(self):
        name = derive_auto_name("Build agent for sales", "abcdef1234")
        assert "build_agent_for_sales" in name
        assert "abcdef" in name


class TestCountUniqueTools:
    @pytest.mark.unit
    def test_counting(self):
        calls = [
            {"tool": "Read"}, {"tool": "Write"}, {"tool": "Read"}, {"tool": "Bash"}
        ]
        assert count_unique_tools(calls) == 3


class TestDerivePrereqs:
    @pytest.mark.unit
    def test_git_prereq(self):
        calls = [{"tool": "git_commit"}]
        prereqs = derive_prerequisites(calls)
        assert any("git" in p for p in prereqs)

    @pytest.mark.unit
    def test_no_special_tools(self):
        calls = [{"tool": "CustomTool"}]
        prereqs = derive_prerequisites(calls)
        assert "CEX repo context" in prereqs


class TestSummarizeCalls:
    @pytest.mark.unit
    def test_compress_consecutive(self):
        calls = [
            {"tool": "Edit", "args": {"file_path": "a.py"}},
            {"tool": "Edit", "args": {"file_path": "b.py"}},
            {"tool": "Read", "args": {"file_path": "c.py"}},
        ]
        summary = summarize_calls(calls)
        assert len(summary) == 2  # Edit x2 compressed + Read


class TestProcessTrace:
    @pytest.mark.unit
    def test_too_few_calls(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_skill_autocreate._INDEX_PATH", tmp_path / "idx.json")
        trace = tmp_path / "trace.jsonl"
        _write_trace(trace, [{"tool": "Read", "status": "success"}])
        assert process_trace(trace) is False

    @pytest.mark.unit
    def test_nonexistent_trace(self, tmp_path):
        assert process_trace(tmp_path / "nope.jsonl") is False

    @pytest.mark.unit
    def test_dry_run(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_skill_autocreate._INDEX_PATH", tmp_path / "idx.json")
        monkeypatch.setattr("cex_skill_autocreate._SKILLS_DIR", tmp_path / "skills")
        trace = tmp_path / "trace.jsonl"
        events = [
            {"tool": "Read", "status": "success", "goal": "Build an agent card for testing purposes"},
            {"tool": "Write", "status": "success"},
            {"tool": "Edit", "status": "success"},
            {"tool": "Bash", "status": "success"},
            {"tool": "Grep", "status": "success"},
            {"tool": "Glob", "status": "success"},
        ]
        _write_trace(trace, events)
        result = process_trace(trace, dry_run=True)
        assert result is True
