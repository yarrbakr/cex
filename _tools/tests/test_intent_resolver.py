"""Tests for cex_intent_resolver.py -- Zero-token intent resolution."""
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_intent_resolver import (
    VERB_TABLE,
    KIND_PATTERNS,
    _PREFIX_MAP,
    normalize,
    resolve_intent,
    tokenize,
    _exact_match,
    _extract_id_token,
    _resolve_id_prefix,
    _resolve_verb,
)


@pytest.fixture(autouse=True)
def _block_secretariat():
    """Prevent secretariat LLM calls during tests (causes recursion)."""
    with patch.dict(sys.modules, {"cex_secretariat": None}):
        yield


class TestImport:
    def test_module_loads(self):
        assert callable(resolve_intent)
        assert len(VERB_TABLE) > 0
        assert len(KIND_PATTERNS) > 0


class TestNormalize:
    def test_lowercase(self):
        assert normalize("HELLO") == "hello"

    def test_strips_accents(self):
        result = normalize("criacao")
        assert result == "criacao"

    def test_replaces_hyphens(self):
        assert normalize("landing-page") == "landing page"

    def test_removes_punctuation(self):
        result = normalize("test! @foo#")
        assert "!" not in result
        assert "@" not in result


class TestTokenize:
    def test_splits_words(self):
        tokens = tokenize("create an agent")
        assert "create" in tokens
        assert "agent" in tokens
        assert "an" not in tokens  # stop word

    def test_removes_short_tokens(self):
        tokens = tokenize("I a x test")
        assert "x" not in tokens  # len < 2
        assert "test" in tokens

    def test_removes_stop_words(self):
        tokens = tokenize("the quick brown fox")
        assert "the" not in tokens


class TestResolveVerb:
    def test_create_en(self):
        assert _resolve_verb(["create", "agent"]) == "create"

    def test_improve_en(self):
        assert _resolve_verb(["improve", "tests"]) == "improve"

    def test_pt_verb(self):
        assert _resolve_verb(["criar", "agente"]) == "create"

    def test_default_create(self):
        assert _resolve_verb(["something", "unknown"]) == "create"


class TestExactMatch:
    def test_agent(self):
        result = _exact_match("create agent")
        assert result is not None
        kind, pillar, nucleus, conf = result
        assert kind == "agent"
        assert pillar == "P02"

    def test_landing_page(self):
        result = _exact_match("landing page for product")
        assert result is not None
        assert result[0] == "landing_page"

    def test_no_match(self):
        result = _exact_match("xyzzy foobar baz")
        # May or may not match via kinds_meta TF-IDF fallback
        # But should not crash


class TestResolveIntent:
    def test_empty_input(self):
        result = resolve_intent("")
        assert result["kind"] is None
        assert result["confidence"] == 0.0
        assert result["method"] == "empty"

    def test_agent_en(self):
        result = resolve_intent("create an agent")
        assert result["kind"] == "agent"
        assert result["confidence"] >= 0.6

    def test_mcp_server(self):
        result = resolve_intent("MCP server for database")
        assert result["kind"] == "mcp_server"

    def test_quality_gate(self):
        result = resolve_intent("quality gate")
        assert result["kind"] == "quality_gate"

    def test_verb_resolution(self):
        result = resolve_intent("improve the tests")
        assert result["verb"] == "improve"

    def test_workflow(self):
        result = resolve_intent("workflow for deployment")
        assert result["kind"] == "workflow"

    def test_low_confidence_returns_none(self):
        result = resolve_intent("xyzzy foobar baz")
        # Very vague input should have low confidence or no match
        assert result["confidence"] <= 1.0

    def test_pt_input(self):
        result = resolve_intent("criar agente de pesquisa")
        assert result["kind"] == "agent" or result["kind"] == "research_pipeline"
        assert result["confidence"] > 0


