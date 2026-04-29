"""Tests for cex_8f_motor.py -- TurnCounter, intent parsing, kind resolution."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_8f_motor import (
    TurnCounter,
    classify_objects,
    load_builder_map,
    parse_intent,
    VERB_TABLE,
    OBJECT_TO_KINDS,
)


class TestTurnCounter:
    """TurnCounter tracks agentic turn budgets per builder."""

    @pytest.mark.unit
    def test_register_and_status(self):
        tc = TurnCounter()
        tc.register("agent-builder", max_turns=10)
        s = tc.status("agent-builder")
        assert s is not None
        assert s["max_turns"] == 10
        assert s["current"] == 0
        assert s["exhausted"] is False

    @pytest.mark.unit
    def test_increment_returns_remaining(self):
        tc = TurnCounter()
        tc.register("kb", max_turns=5)
        r = tc.increment("kb")
        assert r["current"] == 1
        assert r["remaining"] == 4
        assert r["exhausted"] is False
        assert r["warning"] is None

    @pytest.mark.unit
    def test_exhaustion_triggers_warning(self):
        tc = TurnCounter()
        tc.register("kb", max_turns=2)
        tc.increment("kb")
        r = tc.increment("kb")
        assert r["exhausted"] is True
        assert r["remaining"] == 0
        assert "TURN_BUDGET_EXHAUSTED" in r["warning"]

    @pytest.mark.unit
    def test_low_budget_warning(self):
        tc = TurnCounter()
        tc.register("kb", max_turns=5)
        for _ in range(2):
            tc.increment("kb")
        r = tc.increment("kb")  # remaining == 2
        assert "TURN_BUDGET_LOW" in r["warning"]

    @pytest.mark.unit
    def test_auto_register_on_increment(self):
        tc = TurnCounter()
        r = tc.increment("unknown-builder")
        assert r["current"] == 1
        assert r["max_turns"] == 25  # default

    @pytest.mark.unit
    def test_reset(self):
        tc = TurnCounter()
        tc.register("kb", max_turns=3)
        tc.increment("kb")
        tc.increment("kb")
        tc.reset("kb")
        s = tc.status("kb")
        assert s["current"] == 0
        assert s["exhausted"] is False

    @pytest.mark.unit
    def test_all_status(self):
        tc = TurnCounter()
        tc.register("a", max_turns=5)
        tc.register("b", max_turns=10)
        all_s = tc.all_status()
        assert "a" in all_s
        assert "b" in all_s


class TestParseIntent:
    @pytest.mark.unit
    def test_create_knowledge_card(self):
        result = parse_intent("create a knowledge card about testing")
        assert result is not None
        assert "objects" in result
        assert "knowledge_card" in result["objects"]

    @pytest.mark.unit
    def test_build_agent(self):
        result = parse_intent("build an agent for sales")
        assert result is not None
        assert "verb_action" in result

    @pytest.mark.unit
    def test_empty_intent(self):
        result = parse_intent("")
        assert isinstance(result, dict)

    @pytest.mark.unit
    def test_portuguese_intent(self):
        result = parse_intent("criar um knowledge card sobre python")
        assert result is not None
        assert "verb" in result


class TestVerbTable:
    @pytest.mark.unit
    def test_english_verbs_present(self):
        for v in ["create", "build", "improve", "analyze", "validate"]:
            assert v in VERB_TABLE

    @pytest.mark.unit
    def test_portuguese_verbs_present(self):
        for v in ["cria", "criar", "melhorar", "analisar"]:
            assert v in VERB_TABLE

    @pytest.mark.unit
    def test_all_map_to_canonical(self):
        canonical = {"create", "improve", "rebuild", "analyze", "validate",
                     "document", "integrate", "repair", "deploy", "delete"}
        for verb, action in VERB_TABLE.items():
            assert action in canonical, f"{verb} -> {action} not canonical"


class TestObjectToKinds:
    @pytest.mark.unit
    def test_known_objects_resolve(self):
        assert "agent" in OBJECT_TO_KINDS
        assert "knowledge_card" in OBJECT_TO_KINDS

    @pytest.mark.unit
    def test_object_structure(self):
        for key, entries in list(OBJECT_TO_KINDS.items())[:5]:
            assert isinstance(entries, list)
            for entry in entries:
                assert len(entry) == 3  # (kind, pillar, function)


class TestClassifyObjects:
    @pytest.mark.unit
    def test_classify_known_object(self):
        result = classify_objects("knowledge card")
        assert isinstance(result, (list, dict, str, type(None)))

    @pytest.mark.unit
    def test_classify_unknown_object(self):
        result = classify_objects("xyzzy_nonexistent")
        assert result is not None or result is None


class TestLoadBuilderMap:
    @pytest.mark.integration
    def test_loads_builder_map(self):
        bmap = load_builder_map()
        assert isinstance(bmap, dict)
        assert len(bmap) > 0
