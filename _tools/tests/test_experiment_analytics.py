"""Tests for cex_experiment_analytics.py -- experiment result aggregation."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_experiment_analytics import (
    load_results,
    load_diff_log,
    extract_kind_from_path,
    quality_distribution,
    top_improved,
    stubbornly_low,
    hypothesis_success_rate,
    diff_log_analysis,
)


# ======================================================================
# load_results
# ======================================================================

class TestLoadResults:
    def test_loads_tsv(self, tmp_path, monkeypatch):
        import cex_experiment_analytics
        tsv = tmp_path / "results.tsv"
        tsv.write_text(
            "timestamp\tfile\tround\tquality\tdensity\tstatus\tdescription\n"
            "2026-04-01\ttest.md\t1\t8.5\t0.85\tkeep\tdensity fix\n"
            "2026-04-02\ttest.md\t2\t9.0\t0.90\tkeep\ttable add\n",
            encoding="utf-8",
        )
        monkeypatch.setattr(cex_experiment_analytics, "RESULTS_FILE", tsv)
        records = load_results()
        assert len(records) == 2
        assert records[0]["quality"] == 8.5
        assert records[1]["round"] == 2

    def test_empty_file(self, tmp_path, monkeypatch):
        import cex_experiment_analytics
        tsv = tmp_path / "empty.tsv"
        tsv.write_text("", encoding="utf-8")
        monkeypatch.setattr(cex_experiment_analytics, "RESULTS_FILE", tsv)
        records = load_results()
        assert records == []

    def test_nonexistent_file(self, tmp_path, monkeypatch):
        import cex_experiment_analytics
        monkeypatch.setattr(cex_experiment_analytics, "RESULTS_FILE",
                            tmp_path / "nope.tsv")
        records = load_results()
        assert records == []

    def test_since_filter(self, tmp_path, monkeypatch):
        import cex_experiment_analytics
        tsv = tmp_path / "results.tsv"
        tsv.write_text(
            "timestamp\tfile\tround\tquality\tdensity\tstatus\tdescription\n"
            "2026-03-01\told.md\t1\t7.0\t0.80\tkeep\told\n"
            "2026-04-15\tnew.md\t1\t9.0\t0.90\tkeep\tnew\n",
            encoding="utf-8",
        )
        monkeypatch.setattr(cex_experiment_analytics, "RESULTS_FILE", tsv)
        records = load_results(since="2026-04-01")
        assert len(records) == 1
        assert records[0]["file"] == "new.md"


# ======================================================================
# load_diff_log
# ======================================================================

class TestLoadDiffLog:
    def test_loads_jsonl(self, tmp_path, monkeypatch):
        import cex_experiment_analytics
        jl = tmp_path / "diff_log.jsonl"
        jl.write_text(
            json.dumps({"timestamp": "2026-04-01", "kept": True, "delta": 0.5}) + "\n"
            + json.dumps({"timestamp": "2026-04-02", "kept": False, "delta": -0.2}) + "\n",
            encoding="utf-8",
        )
        monkeypatch.setattr(cex_experiment_analytics, "DIFF_LOG_FILE", jl)
        records = load_diff_log()
        assert len(records) == 2

    def test_nonexistent(self, tmp_path, monkeypatch):
        import cex_experiment_analytics
        monkeypatch.setattr(cex_experiment_analytics, "DIFF_LOG_FILE",
                            tmp_path / "nope.jsonl")
        records = load_diff_log()
        assert records == []


# ======================================================================
# extract_kind_from_path
# ======================================================================

class TestExtractKindFromPath:
    def test_kc_prefix(self):
        assert extract_kind_from_path("kc_something.md") == "knowledge_card"

    def test_bld_prefix(self):
        assert extract_kind_from_path("bld_something.md") == "builder_iso"

    def test_agent_prefix(self):
        assert extract_kind_from_path("p02_agent_foo.md") == "agent"

    def test_unknown(self):
        assert extract_kind_from_path("random_file.md") == "unknown"


# ======================================================================
# quality_distribution
# ======================================================================

class TestQualityDistribution:
    def test_buckets(self):
        records = [
            {"file": "a.md", "quality": 9.5, "timestamp": "2026-04-01"},
            {"file": "b.md", "quality": 7.5, "timestamp": "2026-04-01"},
            {"file": "c.md", "quality": 6.0, "timestamp": "2026-04-01"},
        ]
        dist = quality_distribution(records)
        assert dist["9-10"] == 1
        assert dist["7-8"] == 1
        assert dist["6-7"] == 1
        assert dist["0-5"] == 0

    def test_empty(self):
        dist = quality_distribution([])
        assert all(v == 0 for v in dist.values())


# ======================================================================
# top_improved
# ======================================================================

class TestTopImproved:
    def test_finds_biggest_delta(self):
        records = [
            {"file": "a.md", "quality": 6.0, "timestamp": "2026-04-01"},
            {"file": "a.md", "quality": 9.0, "timestamp": "2026-04-02"},
            {"file": "b.md", "quality": 8.0, "timestamp": "2026-04-01"},
            {"file": "b.md", "quality": 8.5, "timestamp": "2026-04-02"},
        ]
        top = top_improved(records, n=2)
        assert len(top) == 2
        assert top[0]["file"] == "a.md"
        assert top[0]["delta"] == 3.0

    def test_single_record_excluded(self):
        records = [{"file": "solo.md", "quality": 8.0, "timestamp": "2026-04-01"}]
        top = top_improved(records)
        assert len(top) == 0


# ======================================================================
# stubbornly_low
# ======================================================================

class TestStubbornlyLow:
    def test_finds_stuck_artifacts(self):
        records = [
            {"file": "stuck.md", "quality": 6.0, "status": "discard", "timestamp": "1"},
            {"file": "stuck.md", "quality": 6.5, "status": "discard", "timestamp": "2"},
            {"file": "stuck.md", "quality": 7.0, "status": "keep", "timestamp": "3"},
        ]
        stuck = stubbornly_low(records, threshold=8.0)
        assert len(stuck) == 1
        assert stuck[0]["file"] == "stuck.md"
        assert stuck[0]["rounds"] == 3

    def test_excludes_above_threshold(self):
        records = [
            {"file": "ok.md", "quality": 8.5, "status": "keep", "timestamp": "1"},
            {"file": "ok.md", "quality": 9.0, "status": "keep", "timestamp": "2"},
        ]
        stuck = stubbornly_low(records, threshold=8.0)
        assert len(stuck) == 0


# ======================================================================
# hypothesis_success_rate
# ======================================================================

class TestHypothesisSuccessRate:
    def test_groups_by_type(self):
        records = [
            {"status": "keep", "description": "density fix: removed filler"},
            {"status": "discard", "description": "density fix: too aggressive"},
            {"status": "keep", "description": "table addition: added comparison"},
        ]
        rates = hypothesis_success_rate(records)
        assert "density_improvement" in rates
        assert rates["density_improvement"]["keep"] == 1
        assert rates["density_improvement"]["discard"] == 1
        assert "table_addition" in rates

    def test_empty(self):
        rates = hypothesis_success_rate([])
        assert rates == {}


# ======================================================================
# diff_log_analysis
# ======================================================================

class TestDiffLogAnalysis:
    def test_basic_analysis(self):
        records = [
            {"kept": True, "delta": 0.5, "cluster_size": 3},
            {"kept": False, "delta": -0.2, "cluster_size": 2},
            {"kept": True, "delta": 1.0, "cluster_size": 5},
        ]
        analysis = diff_log_analysis(records)
        assert analysis != {"status": "no diff_log data"}

    def test_empty(self):
        analysis = diff_log_analysis([])
        assert analysis["status"] == "no diff_log data"
