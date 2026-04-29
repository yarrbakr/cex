"""Tests for cex_auto_run.py -- system-level orchestration + health."""

import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_auto_run import NUCLEUS_ORDER, discover_system, get_best_model


# ======================================================================
# Constants
# ======================================================================

class TestConstants:
    def test_nucleus_order_count(self):
        assert len(NUCLEUS_ORDER) == 7

    def test_nucleus_order_format(self):
        for nuc in NUCLEUS_ORDER:
            assert nuc.startswith("n0")
            assert len(nuc) == 3

    def test_n07_present(self):
        assert "n07" in NUCLEUS_ORDER


# ======================================================================
# discover_system
# ======================================================================

class TestDiscoverSystem:
    def test_returns_error_on_import_fail(self):
        with patch.dict(sys.modules, {"cex_provider_discovery": None}):
            result = discover_system()
            assert "error" in result

    def test_returns_dict(self):
        # Even on failure, should return a dict
        result = discover_system()
        assert isinstance(result, dict)


# ======================================================================
# get_best_model
# ======================================================================

class TestGetBestModel:
    def test_returns_fallback_on_import_fail(self):
        result = get_best_model("n03")
        assert isinstance(result, str)
        assert len(result) > 0

    def test_returns_string_for_any_nucleus(self):
        for nuc in NUCLEUS_ORDER:
            result = get_best_model(nuc)
            assert isinstance(result, str)
