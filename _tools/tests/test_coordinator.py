"""Tests for cex_coordinator.py -- N07 coordinator protocol."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_coordinator import (
    detect_lazy_delegation,
    validate_synthesis_spec,
    SynthesisResult,
)


# ======================================================================
# Lazy Delegation Detection
# ======================================================================

class TestDetectLazyDelegation:
    def test_lazy_based_on_findings(self):
        result = detect_lazy_delegation("based on your findings, go ahead")
        assert result is not None
        assert "based on" in result.lower()

    def test_lazy_fix_the_bug(self):
        result = detect_lazy_delegation("fix the bug please")
        assert result is not None

    def test_lazy_handle_it(self):
        result = detect_lazy_delegation("handle this appropriately")
        assert result is not None

    def test_ok_specific_spec(self):
        spec = (
            "Fix null pointer in src/auth/validate.ts:42. "
            "Session.user is undefined when expired. Add null check."
        )
        assert detect_lazy_delegation(spec) is None

    def test_ok_detailed_instruction(self):
        spec = "Add a ## Boundary section to _tools/cex_compile.py output"
        assert detect_lazy_delegation(spec) is None

    def test_empty_string(self):
        assert detect_lazy_delegation("") is None


# ======================================================================
# Synthesis Spec Validation
# ======================================================================

class TestValidateSynthesisSpec:
    def test_valid_spec(self):
        spec = (
            "Add null check in _tools/cex_compile.py at line 42. "
            "The variable fm can be None when frontmatter is missing. "
            "Change the guard to return early if fm is falsy."
        )
        ok, issues = validate_synthesis_spec(spec)
        assert ok is True
        assert issues == []

    def test_lazy_delegation_rejected(self):
        spec = "Based on your findings, fix the bug in _tools/cex_doctor.py"
        ok, issues = validate_synthesis_spec(spec)
        assert ok is False
        assert any("Lazy delegation" in i for i in issues)

    def test_no_file_paths(self):
        spec = (
            "Add a validation check for null quality fields "
            "and update the scoring logic to handle edge cases properly."
        )
        ok, issues = validate_synthesis_spec(spec)
        assert ok is False
        assert any("file paths" in i.lower() for i in issues)

    def test_no_action_verb(self):
        spec = "The file _tools/cex_compile.py has issues with formatting"
        ok, issues = validate_synthesis_spec(spec)
        assert ok is False
        assert any("actionable" in i.lower() for i in issues)

    def test_too_short(self):
        ok, issues = validate_synthesis_spec("Fix _tools/x.py")
        assert ok is False
        assert any("short" in i.lower() for i in issues)


# ======================================================================
# SynthesisResult
# ======================================================================

class TestSynthesisResult:
    def test_defaults(self):
        sr = SynthesisResult(
            summary="test",
            key_findings=["a"],
            file_paths=["_tools/x.py"],
            implementation_specs=[],
            verification_tasks=[],
        )
        assert sr.is_valid is True
        assert sr.issues == []
        assert sr.decisions_needed == []

    def test_with_impl_specs(self):
        sr = SynthesisResult(
            summary="done",
            key_findings=[],
            file_paths=[],
            implementation_specs=[{"nucleus": "n03", "spec": "build X"}],
            verification_tasks=[],
        )
        assert len(sr.implementation_specs) == 1
