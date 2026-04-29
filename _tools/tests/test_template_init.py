"""Tests for cex_template_init.py -- template repository initialization."""

import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_template_init


class TestImport:
    @pytest.mark.unit
    def test_importable(self):
        assert hasattr(cex_template_init, "detect_state")
        assert hasattr(cex_template_init, "is_bootstrapped")
        assert hasattr(cex_template_init, "render_brand_config")


class TestIsBootstrapped:
    @pytest.mark.unit
    def test_not_bootstrapped(self, tmp_path):
        with patch.object(cex_template_init, "LOCK_FILE", tmp_path / "nope"):
            assert cex_template_init.is_bootstrapped() is False

    @pytest.mark.unit
    def test_bootstrapped(self, tmp_path):
        lock = tmp_path / ".bootstrapped"
        lock.write_text("{}", encoding="utf-8")
        with patch.object(cex_template_init, "LOCK_FILE", lock):
            assert cex_template_init.is_bootstrapped() is True


class TestDetectState:
    @pytest.mark.unit
    def test_returns_dict(self, tmp_path):
        with patch.object(cex_template_init, "LOCK_FILE", tmp_path / "nope"), \
             patch.object(cex_template_init, "BRAND_CONFIG", tmp_path / "bc.yaml"), \
             patch("cex_template_init._git_origin", return_value=""):
            state = cex_template_init.detect_state()
        assert "is_bootstrapped" in state
        assert "needs_init" in state


class TestRenderBrandConfig:
    @pytest.mark.unit
    def test_minimal_without_template(self, tmp_path):
        with patch.object(cex_template_init, "BRAND_TEMPLATE", tmp_path / "nope.yaml"):
            values = {
                "BRAND_NAME": "TestCo",
                "BRAND_TAGLINE": "Test tagline",
                "BRAND_VALUES": ["a", "b", "c"],
                "BRAND_ARCHETYPE": "creator",
                "BRAND_VOICE_TONE": "direct",
                "BRAND_LANGUAGE": "en",
            }
            config = cex_template_init.render_brand_config(values)
        assert "identity" in config
        assert "_meta" in config


class TestWriteLock:
    @pytest.mark.unit
    def test_creates_lock(self, tmp_path):
        lock = tmp_path / "brand" / ".bootstrapped"
        with patch.object(cex_template_init, "LOCK_FILE", lock):
            cex_template_init.write_lock("test_method")
        assert lock.exists()
        data = json.loads(lock.read_text(encoding="utf-8"))
        assert data["method"] == "test_method"


class TestInitFromValues:
    @pytest.mark.unit
    def test_missing_keys(self):
        result = cex_template_init.init_from_values({"BRAND_NAME": "X"}, False, "test")
        assert result["status"] == "error"

    @pytest.mark.unit
    def test_preview_mode(self, tmp_path):
        values = {
            "BRAND_NAME": "TestCo",
            "BRAND_TAGLINE": "Tag",
            "BRAND_VALUES": ["a", "b", "c"],
            "BRAND_ARCHETYPE": "creator",
            "BRAND_VOICE_TONE": "direct",
            "BRAND_LANGUAGE": "en",
        }
        with patch.object(cex_template_init, "BRAND_TEMPLATE", tmp_path / "nope.yaml"):
            result = cex_template_init.init_from_values(values, False, "test")
        assert result["status"] == "preview"
