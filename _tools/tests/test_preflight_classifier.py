"""Tests for cex_preflight_classifier.py -- Task difficulty prediction."""

import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_preflight_classifier import classify_task, load_task, record_result


# =============================================================================
# Import
# =============================================================================


class TestImport:
    @pytest.mark.unit
    def test_imports_without_error(self):
        import cex_preflight_classifier
        assert hasattr(cex_preflight_classifier, "classify_task")
        assert hasattr(cex_preflight_classifier, "load_task")
        assert hasattr(cex_preflight_classifier, "record_result")
        assert hasattr(cex_preflight_classifier, "query_ollama")
        assert hasattr(cex_preflight_classifier, "show_results")


# =============================================================================
# classify_task (mocked LLM)
# =============================================================================


class TestClassifyTask:
    @pytest.mark.unit
    def test_classify_returns_expected_keys(self):
        """Classify with mocked Ollama response."""
        mock_response = (
            "F1: 2\nF2: 3\nF3: 4\nF4: 3\nF5: 2\nF6: 4\nF7: 3\nF8: 2\ntier: mid"
        )
        task = {
            "task_id": "T01",
            "target_kind": "knowledge_card",
            "target_pillar": "P01",
            "complexity": "medium",
            "task_description": "Build a knowledge card about AI safety",
        }
        with patch("cex_preflight_classifier.query_ollama", return_value=mock_response):
            result = classify_task(task)
        assert result["task_id"] == "T01"
        assert result["predicted_tier"] == "mid"
        assert result["F1"] == 2
        assert result["F6"] == 4
        assert result["time_s"] >= 0

    @pytest.mark.unit
    def test_classify_handles_garbage_response(self):
        """When Ollama returns garbage, scores default to 0."""
        task = {
            "task_id": "T99",
            "target_kind": "unknown",
            "target_pillar": "P00",
            "complexity": "low",
            "task_description": "test",
        }
        with patch("cex_preflight_classifier.query_ollama", return_value="no parseable data"):
            result = classify_task(task)
        assert result["predicted_tier"] == "unknown"
        for stage in ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8"]:
            assert result[stage] == 0

    @pytest.mark.unit
    def test_classify_premium_tier(self):
        """Verify premium tier is correctly parsed."""
        mock_response = "F1: 5\nF2: 5\nF3: 5\nF4: 5\nF5: 5\nF6: 5\nF7: 5\nF8: 5\ntier: premium"
        task = {
            "task_id": "T05",
            "target_kind": "workflow",
            "target_pillar": "P12",
            "complexity": "high",
            "task_description": "Complex workflow with many dependencies",
        }
        with patch("cex_preflight_classifier.query_ollama", return_value=mock_response):
            result = classify_task(task)
        assert result["predicted_tier"] == "premium"
        assert all(result[f"F{i}"] == 5 for i in range(1, 9))


# =============================================================================
# record_result
# =============================================================================


class TestRecordResult:
    @pytest.mark.unit
    def test_record_creates_tsv(self, tmp_path):
        """Record writes a TSV file with header + data row."""
        result = {
            "task_id": "T01",
            "kind": "agent",
            "complexity": "medium",
            "F1": 2, "F2": 3, "F3": 4, "F4": 3,
            "F5": 2, "F6": 4, "F7": 3, "F8": 2,
            "predicted_tier": "mid",
            "time_s": 1.5,
            "raw_response": "test response",
        }
        tsv_file = tmp_path / "predictions.tsv"
        with patch("cex_preflight_classifier.RESULTS_FILE", tsv_file):
            record_result(result)
        text = tsv_file.read_text(encoding="utf-8")
        lines = text.strip().split("\n")
        assert len(lines) == 2  # header + 1 data row
        assert "task_id" in lines[0]
        assert "T01" in lines[1]

    @pytest.mark.unit
    def test_record_appends_without_duplicate_header(self, tmp_path):
        """Second record call does not add another header."""
        result = {
            "task_id": "T02", "kind": "workflow", "complexity": "high",
            "F1": 3, "F2": 3, "F3": 3, "F4": 3,
            "F5": 3, "F6": 3, "F7": 3, "F8": 3,
            "predicted_tier": "premium", "time_s": 2.0, "raw_response": "ok",
        }
        tsv_file = tmp_path / "predictions.tsv"
        with patch("cex_preflight_classifier.RESULTS_FILE", tsv_file):
            record_result(result)
            record_result(result)
        text = tsv_file.read_text(encoding="utf-8")
        lines = text.strip().split("\n")
        assert len(lines) == 3  # header + 2 data rows


# =============================================================================
# load_task -- edge case
# =============================================================================


class TestLoadTask:
    @pytest.mark.unit
    def test_load_nonexistent_task_exits(self):
        """Loading a task that does not exist calls sys.exit."""
        with pytest.raises(SystemExit):
            load_task("T_NONEXISTENT_999")
