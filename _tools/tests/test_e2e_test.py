"""Tests for cex_e2e_test.py -- E2E test runner functions."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_e2e_test as e2e


class TestParseTrace:
    def test_full_trace(self):
        output = (
            "CEX 8F Runner | knowledge_card | P01\n"
            "F1 CONSTRAIN: kind=kc\n"
            "F2 BECOME: loaded\n"
            "F3 INJECT: kc_kc.md\n"
            "F4 REASON: plan\n"
            "F5 CALL: tools\n"
            "F6 PRODUCE: generated\n"
            "F7 GOVERN: checked\n"
            "F8 COLLABORATE: saved\n"
            "Verdict: PASS (6/6 gates, 0 retries)\n"
            "Artifact: 500 words\n"
            "Output: /tmp/test.md\n"
        )
        trace = e2e.parse_trace(output)
        assert trace["kind"] == "knowledge_card"
        assert trace["pillar"] == "P01"
        assert len(trace["functions_fired"]) == 8
        assert trace["verdict"] == "PASS"
        assert trace["gates_passed"] == 6
        assert trace["gates_total"] == 6
        assert trace["retries"] == 0
        assert trace["artifact_words"] == 500
        assert trace["output_path"] == "/tmp/test.md"

    def test_empty_output(self):
        trace = e2e.parse_trace("")
        assert trace["functions_fired"] == []
        assert trace["verdict"] == "UNKNOWN"
        assert trace["kind"] == ""

    def test_partial_trace(self):
        output = "F1 CONSTRAIN: kind=kc\nF2 BECOME: loaded\n"
        trace = e2e.parse_trace(output)
        assert "F1" in trace["functions_fired"]
        assert "F2" in trace["functions_fired"]
        assert "F8" not in trace["functions_fired"]

    def test_prompt_detection(self):
        output = "=== STRUCTURED PROMPT ===\nCONSTRAINTS: ...\nIDENTITY: ...\n"
        trace = e2e.parse_trace(output)
        assert trace["has_prompt"] is True

    def test_fail_verdict(self):
        output = "Verdict: FAIL (3/6 gates, 2 retries)"
        trace = e2e.parse_trace(output)
        assert trace["verdict"] == "FAIL"
        assert trace["gates_passed"] == 3
        assert trace["retries"] == 2


class TestCompareGold:
    def test_same_structure(self, tmp_path):
        gold = tmp_path / "gold.md"
        gold.write_text("## Section A\n## Section B\n## Section C\n", encoding="utf-8")
        artifact = tmp_path / "artifact.md"
        artifact.write_text("## Section A\n## Section B\n## Section C\n", encoding="utf-8")

        # Monkey-patch CEX_ROOT to tmp_path
        import cex_e2e_test
        orig = cex_e2e_test.CEX_ROOT
        cex_e2e_test.CEX_ROOT = tmp_path
        try:
            result = e2e.compare_gold(str(artifact), "gold.md")
            assert result["match"] is True
            assert result["similarity"] == 1.0
        finally:
            cex_e2e_test.CEX_ROOT = orig

    def test_gold_missing(self, tmp_path):
        import cex_e2e_test
        orig = cex_e2e_test.CEX_ROOT
        cex_e2e_test.CEX_ROOT = tmp_path
        try:
            result = e2e.compare_gold("/tmp/art.md", "nonexistent.md")
            assert result["match"] is False
        finally:
            cex_e2e_test.CEX_ROOT = orig


class TestFLabels:
    def test_eight_labels(self):
        assert len(e2e.F_LABELS) == 8
        assert "CONSTRAIN" in e2e.F_LABELS
        assert "COLLABORATE" in e2e.F_LABELS


class TestWriteReport:
    def test_writes_json(self, tmp_path, monkeypatch):
        monkeypatch.setattr(e2e, "RESULTS_PATH", tmp_path / "results.json")
        results = [{"name": "test", "status": "PASS", "kinds_tested": []}]
        config = {"version": "1.0.0"}
        e2e.write_report(results, config)
        assert (tmp_path / "results.json").exists()
        import json
        data = json.loads((tmp_path / "results.json").read_text(encoding="utf-8"))
        assert data["summary"]["passed"] == 1
