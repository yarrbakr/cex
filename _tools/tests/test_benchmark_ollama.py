"""Tests for cex_benchmark_ollama.py -- Ollama benchmarking functions."""

import json
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_benchmark_ollama as bo


class TestScoreOutput:
    def test_empty_output(self):
        task = {"expected_kind": "knowledge_card", "expected_pillar": "P01"}
        scores = bo.score_output("", task)
        assert scores["total_score"] == 0.0
        assert not scores["has_frontmatter"]

    def test_frontmatter_present(self):
        output = "---\nid: test\nkind: knowledge_card\ntitle: Test\nversion: 1.0\n---\n# Test\n"
        task = {"expected_kind": "knowledge_card", "expected_pillar": None}
        scores = bo.score_output(output, task)
        assert scores["has_frontmatter"] is True
        assert scores["frontmatter_valid"] is True
        assert scores["kind_correct"] is True

    def test_kind_mismatch(self):
        output = "---\nid: t\nkind: agent\ntitle: T\nversion: 1.0\n---\n# T\n"
        task = {"expected_kind": "knowledge_card", "expected_pillar": None}
        scores = bo.score_output(output, task)
        assert scores["kind_correct"] is False

    def test_json_output(self):
        output = '{"kind": "webhook", "pillar": "P04"}'
        task = {"expected_kind": "webhook", "expected_pillar": "P04"}
        scores = bo.score_output(output, task)
        assert scores["is_json"] is True
        assert scores["json_valid"] is True
        assert scores["kind_correct"] is True

    def test_headings_and_tables(self):
        output = (
            "---\nid: t\nkind: kc\ntitle: T\nversion: 1.0\npillar: P01\n---\n"
            "## Section One\n\n## Section Two\n\n## Section Three\n\n"
            "| Col | Col |\n|-----|-----|\n| a   | b   |\n\n"
            "Some more text. " * 20
        )
        task = {"expected_kind": "kc", "expected_pillar": "P01"}
        scores = bo.score_output(output, task)
        assert scores["has_headings"] >= 3
        assert scores["has_tables"] >= 1
        assert scores["total_score"] >= 5.0

    def test_score_capped_at_10(self):
        output = (
            "---\nid: t\nkind: kc\ntitle: T\nversion: 1.0\npillar: P01\n---\n"
            "## S1\n## S2\n## S3\n| a | b |\n| c | d |\n"
            + "word " * 200
            + '{"kind": "kc"}'
        )
        task = {"expected_kind": "kc", "expected_pillar": "P01"}
        scores = bo.score_output(output, task)
        assert scores["total_score"] <= 10.0


class TestBenchmarkTasks:
    def test_tasks_have_required_fields(self):
        for task in bo.BENCHMARK_TASKS:
            assert "id" in task
            assert "name" in task
            assert "prompt" in task

    def test_at_least_5_tasks(self):
        assert len(bo.BENCHMARK_TASKS) >= 5


class TestRunOllama:
    @patch("urllib.request.urlopen")
    def test_success(self, mock_urlopen):
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps({
            "response": "Test output",
            "eval_count": 100,
            "eval_duration": 1000000000,
        }).encode("utf-8")
        mock_resp.__enter__ = lambda s: s
        mock_resp.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_resp

        result = bo.run_ollama("test:model", "test prompt", timeout=10)
        assert result["success"] is True
        assert result["output"] == "Test output"

    @patch("urllib.request.urlopen")
    def test_connection_failure(self, mock_urlopen):
        import urllib.error
        mock_urlopen.side_effect = urllib.error.URLError("Connection refused")
        result = bo.run_ollama("test:model", "test prompt", timeout=5)
        assert result["success"] is False
        assert "offline" in result["error"].lower() or "connection" in result["error"].lower()
