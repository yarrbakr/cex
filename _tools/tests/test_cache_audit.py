"""Tests for cex_cache_audit.py -- Anthropic prompt-cache audit."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_cache_audit import (
    build_recommendations,
    classify_breakpoint_discipline,
    collect_sessions,
    dollars_from_tokens,
    iter_ephemeral_breakpoints,
    net_savings,
    session_hit_rate,
)


class TestSessionHitRate:
    @pytest.mark.unit
    def test_all_reads(self):
        assert session_hit_rate(100, 0, 0) == 1.0

    @pytest.mark.unit
    def test_no_tokens(self):
        assert session_hit_rate(0, 0, 0) == 0.0

    @pytest.mark.unit
    def test_mixed(self):
        rate = session_hit_rate(50, 25, 25)
        assert 0.0 < rate < 1.0
        assert abs(rate - 0.5) < 0.01


class TestDollarsFromTokens:
    @pytest.mark.unit
    def test_zero_tokens(self):
        assert dollars_from_tokens(0, 3.00) == 0.0

    @pytest.mark.unit
    def test_million_tokens(self):
        assert dollars_from_tokens(1_000_000, 3.00) == 3.00


class TestNetSavings:
    @pytest.mark.unit
    def test_all_reads_positive_savings(self):
        savings = net_savings(1_000_000, 0)
        assert savings > 0

    @pytest.mark.unit
    def test_no_tokens_zero(self):
        assert net_savings(0, 0) == 0.0


class TestIterEphemeralBreakpoints:
    @pytest.mark.unit
    def test_finds_breakpoint(self):
        data = {
            "cache_control": {"type": "ephemeral"},
            "content": "hello",
        }
        matches = iter_ephemeral_breakpoints(data)
        assert len(matches) == 1
        assert matches[0]["type"] == "ephemeral"

    @pytest.mark.unit
    def test_nested_breakpoint(self):
        data = {
            "messages": [
                {"cache_control": {"type": "ephemeral"}, "role": "system"}
            ]
        }
        matches = iter_ephemeral_breakpoints(data)
        assert len(matches) == 1

    @pytest.mark.unit
    def test_no_breakpoints(self):
        data = {"message": {"role": "user", "content": "hi"}}
        assert iter_ephemeral_breakpoints(data) == []


class TestClassifyBreakpointDiscipline:
    @pytest.mark.unit
    def test_empty(self):
        assert classify_breakpoint_discipline([]) == "poor"

    @pytest.mark.unit
    def test_good(self):
        sessions = [{"breakpoint_count": 2}] * 10
        assert classify_breakpoint_discipline(sessions) == "good"

    @pytest.mark.unit
    def test_poor(self):
        sessions = [{"breakpoint_count": 0}] * 10
        assert classify_breakpoint_discipline(sessions) == "poor"


class TestBuildRecommendations:
    @pytest.mark.unit
    def test_low_hit_rate(self):
        summary = {
            "hit_rate": 0.3,
            "cache_read_input_tokens": 30,
            "cache_creation_input_tokens": 10,
            "input_tokens": 60,
        }
        recs = build_recommendations(summary)
        assert any("stable boot prefix" in r for r in recs)

    @pytest.mark.unit
    def test_good_cache(self):
        summary = {
            "hit_rate": 0.85,
            "cache_read_input_tokens": 85,
            "cache_creation_input_tokens": 5,
            "input_tokens": 10,
        }
        recs = build_recommendations(summary)
        assert any("stable" in r for r in recs)


class TestCollectSessions:
    @pytest.mark.unit
    def test_nonexistent_dir(self):
        result = collect_sessions(Path("/nonexistent/abc"), 10)
        assert result == []

    @pytest.mark.unit
    def test_finds_jsonl(self, tmp_path):
        (tmp_path / "s1.jsonl").write_text("{}\n", encoding="utf-8")
        (tmp_path / "s2.jsonl").write_text("{}\n", encoding="utf-8")
        (tmp_path / "s3.txt").write_text("not jsonl", encoding="utf-8")
        result = collect_sessions(tmp_path, 10)
        assert len(result) == 2

    @pytest.mark.unit
    def test_respects_last_n(self, tmp_path):
        for i in range(5):
            (tmp_path / f"s{i}.jsonl").write_text("{}\n", encoding="utf-8")
        result = collect_sessions(tmp_path, 2)
        assert len(result) == 2
