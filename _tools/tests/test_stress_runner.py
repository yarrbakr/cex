"""Tests for cex_stress_runner.py -- experiment runner for stress tests."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_stress_runner import (
    MODEL_MAP,
    TSV_HEADER,
    WAVE_MAP,
    _build_minimal_prompt,
    _build_natural_prompt,
    _f_pass_rate,
    _fmt_flag,
    _safe_avg,
    load_results,
    parse_frontmatter,
    record_result,
)


# ======================================================================
# Constants
# ======================================================================

class TestConstants:
    def test_model_map_has_cli(self):
        for model, cfg in MODEL_MAP.items():
            assert "cli" in cfg
            assert "model_flag" in cfg

    def test_wave_map_covers_tasks(self):
        all_tasks = []
        for tasks in WAVE_MAP.values():
            all_tasks.extend(tasks)
        # T01-T09 should be covered
        for i in range(1, 10):
            assert f"T0{i}" in all_tasks

    def test_tsv_header(self):
        assert "task_id" in TSV_HEADER
        assert "model" in TSV_HEADER
        assert "structural_score" in TSV_HEADER


# ======================================================================
# parse_frontmatter
# ======================================================================

class TestParseFrontmatter:
    def test_valid_frontmatter(self):
        text = '---\nid: test\nkind: agent\nquality: 8.5\n---\n# Body'
        fm = parse_frontmatter(text)
        assert fm["id"] == "test"
        assert fm["kind"] == "agent"
        assert fm["quality"] == "8.5"

    def test_no_frontmatter(self):
        text = "# Just markdown\nNo frontmatter."
        fm = parse_frontmatter(text)
        assert fm == {}

    def test_quoted_values(self):
        text = '---\ntitle: "My Title"\n---\n'
        fm = parse_frontmatter(text)
        assert fm["title"] == "My Title"

    def test_list_values(self):
        text = '---\ntags: [F6, F7, F8]\n---\n'
        fm = parse_frontmatter(text)
        assert isinstance(fm["tags"], list)
        assert "F6" in fm["tags"]


# ======================================================================
# Display helpers
# ======================================================================

class TestFmtFlag:
    def test_pass(self):
        assert _fmt_flag("1") == "+"

    def test_fail(self):
        assert _fmt_flag("0") == "-"

    def test_unknown(self):
        assert _fmt_flag("?") == "?"


class TestSafeAvg:
    def test_numeric(self):
        assert _safe_avg(["7.0", "8.0", "9.0"]) == 8.0

    def test_with_non_numeric(self):
        assert _safe_avg(["7.0", "N/A", "9.0"]) == 8.0

    def test_empty(self):
        assert _safe_avg([]) == 0.0


class TestFPassRate:
    def test_all_pass(self):
        rows = [{"F1": "1", "F2": "1", "F3": "1", "F4": "1",
                 "F5": "1", "F6": "1", "F7": "1", "F8": "1"}]
        assert _f_pass_rate(rows) == 100.0

    def test_half_pass(self):
        rows = [{"F1": "1", "F2": "0", "F3": "1", "F4": "0",
                 "F5": "1", "F6": "0", "F7": "1", "F8": "0"}]
        assert _f_pass_rate(rows) == 50.0

    def test_unknowns_excluded(self):
        rows = [{"F1": "1", "F2": "?", "F3": "?", "F4": "?",
                 "F5": "?", "F6": "?", "F7": "?", "F8": "0"}]
        assert _f_pass_rate(rows) == 50.0


# ======================================================================
# TSV I/O
# ======================================================================

class TestRecordAndLoadResults:
    def test_round_trip(self, tmp_path, monkeypatch):
        import cex_stress_runner
        monkeypatch.setattr(cex_stress_runner, "RESULTS_DIR", tmp_path)
        monkeypatch.setattr(cex_stress_runner, "RESULTS_FILE",
                            tmp_path / "test_results.tsv")

        result = {
            "timestamp": "2026-04-29 10:00:00",
            "task_id": "T01",
            "model": "opus",
            "mode": "A",
            "F1": "1", "F2": "1", "F3": "0", "F4": "1",
            "F5": "0", "F6": "1", "F7": "1", "F8": "1",
            "structural_score": "8",
            "time_s": "45",
            "notes": "test run",
        }
        record_result(result)
        rows = load_results()
        assert len(rows) == 1
        assert rows[0]["task_id"] == "T01"
        assert rows[0]["model"] == "opus"
