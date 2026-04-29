"""Tests for cex_social_publisher.py -- multi-platform social formatter."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_social_publisher import format_for_platform, extract_hashtags, PLATFORM_LIMITS


class TestImport:
    @pytest.mark.unit
    def test_importable(self):
        assert callable(format_for_platform)
        assert callable(extract_hashtags)


class TestExtractHashtags:
    @pytest.mark.unit
    def test_finds_hashtags(self):
        text = "Hello #world and #python!"
        tags = extract_hashtags(text)
        assert "#world" in tags
        assert "#python" in tags

    @pytest.mark.unit
    def test_no_hashtags(self):
        assert extract_hashtags("no tags here") == []


class TestFormatForPlatform:
    @pytest.mark.unit
    def test_x_truncation(self):
        copy = "a" * 300
        result = format_for_platform(copy, "x")
        assert result["char_count"] <= 280
        assert result["fits"] is True
        assert result["content"].endswith("...")

    @pytest.mark.unit
    def test_short_fits(self):
        result = format_for_platform("Short post #cex", "x")
        assert result["fits"] is True
        assert result["char_count"] < 280

    @pytest.mark.unit
    def test_linkedin_format(self):
        copy = "Para 1\n\nPara 2\n\nPara 3"
        result = format_for_platform(copy, "linkedin")
        assert result["platform"] == "linkedin"
        assert result["fits"] is True

    @pytest.mark.unit
    def test_instagram_format(self):
        copy = "Line 1\n\nLine 2"
        result = format_for_platform(copy, "instagram")
        assert "." in result["content"]

    @pytest.mark.unit
    def test_hashtags_extracted(self):
        result = format_for_platform("Go #live #now", "x")
        assert "#live" in result["hashtags"]
        assert "#now" in result["hashtags"]

    @pytest.mark.unit
    def test_unknown_platform_defaults(self):
        result = format_for_platform("hello", "tiktok")
        assert result["limit"] == 1000
