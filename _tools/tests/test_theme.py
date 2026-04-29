"""Tests for cex_theme.py -- theme/sin color system."""

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_theme


# Fixture: minimal nucleus_sins.yaml for isolated testing
MOCK_SINS = {
    "n01": {
        "sin": "Envy",
        "sin_en": "Envy",
        "virtue": "Inveja Analitica",
        "virtue_en": "Analytical Envy",
        "icon": "E",
        "tagline": "Test tagline",
        "color": {
            "hex": "#1a237e",
            "name": "Indigo",
            "ps_bg": "DarkBlue",
            "ps_fg": "White",
            "ps_accent": "Cyan",
            "ansi_bg": "\\033[44m",
            "ansi_fg": "\\033[97m",
        },
        "lens": "Test lens text",
        "prompt_injection": "Test injection",
    },
    "n03": {
        "sin": "Pride",
        "virtue": "Orgulho Inventivo",
        "virtue_en": "Inventive Pride",
        "icon": "P",
        "tagline": "Build with pride",
        "color": {"hex": "#1b5e20", "name": "Green",
                  "ps_bg": "DarkGreen", "ps_fg": "White", "ps_accent": "Green"},
        "lens": "Builder lens",
        "prompt_injection": "Builder injection",
    },
}


@pytest.fixture
def mock_sins_file():
    """Inject mock sin data directly into the module cache.

    _load_sins() captures SINS_PATH as a default arg at definition time,
    so patching the module attribute has no effect.  Injecting _cache
    directly bypasses all file I/O and guarantees isolation.
    """
    import copy
    cex_theme._cache = copy.deepcopy(MOCK_SINS)
    yield
    cex_theme._cache = None


class TestImport:
    @pytest.mark.unit
    def test_importable(self):
        assert hasattr(cex_theme, "get_sin")
        assert hasattr(cex_theme, "render_banner")
        assert hasattr(cex_theme, "NUCLEUS_ORDER")


class TestGetSin:
    @pytest.mark.unit
    def test_known_nucleus(self, mock_sins_file):
        sin = cex_theme.get_sin("n01")
        assert sin["sin"] == "Envy"

    @pytest.mark.unit
    def test_unknown_nucleus(self, mock_sins_file):
        with pytest.raises(KeyError):
            cex_theme.get_sin("n99")


class TestGetColor:
    @pytest.mark.unit
    def test_hex_format(self, mock_sins_file):
        c = cex_theme.get_color("n01", "hex")
        assert c.startswith("#")

    @pytest.mark.unit
    def test_ps_bg_format(self, mock_sins_file):
        c = cex_theme.get_color("n01", "ps_bg")
        assert c == "DarkBlue"


class TestGetPromptInjection:
    @pytest.mark.unit
    def test_returns_text(self, mock_sins_file):
        result = cex_theme.get_prompt_injection("n01")
        assert "Test injection" in result


class TestRenderBanner:
    @pytest.mark.unit
    def test_plain_banner(self, mock_sins_file):
        banner = cex_theme.render_banner("n01", use_ansi=False)
        assert "N01" in banner
        assert "Analytical Envy" in banner

    @pytest.mark.unit
    def test_ansi_banner(self, mock_sins_file):
        banner = cex_theme.render_banner("n01", use_ansi=True)
        assert "N01" in banner


class TestFormatPs1:
    @pytest.mark.unit
    def test_generates_ps_commands(self, mock_sins_file):
        result = cex_theme.format_ps1("n01")
        assert "BackgroundColor" in result
        assert "DarkBlue" in result


class TestFormatCss:
    @pytest.mark.unit
    def test_generates_css(self, mock_sins_file):
        result = cex_theme.format_css("n01")
        assert "background-color" in result
        # format_css uses raw string templates (not f-strings),
        # so placeholders like {hex_color} appear literally.
        assert "sin-color" in result
