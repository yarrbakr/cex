"""Tests for cex_router_v2.py -- model routing and tier resolution."""

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_router_v2 import (get_kind_metadata, get_mode, get_tier,
                            infer_signature_from_handoff, pick_backend,
                            route_task)


class TestGetTier:
    """get_tier returns the correct tier name for known models."""

    @pytest.mark.unit
    def test_opus_is_full_8f(self):
        tier = get_tier("claude-opus-4-6")
        assert tier == "full_8f"

    @pytest.mark.unit
    def test_sonnet_is_full_8f(self):
        tier = get_tier("claude-sonnet-4-6")
        assert tier == "full_8f"

    @pytest.mark.unit
    def test_flash_lite_is_f6_generation(self):
        tier = get_tier("gemini-2.5-flash-lite")
        assert tier == "f6_generation"

    @pytest.mark.unit
    def test_unknown_model_defaults_to_full_8f(self):
        tier = get_tier("totally-unknown-model-xyz")
        assert tier == "full_8f"


class TestGetMode:
    """get_mode returns 'A' or 'B' depending on model tier."""

    @pytest.mark.unit
    def test_opus_returns_mode_a(self):
        mode = get_mode("claude-opus-4-6")
        assert mode == "A"

    @pytest.mark.unit
    def test_sonnet_returns_mode_a(self):
        mode = get_mode("claude-sonnet-4-6")
        assert mode == "A"

    @pytest.mark.unit
    def test_flash_lite_returns_mode_b(self):
        mode = get_mode("gemini-2.5-flash-lite")
        assert mode == "B"

    @pytest.mark.unit
    def test_unknown_model_defaults_to_mode_a(self):
        mode = get_mode("nonexistent-model-xyz")
        assert mode == "A"


class TestPickBackend:
    """pick_backend selects appropriate backend for signature types."""

    @pytest.mark.unit
    def test_structural_scaffold_prefers_student(self):
        result = pick_backend("structural_scaffold")
        assert "backend" in result
        assert "reason" in result
        assert "fallback" in result
        # Should pick student model for scaffolding
        assert "student" in result["backend"].lower() or "ollama" in result["backend"].lower()

    @pytest.mark.unit
    def test_unknown_signature_returns_valid_dict(self):
        result = pick_backend("unknown")
        assert isinstance(result, dict)
        assert "backend" in result
        assert "reason" in result


class TestRouteTask:
    """route_task unified entry point resolves kind + signature."""

    @pytest.mark.unit
    def test_route_with_kind(self):
        result = route_task(kind="knowledge_card")
        assert isinstance(result, dict)
        assert "backend" in result
        assert "signature" in result
        assert "kind" in result
        assert result["kind"] == "knowledge_card"

    @pytest.mark.unit
    def test_route_no_kind_no_signature(self):
        result = route_task()
        assert isinstance(result, dict)
        assert result["kind"] == ""
        assert result["signature"] == "unknown"


class TestInferSignature:
    """infer_signature_from_handoff extracts signature from handoff text."""

    @pytest.mark.unit
    def test_infer_from_knowledge_card_handoff(self, tmp_path):
        handoff = tmp_path / "n04_task.md"
        handoff.write_text(
            "---\ntask: dispatch\n---\n# Task\nkind: knowledge_card\n",
            encoding="utf-8",
        )
        sig = infer_signature_from_handoff(handoff)
        assert sig == "production_kc"

    @pytest.mark.unit
    def test_infer_from_nonexistent_file(self, tmp_path):
        sig = infer_signature_from_handoff(tmp_path / "missing.md")
        assert sig == "unknown"
