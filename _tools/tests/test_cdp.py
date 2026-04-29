"""Tests for cex_cdp.py -- Chrome DevTools Protocol helper."""

import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_cdp as cdp


class TestParseSelector:
    def test_css_prefix(self):
        assert cdp.parse_selector("css:#btn") == ("css", "#btn")

    def test_text_prefix(self):
        assert cdp.parse_selector("text:Submit") == ("text", "Submit")

    def test_aria_prefix(self):
        assert cdp.parse_selector("aria:Close") == ("aria", "Close")

    def test_coord_prefix(self):
        assert cdp.parse_selector("coord:100,200") == ("coord", "100,200")

    def test_auto_detect_hash(self):
        assert cdp.parse_selector("#myid") == ("css", "#myid")

    def test_auto_detect_dot(self):
        assert cdp.parse_selector(".myclass") == ("css", ".myclass")

    def test_auto_detect_bracket(self):
        assert cdp.parse_selector("[data-test]") == ("css", "[data-test]")

    def test_auto_detect_text(self):
        assert cdp.parse_selector("Submit Form") == ("text", "Submit Form")


class TestJsClick:
    def test_css_strategy(self):
        js = cdp.js_click("css", "#btn")
        assert "querySelector" in js
        assert "#btn" in js
        assert "click" in js

    def test_text_strategy(self):
        js = cdp.js_click("text", "Submit")
        assert "innerText" in js
        assert "Submit" in js

    def test_aria_strategy(self):
        js = cdp.js_click("aria", "Close")
        assert "aria-label" in js
        assert "Close" in js


class TestJsTypeInto:
    def test_generates_type_js(self):
        find_js = "var el = document.querySelector('#input');"
        js = cdp.js_type_into(find_js, "hello")
        assert "hello" in js
        assert "input" in js
        assert "dispatchEvent" in js


class TestJsFindElement:
    def test_css(self):
        js = cdp.js_find_element("css", "#myinput")
        assert "querySelector" in js
        assert "#myinput" in js

    def test_text(self):
        js = cdp.js_find_element("text", "Search")
        assert "innerText" in js
        assert "Search" in js

    def test_aria(self):
        js = cdp.js_find_element("aria", "Menu")
        assert "aria-label" in js
        assert "Menu" in js


class TestCdpClient:
    def test_init_defaults(self):
        client = cdp.CdpClient()
        assert client.port == 9222
        assert client.timeout == 30.0

    def test_init_custom(self):
        client = cdp.CdpClient(port=9333, timeout_ms=5000)
        assert client.port == 9333
        assert client.timeout == 5.0

    @patch("cex_cdp.urllib.request.urlopen")
    def test_get_tabs_success(self, mock_urlopen):
        import json
        tabs_data = [
            {"type": "page", "title": "Tab 1", "webSocketDebuggerUrl": "ws://x"},
            {"type": "page", "title": "Tab 2", "webSocketDebuggerUrl": "ws://y"},
        ]
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps(tabs_data).encode("utf-8")
        mock_urlopen.return_value = mock_resp
        client = cdp.CdpClient()
        tabs = client.get_tabs()
        assert len(tabs) == 2

    @patch("cex_cdp.urllib.request.urlopen")
    def test_get_tabs_connection_error(self, mock_urlopen):
        import urllib.error
        mock_urlopen.side_effect = urllib.error.URLError("Connection refused")
        client = cdp.CdpClient()
        with pytest.raises(SystemExit):
            client.get_tabs()


class TestBuildParser:
    def test_parser_returns_parser(self):
        parser = cdp.build_parser()
        assert parser is not None

    def test_parser_has_subcommands(self):
        parser = cdp.build_parser()
        # Parsing with status should work
        args = parser.parse_args(["status"])
        assert args.command == "status"

    def test_parser_navigate(self):
        parser = cdp.build_parser()
        args = parser.parse_args(["navigate", "https://example.com"])
        assert args.command == "navigate"
        assert args.url == "https://example.com"


class TestSafePrint:
    def test_ascii_passthrough(self, capsys):
        cdp.safe_print("hello world")
        captured = capsys.readouterr()
        assert "hello world" in captured.out

    def test_non_ascii_replaced(self, capsys):
        cdp.safe_print("café")
        captured = capsys.readouterr()
        # Non-ASCII should be replaced with ?
        assert "caf" in captured.out


class TestDispatchTable:
    def test_all_commands_mapped(self):
        expected = {"status", "tabs", "navigate", "click", "type",
                    "read", "elements", "eval", "new-tab", "screenshot"}
        assert set(cdp.DISPATCH.keys()) == expected
