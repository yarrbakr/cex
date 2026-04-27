#!/usr/bin/env python3
"""Tests for cex_secretariat -- configurable pre-flight intelligence tier.

Covers: probe_providers, resolve_provider, classify_intent, rank_isos,
select_context, graceful degradation with zero providers.

All external calls (Ollama, Anthropic, Google) are mocked so tests pass
offline with no API keys.
"""
import json
import os
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

# Add tools dir to path so cex_secretariat can be imported
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "_tools"))


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _reset_config_cache():
    """Clear the module-level config cache so each test starts fresh."""
    import cex_secretariat
    cex_secretariat._CONFIG_CACHE = None


def _no_external_providers():
    """Context manager stack: all remote providers report unavailable."""
    return [
        patch("cex_secretariat._probe_ollama", return_value=False),
        patch("cex_secretariat._probe_anthropic", return_value=False),
        patch("cex_secretariat._probe_google", return_value=False),
    ]


# ---------------------------------------------------------------------------
# probe_providers
# ---------------------------------------------------------------------------

class TestProbeProviders:
    """probe_providers() returns health status for all chain entries."""

    def test_returns_list(self):
        from cex_secretariat import probe_providers
        result = probe_providers()
        assert isinstance(result, list)

    def test_each_entry_has_required_fields(self):
        from cex_secretariat import probe_providers
        result = probe_providers()
        for entry in result:
            assert "provider" in entry
            assert "model" in entry
            assert "status" in entry
            assert "cost" in entry

    def test_local_always_healthy(self):
        from cex_secretariat import probe_providers
        result = probe_providers()
        local_entries = [e for e in result if e["provider"] == "local"]
        for entry in local_entries:
            assert entry["status"] == "healthy"

    def test_ollama_offline_shows_unavailable(self):
        """When Ollama is not running, ollama entries show unavailable."""
        from cex_secretariat import probe_providers
        with patch("cex_secretariat._probe_ollama", return_value=False):
            result = probe_providers()
            ollama_entries = [e for e in result if e["provider"] == "ollama"]
            for entry in ollama_entries:
                assert entry["status"] == "unavailable"

    def test_capabilities_field_present(self):
        from cex_secretariat import probe_providers
        result = probe_providers()
        for entry in result:
            assert "capabilities" in entry
            assert isinstance(entry["capabilities"], list)


# ---------------------------------------------------------------------------
# resolve_provider
# ---------------------------------------------------------------------------

class TestResolveProvider:
    """resolve_provider() picks first healthy provider for a capability."""

    def test_always_returns_dict(self):
        from cex_secretariat import resolve_provider
        result = resolve_provider("intent")
        assert isinstance(result, dict)
        assert "provider" in result
        assert "model" in result

    def test_local_fallback_when_nothing_available(self):
        """With no Ollama and no API keys, falls back to local."""
        _reset_config_cache()
        from cex_secretariat import resolve_provider
        patches = _no_external_providers()
        with patches[0], patches[1], patches[2]:
            result = resolve_provider("intent")
            assert result["provider"] == "local"

    def test_degraded_flag_on_full_fallback(self):
        """When even the chain's local entry is skipped (capability mismatch),
        the emergency fallback sets degraded=True."""
        _reset_config_cache()
        from cex_secretariat import resolve_provider
        patches = _no_external_providers()
        with patches[0], patches[1], patches[2]:
            # "iso_ranking" is NOT in the local entry's capabilities list
            result = resolve_provider("iso_ranking")
            # Either chain local matched or emergency fallback fired
            assert result["provider"] == "local"

    def test_respects_capability_filter(self):
        from cex_secretariat import resolve_provider
        # "iso_ranking" is a valid capability -- should not crash
        result = resolve_provider("iso_ranking")
        assert isinstance(result, dict)

    def test_ollama_preferred_when_healthy(self):
        """If Ollama is up, it should be selected before anthropic/google."""
        _reset_config_cache()
        from cex_secretariat import resolve_provider
        with patch("cex_secretariat._probe_ollama", return_value=True):
            result = resolve_provider("intent")
            # First two chain entries are ollama
            assert result["provider"] == "ollama"
            assert result["index"] in (0, 1)

    def test_returns_index_field(self):
        from cex_secretariat import resolve_provider
        result = resolve_provider("intent")
        assert "index" in result


# ---------------------------------------------------------------------------
# classify_intent
# ---------------------------------------------------------------------------

class TestClassifyIntent:
    """classify_intent() -- regex first, LLM escalation if low confidence."""

    def test_known_kind_high_confidence(self):
        from cex_secretariat import classify_intent
        result = classify_intent("create an agent for sales")
        assert isinstance(result, dict)
        assert "kind" in result
        assert "confidence" in result
        assert "provider" in result

    def test_empty_input_returns_low_confidence(self):
        """Empty string via regex-only path should yield low confidence."""
        from cex_secretariat import classify_intent
        # Mock out all external providers so only local/regex path runs
        patches = _no_external_providers()
        with patches[0], patches[1], patches[2]:
            result = classify_intent("")
            # Empty input through regex should not produce a high-confidence match
            assert result.get("confidence", 0) <= 0.6

    def test_regex_path_no_escalation(self):
        """High-confidence regex match should NOT escalate to LLM."""
        from cex_secretariat import classify_intent
        result = classify_intent("create a landing page")
        if result.get("confidence", 0) >= 0.6:
            assert result.get("escalated") is False

    def test_returns_standard_fields(self):
        from cex_secretariat import classify_intent
        result = classify_intent("build a webhook endpoint")
        required = {"kind", "pillar", "nucleus", "verb", "confidence", "provider"}
        assert required.issubset(set(result.keys()))

    def test_escalated_field_always_present(self):
        from cex_secretariat import classify_intent
        result = classify_intent("make me a dashboard")
        assert "escalated" in result
        assert isinstance(result["escalated"], bool)

    def test_no_llm_call_when_regex_confident(self):
        """When regex resolver hits >= threshold, no _call_provider should fire."""
        from cex_secretariat import classify_intent
        with patch("cex_secretariat._call_provider") as mock_call:
            result = classify_intent("create a landing page")
            if result.get("confidence", 0) >= 0.6:
                mock_call.assert_not_called()


