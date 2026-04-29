"""Tests for cex_flywheel_audit.py -- check classification and record logic."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_flywheel_audit as fwa


# =============================================================================
# Import
# =============================================================================


class TestImport:
    @pytest.mark.unit
    def test_module_loads(self):
        assert hasattr(fwa, "record")
        assert hasattr(fwa, "main")
        assert hasattr(fwa, "RESULTS")

    @pytest.mark.unit
    def test_has_all_audit_functions(self):
        for fn in ["audit_L0", "audit_L1", "audit_L2", "audit_L3",
                    "audit_L4", "audit_L5", "audit_L6",
                    "audit_wires", "audit_cascades"]:
            assert hasattr(fwa, fn), f"Missing audit function: {fn}"


# =============================================================================
# record()
# =============================================================================


class TestRecord:
    @pytest.fixture(autouse=True)
    def clear_results(self):
        fwa.RESULTS.clear()
        yield
        fwa.RESULTS.clear()

    @pytest.mark.unit
    def test_record_appends(self):
        fwa.record("L0", "test_check", "WIRED", "ok")
        assert len(fwa.RESULTS) == 1
        assert fwa.RESULTS[0]["layer"] == "L0"
        assert fwa.RESULTS[0]["check"] == "test_check"
        assert fwa.RESULTS[0]["status"] == "WIRED"

    @pytest.mark.unit
    def test_record_all_statuses(self):
        for status in ("WIRED", "BROKEN", "PHANTOM", "ORPHAN"):
            fwa.record("L1", f"s_{status}", status)
        assert len(fwa.RESULTS) == 4
        statuses = {r["status"] for r in fwa.RESULTS}
        assert statuses == {"WIRED", "BROKEN", "PHANTOM", "ORPHAN"}

    @pytest.mark.unit
    def test_record_default_detail(self):
        fwa.record("L2", "check_x", "WIRED")
        assert fwa.RESULTS[0]["detail"] == ""


# =============================================================================
# generate_heal_plan
# =============================================================================


class TestHealPlan:
    @pytest.fixture(autouse=True)
    def clear_and_setup(self, tmp_path, monkeypatch):
        fwa.RESULTS.clear()
        monkeypatch.setattr("cex_flywheel_audit.CEX_ROOT", tmp_path)
        yield
        fwa.RESULTS.clear()

    @pytest.mark.unit
    def test_empty_results_no_plan(self):
        plan = fwa.generate_heal_plan()
        assert plan == []

    @pytest.mark.unit
    def test_broken_item_generates_action(self, tmp_path):
        fwa.record("L5", "import:cex_router", "BROKEN", "ModuleNotFoundError")
        plan = fwa.generate_heal_plan()
        assert len(plan) == 1
        assert "cex_router" in plan[0]["action"]

    @pytest.mark.unit
    def test_phantom_runtime_mkdir(self, tmp_path):
        fwa.record("L0", "runtime/locks", "PHANTOM", "")
        plan = fwa.generate_heal_plan()
        assert any("mkdir" in p["action"] for p in plan)


# =============================================================================
# print_report
# =============================================================================


class TestPrintReport:
    @pytest.fixture(autouse=True)
    def clear_and_setup(self, tmp_path, monkeypatch):
        fwa.RESULTS.clear()
        monkeypatch.setattr("cex_flywheel_audit.CEX_ROOT", tmp_path)
        yield
        fwa.RESULTS.clear()

    @pytest.mark.unit
    def test_report_writes_json(self, tmp_path, capsys):
        fwa.record("L0", "test", "WIRED", "good")
        fwa.record("L1", "test2", "BROKEN", "bad")
        fwa.print_report()
        captured = capsys.readouterr()
        assert "WIRED" in captured.out
        assert "BROKEN" in captured.out
        # Check audit JSON was written
        quality_dir = tmp_path / ".cex" / "quality"
        assert quality_dir.exists()
        jsons = list(quality_dir.glob("audit_*.json"))
        assert len(jsons) == 1
