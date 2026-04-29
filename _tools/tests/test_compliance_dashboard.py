"""Tests for cex_compliance_dashboard.py -- Compliance dashboard functions."""

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_compliance_dashboard as cd


class TestBarHelper:
    def test_basic(self):
        html = cd._bar("test", 50, 100)
        assert "test" in html
        assert "50.0%" in html

    def test_zero_total(self):
        html = cd._bar("label", 0, 0)
        assert "0.0%" in html

    def test_escapes_html(self):
        html = cd._bar("<script>", 1, 1)
        assert "&lt;script&gt;" in html


class TestGaugeHelper:
    def test_above_target(self):
        html = cd._gauge(95.0, 0.9, "compliance")
        assert "95.0%" in html
        assert "#4caf50" in html  # green

    def test_below_target(self):
        html = cd._gauge(20.0, 0.9, "compliance")
        assert "20.0%" in html
        assert "#e74c3c" in html  # red

    def test_mid_range(self):
        html = cd._gauge(60.0, 0.9, "compliance")
        assert "#ff9800" in html  # orange


class TestRenderHtml:
    def test_produces_valid_html(self):
        report = {
            "hook": {"total": 100, "events": {"pre_commit": 50, "post_save": 50}},
            "boot": {"resolves": 10, "cache_hits": 5, "by_nucleus": {"n03": 5, "n05": 5}},
            "f8": {"compliance": 0.95, "target": 0.9, "complete": 19, "sessions": 20},
            "skill": {"total": 30, "by_skill": {"auto_accept": 20, "cleanup": 10}},
            "cost": {"total_usd": 1.2345, "calls": 50},
            "ts": "2026-04-29T00:00:00Z",
            "window_days": 7,
        }
        html = cd.render_html(report)
        assert "<!DOCTYPE html>" in html
        assert "CEX Compliance Dashboard" in html
        assert "95.0%" in html
        assert "$1.2345" in html

    def test_empty_events(self):
        report = {
            "hook": {"total": 0, "events": {}},
            "boot": {"resolves": 0, "cache_hits": 0, "by_nucleus": {}},
            "f8": {"compliance": 0.0, "target": 0.9, "complete": 0, "sessions": 0},
            "skill": {"total": 0, "by_skill": {}},
            "cost": {"total_usd": 0.0, "calls": 0},
            "window_days": 1,
        }
        html = cd.render_html(report)
        assert "No events" in html or "0" in html


class TestBuild:
    @patch("cex_compliance_dashboard.collect_health")
    def test_writes_file(self, mock_collect, tmp_path):
        mock_collect.return_value = {
            "hook": {"total": 0, "events": {}},
            "boot": {"resolves": 0, "cache_hits": 0, "by_nucleus": {}},
            "f8": {"compliance": 0.0, "target": 0.9, "complete": 0, "sessions": 0},
            "skill": {"total": 0, "by_skill": {}},
            "cost": {"total_usd": 0.0, "calls": 0},
            "window_days": 7,
        }
        output = tmp_path / "dashboard.html"
        rc = cd.build(output, days=7, verbose=False)
        assert rc == 0
        assert output.exists()
        assert "<!DOCTYPE html>" in output.read_text(encoding="utf-8")

    def test_fails_without_collector(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cd, "collect_health", None)
        output = tmp_path / "dash.html"
        rc = cd.build(output, days=7, verbose=False)
        assert rc == 1
