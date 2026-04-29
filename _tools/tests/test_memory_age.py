"""Tests for cex_memory_age.py -- Memory aging, freshness labels, and manifest formatting."""

import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_memory_age import (
    format_memory_manifest,
    format_recalled_memory,
    memory_age_days,
    memory_age_label,
    memory_freshness_caveat,
    memory_freshness_tag,
)


class TestMemoryAgeDays:
    @pytest.mark.unit
    def test_today(self):
        assert memory_age_days(time.time()) == 0

    @pytest.mark.unit
    def test_yesterday(self):
        assert memory_age_days(time.time() - 86400) == 1

    @pytest.mark.unit
    def test_multiple_days(self):
        assert memory_age_days(time.time() - 86400 * 10) == 10

    @pytest.mark.unit
    def test_future_clamps_to_zero(self):
        assert memory_age_days(time.time() + 86400) == 0


class TestMemoryAgeLabel:
    @pytest.mark.unit
    def test_today_label(self):
        assert memory_age_label(time.time()) == "today"

    @pytest.mark.unit
    def test_yesterday_label(self):
        assert memory_age_label(time.time() - 86400) == "yesterday"

    @pytest.mark.unit
    def test_multi_day_label(self):
        label = memory_age_label(time.time() - 86400 * 5)
        assert label == "5 days ago"


class TestFreshnessCaveat:
    @pytest.mark.unit
    def test_fresh_returns_empty(self):
        assert memory_freshness_caveat(time.time()) == ""

    @pytest.mark.unit
    def test_yesterday_returns_empty(self):
        assert memory_freshness_caveat(time.time() - 86400) == ""

    @pytest.mark.unit
    def test_stale_returns_warning(self):
        caveat = memory_freshness_caveat(time.time() - 86400 * 10)
        assert "[STALE]" in caveat
        assert "10 days old" in caveat


class TestFreshnessTag:
    @pytest.mark.unit
    def test_fresh(self):
        assert memory_freshness_tag(time.time()) == "fresh"

    @pytest.mark.unit
    def test_recent(self):
        assert memory_freshness_tag(time.time() - 86400 * 3) == "recent"

    @pytest.mark.unit
    def test_aging(self):
        assert memory_freshness_tag(time.time() - 86400 * 15) == "aging"

    @pytest.mark.unit
    def test_stale(self):
        assert memory_freshness_tag(time.time() - 86400 * 60) == "stale"


class TestFormatMemoryManifest:
    @pytest.mark.unit
    def test_empty_list(self):
        assert format_memory_manifest([]) == ""

    @pytest.mark.unit
    def test_single_entry(self):
        now = time.time()
        memories = [{"filename": "prefs.md", "type": "user", "mtime": now,
                     "description": "User preferences"}]
        result = format_memory_manifest(memories)
        assert "prefs.md" in result
        assert "[user]" in result
        assert "User preferences" in result

    @pytest.mark.unit
    def test_entry_without_type(self):
        memories = [{"filename": "note.md", "mtime": time.time()}]
        result = format_memory_manifest(memories)
        assert "note.md" in result
        assert "[" not in result.split("note.md")[0].split("\n")[-1]  # no type tag


class TestFormatRecalledMemory:
    @pytest.mark.unit
    def test_fresh_memory_no_caveat(self):
        result = format_recalled_memory("Content here", time.time(), "test.md")
        assert "## Memory: test.md" in result
        assert "[STALE]" not in result
        assert "Content here" in result

    @pytest.mark.unit
    def test_stale_memory_has_caveat(self):
        result = format_recalled_memory("Old stuff", time.time() - 86400 * 30, "old.md")
        assert "[STALE]" in result
        assert "Old stuff" in result
