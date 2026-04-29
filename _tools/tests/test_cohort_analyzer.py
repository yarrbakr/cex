"""Tests for cex_cohort_analyzer.py -- Cohort analysis functions."""

import csv
import json
import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_cohort_analyzer as ca


class TestParseDate:
    def test_valid(self):
        result = ca.parse_date("2026-01-15")
        assert result == date(2026, 1, 15)

    def test_empty(self):
        assert ca.parse_date("") is None

    def test_whitespace(self):
        assert ca.parse_date("  ") is None

    def test_with_whitespace(self):
        result = ca.parse_date("  2026-03-20  ")
        assert result == date(2026, 3, 20)


class TestMonthKey:
    def test_basic(self):
        assert ca.month_key(date(2026, 1, 15)) == "2026-01"

    def test_december(self):
        assert ca.month_key(date(2026, 12, 31)) == "2026-12"


class TestMonthDiff:
    def test_same_month(self):
        assert ca.month_diff(date(2026, 1, 1), date(2026, 1, 31)) == 0

    def test_one_month(self):
        assert ca.month_diff(date(2026, 1, 1), date(2026, 2, 1)) == 1

    def test_one_year(self):
        assert ca.month_diff(date(2025, 1, 1), date(2026, 1, 1)) == 12


class TestBuildCohorts:
    def test_single_user_active(self):
        rows = [{"signup_date": "2026-01-15", "churn_date": ""}]
        cohorts = ca.build_cohorts(rows, horizon_months=2)
        assert "2026-01" in cohorts
        assert cohorts["2026-01"]["size"] == 1

    def test_churned_user(self):
        rows = [{"signup_date": "2026-01-15", "churn_date": "2026-01-20"}]
        cohorts = ca.build_cohorts(rows, horizon_months=3)
        assert cohorts["2026-01"]["size"] == 1
        # M0 should have the user active (churn happened in same month)
        assert cohorts["2026-01"]["active"][0] == 1

    def test_missing_signup(self):
        rows = [{"signup_date": "", "churn_date": ""}]
        cohorts = ca.build_cohorts(rows, horizon_months=2)
        assert len(cohorts) == 0

    def test_multiple_cohorts(self):
        rows = [
            {"signup_date": "2026-01-10", "churn_date": ""},
            {"signup_date": "2026-02-10", "churn_date": ""},
        ]
        cohorts = ca.build_cohorts(rows, horizon_months=1)
        assert "2026-01" in cohorts
        assert "2026-02" in cohorts


class TestRenderTable:
    def test_renders_header(self):
        cohorts = {
            "2026-01": {"size": 10, "active": {0: 10, 1: 8}},
        }
        table = ca.render_table(cohorts, horizon=1)
        assert "2026-01" in table
        assert "Size" in table or "10" in table

    def test_empty_cohorts(self):
        table = ca.render_table({}, horizon=1)
        assert "Cohort" in table or "Size" in table


class TestGenerateDemoData:
    def test_default_count(self):
        data = ca.generate_demo_data()
        assert len(data) == 200

    def test_custom_count(self):
        data = ca.generate_demo_data(n=50)
        assert len(data) == 50

    def test_has_required_fields(self):
        data = ca.generate_demo_data(n=10)
        for row in data:
            assert "user_id" in row
            assert "signup_date" in row
            assert "churn_date" in row

    def test_deterministic(self):
        d1 = ca.generate_demo_data(n=20)
        d2 = ca.generate_demo_data(n=20)
        assert d1 == d2