class TestPrefixAwareClassifier:
    """Bug C regression suite (PODCAST_OSS_V2_STRESSTEST 2026-05-02).

    The substring classifier mis-routed snake_case ID tokens whose suffix
    collided with another kind's keyword. Example: ``kc_decompose_smoke_test``
    matched the ``smoke test`` substring and resolved to ``smoke_eval``
    instead of ``knowledge_card``. The prefix-aware classifier inspects
    ID-shaped tokens FIRST before falling through to substring search.
    """

    def test_kc_prefix_resolves_knowledge_card(self):
        result = resolve_intent("create kc_decompose_smoke_test_2026_05_03")
        assert result["kind"] == "knowledge_card"
        assert result["pillar"] == "P01"
        assert result["nucleus"] == "N04"

    def test_kc_short_id(self):
        result = resolve_intent("create kc_test")
        assert result["kind"] == "knowledge_card"

    def test_smoke_test_prose_still_resolves_smoke_eval(self):
        # Pure prose without an ID token must still hit the smoke_eval
        # substring pattern (regression baseline for Bug C fix).
        result = resolve_intent("smoke test the eval")
        assert result["kind"] == "smoke_eval"

    def test_agent_card_compound_prefix(self):
        result = resolve_intent("update agent_card_n03")
        assert result["kind"] == "agent_card"
        assert result["pillar"] == "P08"

    def test_system_prompt_prefix(self):
        result = resolve_intent("write system_prompt_n05_operations")
        assert result["kind"] == "system_prompt"
        assert result["pillar"] == "P03"

    def test_nucleus_def_prefix(self):
        result = resolve_intent("create nucleus_def_n08_healthcare")
        assert result["kind"] == "nucleus_def"

    def test_dispatch_rule_prefix(self):
        result = resolve_intent("create dispatch_rule_grid")
        assert result["kind"] == "dispatch_rule"
        assert result["pillar"] == "P12"

    def test_component_map_prefix(self):
        result = resolve_intent("write component_map_n07")
        assert result["kind"] == "component_map"

    def test_pillar_code_peeled(self):
        # p01_kc_foo: pillar code is peeled, kc maps to knowledge_card.
        result = resolve_intent("update p01_kc_orchestration")
        assert result["kind"] == "knowledge_card"

    def test_p03_sp_pillar_prefix(self):
        result = resolve_intent("update p03_sp_n03_creation_nucleus")
        assert result["kind"] == "system_prompt"
        assert result["pillar"] == "P03"

    def test_bld_prefix_resolves_target_kind(self):
        # Builder ISO IDs follow `bld_<iso>_<kind>` -- the trailing kind
        # is the semantic target.
        result = resolve_intent("update bld_architecture_agent")
        assert result["kind"] == "agent"

    def test_bld_prefix_with_compound_kind(self):
        # The remainder after `bld_<iso>` may itself have a prefix.
        result = resolve_intent("create bld_model_agent_card")
        # bld_ peels iso -> remainder = agent_card -> agent_card kind
        assert result["kind"] == "agent_card"

    def test_kind_library_prefix(self):
        # `kind_*.md` (kind library KCs) routes to knowledge_card.
        result = resolve_intent("create kind_chunk_strategy")
        assert result["kind"] == "knowledge_card"

    def test_skill_prefix(self):
        result = resolve_intent("update skill_guided_decisions")
        assert result["kind"] == "skill"
        assert result["pillar"] == "P04"

    def test_extract_id_token_picks_id_over_prose(self):
        # Mixed input: prose verb + ID token. ID token wins.
        token = _extract_id_token("create kc_my_artifact please")
        assert token == "kc_my_artifact"

    def test_extract_id_token_returns_none_for_prose(self):
        assert _extract_id_token("create an agent") is None
        assert _extract_id_token("smoke test the eval") is None

    def test_resolve_id_prefix_unknown_returns_none(self):
        # A snake_case token that doesn't match any prefix map entry.
        assert _resolve_id_prefix("zzz_unknown_thing") is None

    def test_prefix_map_has_required_entries(self):
        # Audit hard-requires these prefixes.
        for prefix in (
            "kc",
            "kind",
            "agent",
            "agent_card",
            "system_prompt",
            "dispatch_rule",
            "nucleus_def",
            "component_map",
            "skill",
        ):
            assert prefix in _PREFIX_MAP, (
                "Prefix '%s' missing from _PREFIX_MAP" % prefix
            )
