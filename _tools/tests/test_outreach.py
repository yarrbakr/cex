"""Tests for cex_outreach.py -- outreach queue manager."""

import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_outreach


class TestImport:
    @pytest.mark.unit
    def test_importable(self):
        assert hasattr(cex_outreach, "VALID_STATUSES")
        assert hasattr(cex_outreach, "TEMPLATES")


class TestNormalizeContact:
    @pytest.mark.unit
    def test_normal_contact(self):
        raw = {"num": 1, "name": "Alice", "platform": "Twitter/X",
               "handle": "@alice", "tier": "T1"}
        result = cex_outreach._normalize_contact(raw)
        assert result["platform"] == "Twitter/X"
        assert result["tier"] == "T1"

    @pytest.mark.unit
    def test_column_shifted(self):
        raw = {"num": 2, "name": "Bob", "platform": "T2",
               "handle": "YouTube", "followers": "@bob", "tier": "--"}
        result = cex_outreach._normalize_contact(raw)
        assert result["tier"] == "T2"
        assert result["platform"] == "YouTube"

    @pytest.mark.unit
    def test_digit_platform(self):
        raw = {"num": 3, "name": "Carol", "platform": "3.0M",
               "handle": "HIGH", "tier": "T3"}
        result = cex_outreach._normalize_contact(raw)
        assert result["platform"] == "Reddit"

    @pytest.mark.unit
    def test_default_tier(self):
        raw = {"num": 4, "name": "Dave", "platform": "LinkedIn",
               "handle": "@dave", "tier": "--"}
        result = cex_outreach._normalize_contact(raw)
        assert result["tier"] == "T4"


class TestSelectTemplateId:
    @pytest.mark.unit
    def test_exact_match(self):
        tid = cex_outreach._select_template_id("T1", "Twitter/X", "GLOBAL")
        assert tid == "T1-X-EN"

    @pytest.mark.unit
    def test_fallback_chain(self):
        tid = cex_outreach._select_template_id("T1", "Telegram", "GLOBAL")
        assert tid.startswith("T1-")

    @pytest.mark.unit
    def test_br_region(self):
        tid = cex_outreach._select_template_id("T1", "Twitter/X", "BR")
        assert "BR" in tid


class TestResolveChannel:
    @pytest.mark.unit
    def test_email_method(self):
        assert cex_outreach._resolve_channel("", "email outreach") == "Email"

    @pytest.mark.unit
    def test_twitter_platform(self):
        assert cex_outreach._resolve_channel("Twitter/X", "") == "DM"

    @pytest.mark.unit
    def test_github(self):
        assert cex_outreach._resolve_channel("GitHub", "") == "GitHub/DM"


class TestDataHelpers:
    @pytest.mark.unit
    def test_load_json_missing(self, tmp_path):
        result = cex_outreach._load_json(str(tmp_path / "nope.json"), [])
        assert result == []

    @pytest.mark.unit
    def test_save_load_json(self, tmp_path):
        path = str(tmp_path / "test.json")
        cex_outreach._save_json(path, {"key": "value"})
        result = cex_outreach._load_json(path)
        assert result["key"] == "value"


class TestExtractFirstSentence:
    @pytest.mark.unit
    def test_with_semicolon(self):
        assert cex_outreach._extract_first_sentence("first; second") == "first"

    @pytest.mark.unit
    def test_empty(self):
        assert cex_outreach._extract_first_sentence("") == ""

    @pytest.mark.unit
    def test_dash_placeholder(self):
        assert cex_outreach._extract_first_sentence("--") == ""