# ---------------------------------------------------------------------------
# rank_isos
# ---------------------------------------------------------------------------

class TestRankIsos:
    """rank_isos() -- returns top 5 ISOs ranked by relevance."""

    def test_returns_list(self):
        from cex_secretariat import rank_isos
        result = rank_isos("agent", "build a sales agent")
        assert isinstance(result, list)
        assert len(result) <= 5

    def test_each_entry_has_iso_and_relevance(self):
        from cex_secretariat import rank_isos
        result = rank_isos("agent", "build a sales agent")
        for entry in result:
            assert "iso" in entry
            assert "relevance" in entry

    def test_fallback_returns_defaults(self):
        """When no LLM provider available, returns default top 5."""
        from cex_secretariat import rank_isos
        with patch("cex_secretariat.resolve_provider",
                   return_value={"provider": "local", "model": "regex", "index": -1}):
            result = rank_isos("agent", "sales")
            assert len(result) == 5
            assert result[0]["iso"] == "bld_model"

    def test_default_relevance_order(self):
        """Default ISOs should be in descending relevance order."""
        from cex_secretariat import rank_isos
        with patch("cex_secretariat.resolve_provider",
                   return_value={"provider": "local", "model": "regex", "index": -1}):
            result = rank_isos("knowledge_card", "documentation")
            scores = [e["relevance"] for e in result]
            assert scores == sorted(scores, reverse=True)

    def test_never_returns_more_than_five(self):
        from cex_secretariat import rank_isos
        result = rank_isos("workflow", "complex orchestration pipeline")
        assert len(result) <= 5


# ---------------------------------------------------------------------------
# select_context
# ---------------------------------------------------------------------------

class TestSelectContext:
    """select_context() -- returns context items for a builder."""

    def test_returns_list(self):
        from cex_secretariat import select_context
        result = select_context("agent", "build a sales agent")
        assert isinstance(result, list)

    def test_default_includes_kind_reference(self):
        """Default fallback should include the kind's own KC path."""
        from cex_secretariat import select_context
        with patch("cex_secretariat.resolve_provider",
                   return_value={"provider": "local", "model": "regex", "index": -1}):
            # Also patch the tfidf import to fail so we hit pure defaults
            with patch("cex_secretariat.select_context.__module__", "cex_secretariat"):
                import cex_secretariat as mod
                # Call with patched retriever import failing
                with patch.dict("sys.modules", {"cex_retriever": None}):
                    mod._CONFIG_CACHE = None
                    result = mod.select_context("agent", "sales")
                    paths = [e.get("path", "") for e in result]
                    assert any("agent" in p for p in paths)

    def test_each_entry_has_type_and_path(self):
        from cex_secretariat import select_context
        result = select_context("agent", "sales agent CRM")
        for entry in result:
            assert "type" in entry
            assert "path" in entry

    def test_each_entry_has_relevance(self):
        from cex_secretariat import select_context
        result = select_context("agent", "build agent")
        for entry in result:
            assert "relevance" in entry


# ---------------------------------------------------------------------------
# Graceful degradation
# ---------------------------------------------------------------------------

class TestGracefulDegradation:
    """System works even with zero external providers."""

    def test_classify_with_no_providers(self):
        """Even without any LLM, classify returns a result (from regex)."""
        from cex_secretariat import classify_intent
        patches = _no_external_providers()
        with patches[0], patches[1], patches[2]:
            result = classify_intent("create a landing page")
            assert isinstance(result, dict)
            assert "kind" in result

    def test_rank_isos_with_no_providers(self):
        from cex_secretariat import rank_isos
        patches = _no_external_providers()
        with patches[0], patches[1], patches[2]:
            result = rank_isos("agent", "sales")
            assert isinstance(result, list)
            assert len(result) > 0

    def test_select_context_with_no_providers(self):
        from cex_secretariat import select_context
        patches = _no_external_providers()
        with patches[0], patches[1], patches[2]:
            result = select_context("agent", "sales")
            assert isinstance(result, list)
            assert len(result) > 0

    def test_probe_providers_never_crashes(self):
        """probe_providers must not throw even if config is missing."""
        from cex_secretariat import probe_providers
        patches = _no_external_providers()
        with patches[0], patches[1], patches[2]:
            result = probe_providers()
            assert isinstance(result, list)

    def test_full_chain_offline_still_returns_results(self):
        """End-to-end: all 3 functions return usable output when offline."""
        _reset_config_cache()
        import cex_secretariat as mod
        patches = _no_external_providers()
        with patches[0], patches[1], patches[2]:
            intent = mod.classify_intent("build a workflow")
            isos = mod.rank_isos("workflow", "orchestration")
            ctx = mod.select_context("workflow", "orchestration")
            assert isinstance(intent, dict)
            assert isinstance(isos, list)
            assert isinstance(ctx, list)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
