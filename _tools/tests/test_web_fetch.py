"""Tests for cex_web_fetch.py -- URL fetching and HTML extraction."""
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_web_fetch import arxiv_url, html_to_text


class TestImport:
    def test_module_loads(self):
        assert callable(html_to_text)
        assert callable(arxiv_url)


class TestHtmlToText:
    def test_strips_tags(self):
        html = "<p>Hello <b>World</b></p>"
        text = html_to_text(html)
        assert "Hello" in text
        assert "World" in text
        assert "<" not in text

    def test_strips_script(self):
        html = "<script>var x = 1;</script><p>Content</p>"
        text = html_to_text(html)
        assert "var x" not in text
        assert "Content" in text

    def test_strips_style(self):
        html = "<style>.cls { color: red; }</style><p>Visible</p>"
        text = html_to_text(html)
        assert "color" not in text
        assert "Visible" in text

    def test_collapses_whitespace(self):
        html = "<p>  lots   of    spaces  </p>"
        text = html_to_text(html)
        assert "  " not in text

    def test_empty(self):
        assert html_to_text("") == ""

    def test_malformed_script_close(self):
        html = "<script>alert(1)</script bar><p>safe</p>"
        text = html_to_text(html)
        assert "alert" not in text
        assert "safe" in text


class TestArxivUrl:
    def test_basic_id(self):
        url = arxiv_url("1706.03762")
        assert "arxiv.org" in url
        assert "1706.03762" in url

    def test_special_chars_escaped(self):
        url = arxiv_url("2024.01234")
        assert "2024.01234" in url


class TestFetch:
    def test_fetch_mock(self):
        """Test fetch with mocked urllib."""
        from cex_web_fetch import fetch

        mock_response = MagicMock()
        mock_response.read.return_value = b"<html><body>Test</body></html>"
        mock_response.headers = {"Content-Type": "text/html; charset=utf-8"}
        mock_response.__enter__ = lambda s: s
        mock_response.__exit__ = MagicMock(return_value=False)

        with patch("cex_web_fetch.request.urlopen", return_value=mock_response):
            result = fetch("http://example.com")
            assert "Test" in result
