"""Tests for cex_wave_validator.py -- Pre-commit ISO validation."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_wave_validator import (
    ISO_LLM_FUNCTION,
    REQUIRED_FM_FIELDS,
    DOMAIN_KEYWORDS,
)


class TestIsoLlmFunction:
    @pytest.mark.unit
    def test_known_mappings(self):
        assert ISO_LLM_FUNCTION["bld_model"] == "BECOME"
        assert ISO_LLM_FUNCTION["bld_prompt"] == "REASON"
        assert ISO_LLM_FUNCTION["bld_eval"] == "GOVERN"
        assert ISO_LLM_FUNCTION["bld_schema"] == "CONSTRAIN"

    @pytest.mark.unit
    def test_all_values_are_8f_functions(self):
        valid = {"BECOME", "REASON", "INJECT", "PRODUCE", "CALL",
                 "COLLABORATE", "GOVERN", "CONSTRAIN"}
        for iso, func in ISO_LLM_FUNCTION.items():
            assert func in valid, f"{iso} -> {func} not a valid 8F function"

    @pytest.mark.unit
    def test_all_keys_start_with_bld(self):
        for key in ISO_LLM_FUNCTION:
            assert key.startswith("bld_"), f"{key} should start with bld_"


class TestRequiredFrontmatterFields:
    @pytest.mark.unit
    def test_essential_fields(self):
        for field in ["id", "kind", "pillar", "title", "quality"]:
            assert field in REQUIRED_FM_FIELDS

    @pytest.mark.unit
    def test_tags_required(self):
        assert "tags" in REQUIRED_FM_FIELDS


class TestDomainKeywords:
    @pytest.mark.unit
    def test_agent_keywords(self):
        kw = DOMAIN_KEYWORDS.get("agent", [])
        assert "agent" in kw

    @pytest.mark.unit
    def test_quality_gate_keywords(self):
        kw = DOMAIN_KEYWORDS.get("quality_gate", [])
        assert "quality" in kw or "gate" in kw

    @pytest.mark.unit
    def test_all_values_are_lists(self):
        for kind, keywords in DOMAIN_KEYWORDS.items():
            assert isinstance(keywords, list), f"{kind} keywords not a list"
            assert len(keywords) >= 1, f"{kind} has empty keywords"

    @pytest.mark.unit
    def test_known_kinds_present(self):
        known = ["agent", "knowledge_card", "quality_gate", "landing_page"]
        for k in known:
            assert k in DOMAIN_KEYWORDS, f"{k} missing from DOMAIN_KEYWORDS"
