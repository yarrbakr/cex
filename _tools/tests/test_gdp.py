"""Tests for cex_gdp.py -- Guided Decision Protocol enforcement."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_gdp import (
    DECISION_CATEGORIES,
    Decision,
    DecisionScope,
    DecisionStatus,
    GDPEnforcer,
    NeedsUserDecision,
)


class TestDecisionScope:
    @pytest.mark.unit
    def test_enum_values(self):
        assert DecisionScope.USER.value == "user"
        assert DecisionScope.COORDINATOR.value == "coordinator"
        assert DecisionScope.AUTO.value == "auto"


class TestDecisionStatus:
    @pytest.mark.unit
    def test_enum_values(self):
        assert DecisionStatus.PENDING.value == "pending"
        assert DecisionStatus.APPROVED.value == "approved"


class TestDecision:
    @pytest.mark.unit
    def test_is_resolved(self):
        d = Decision(id="x", question="q", scope=DecisionScope.USER, category="tone",
                     status=DecisionStatus.APPROVED)
        assert d.is_resolved is True

    @pytest.mark.unit
    def test_not_resolved(self):
        d = Decision(id="x", question="q", scope=DecisionScope.USER, category="tone",
                     status=DecisionStatus.PENDING)
        assert d.is_resolved is False

    @pytest.mark.unit
    def test_to_dict(self):
        d = Decision(id="x", question="q", scope=DecisionScope.USER, category="tone",
                     options=["formal", "casual"])
        data = d.to_dict()
        assert data["question"] == "q"
        assert data["scope"] == "user"
        assert data["options"] == ["formal", "casual"]


class TestDecisionCategories:
    @pytest.mark.unit
    def test_user_scope_categories(self):
        assert DECISION_CATEGORIES["tone"] == DecisionScope.USER
        assert DECISION_CATEGORIES["audience"] == DecisionScope.USER

    @pytest.mark.unit
    def test_auto_scope_categories(self):
        assert DECISION_CATEGORIES["file_naming"] == DecisionScope.AUTO

    @pytest.mark.unit
    def test_coordinator_scope_categories(self):
        assert DECISION_CATEGORIES["task_routing"] == DecisionScope.COORDINATOR


class TestGDPEnforcer:
    @pytest.mark.unit
    def test_auto_scope_resolves_immediately(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_gdp.MANIFEST_PATH", tmp_path / "manifest.yaml")
        monkeypatch.setattr("cex_gdp.AUDIT_PATH", tmp_path / "audit.yaml")
        gdp = GDPEnforcer()
        d = gdp.require_decision("What naming?", "file_naming", ["snake", "kebab"])
        assert d.is_resolved is True
        assert d.chosen == "snake"  # first option picked
        assert d.decided_by == "auto"

    @pytest.mark.unit
    def test_user_scope_raises(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_gdp.MANIFEST_PATH", tmp_path / "manifest.yaml")
        monkeypatch.setattr("cex_gdp.AUDIT_PATH", tmp_path / "audit.yaml")
        gdp = GDPEnforcer()
        with pytest.raises(NeedsUserDecision) as exc_info:
            gdp.require_decision("What tone?", "tone", ["formal", "casual"])
        assert exc_info.value.decision.category == "tone"

    @pytest.mark.unit
    def test_resolve_decision(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_gdp.MANIFEST_PATH", tmp_path / "manifest.yaml")
        monkeypatch.setattr("cex_gdp.AUDIT_PATH", tmp_path / "audit.yaml")
        gdp = GDPEnforcer()
        try:
            gdp.require_decision("What style?", "style", ["minimal", "verbose"])
        except NeedsUserDecision as e:
            did = e.decision.id
        d = gdp.resolve(did, "minimal", rationale="I prefer less")
        assert d.status == DecisionStatus.APPROVED
        assert d.chosen == "minimal"

    @pytest.mark.unit
    def test_reject_decision(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_gdp.MANIFEST_PATH", tmp_path / "manifest.yaml")
        monkeypatch.setattr("cex_gdp.AUDIT_PATH", tmp_path / "audit.yaml")
        gdp = GDPEnforcer()
        try:
            gdp.require_decision("Color?", "visual_direction", ["red", "blue"])
        except NeedsUserDecision as e:
            did = e.decision.id
        d = gdp.reject(did, rationale="not relevant")
        assert d.status == DecisionStatus.REJECTED

    @pytest.mark.unit
    def test_summary(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_gdp.MANIFEST_PATH", tmp_path / "manifest.yaml")
        monkeypatch.setattr("cex_gdp.AUDIT_PATH", tmp_path / "audit.yaml")
        gdp = GDPEnforcer()
        s = gdp.summary()
        assert s["total"] == 0
        assert s["pending"] == 0

    @pytest.mark.unit
    def test_get_for_nucleus(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_gdp.MANIFEST_PATH", tmp_path / "manifest.yaml")
        monkeypatch.setattr("cex_gdp.AUDIT_PATH", tmp_path / "audit.yaml")
        gdp = GDPEnforcer()
        # Add an auto decision (auto-resolved)
        gdp.require_decision("Path format?", "file_naming", ["a", "b"], nucleus="n03")
        decisions = gdp.get_for_nucleus("n03")
        assert len(decisions) == 1

    @pytest.mark.unit
    def test_resolve_unknown_raises(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_gdp.MANIFEST_PATH", tmp_path / "manifest.yaml")
        monkeypatch.setattr("cex_gdp.AUDIT_PATH", tmp_path / "audit.yaml")
        gdp = GDPEnforcer()
        with pytest.raises(ValueError, match="Unknown decision"):
            gdp.resolve("nonexistent_id", "val")
