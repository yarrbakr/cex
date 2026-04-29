"""Tests for cex_wire_cross_refs.py -- Cross-reference wiring."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_wire_cross_refs import (
    wire_prompt_file,
    wire_eval_file,
    RELATED_SECTION,
    S_RELATED_GATE,
)


class TestWirePromptFile:
    @pytest.mark.unit
    def test_adds_related_section(self, tmp_path):
        f = tmp_path / "bld_prompt_test.md"
        f.write_text("---\nid: x\n---\n\n# Prompt\n\nInstructions here.", encoding="utf-8")
        changed = wire_prompt_file(f, apply=True)
        assert changed is True
        text = f.read_text(encoding="utf-8")
        assert "## Related Artifacts" in text

    @pytest.mark.unit
    def test_idempotent(self, tmp_path):
        f = tmp_path / "bld_prompt_test.md"
        f.write_text("---\nid: x\n---\n\n## Related Artifacts\n\nAlready here.", encoding="utf-8")
        changed = wire_prompt_file(f, apply=True)
        assert changed is False

    @pytest.mark.unit
    def test_dry_run_no_write(self, tmp_path):
        f = tmp_path / "bld_prompt_test.md"
        original = "---\nid: x\n---\n\n# Prompt\nBody"
        f.write_text(original, encoding="utf-8")
        changed = wire_prompt_file(f, apply=False)
        assert changed is True
        # File should NOT be modified in dry-run
        assert f.read_text(encoding="utf-8") == original


class TestWireEvalFile:
    @pytest.mark.unit
    def test_adds_s_related_gate(self, tmp_path):
        f = tmp_path / "bld_eval_test.md"
        f.write_text("---\nid: x\n---\n\n# Eval\n\nGates here.", encoding="utf-8")
        changed = wire_eval_file(f, apply=True)
        assert changed is True
        text = f.read_text(encoding="utf-8")
        assert "S_RELATED" in text

    @pytest.mark.unit
    def test_idempotent(self, tmp_path):
        f = tmp_path / "bld_eval_test.md"
        f.write_text("---\nid: x\n---\n\nS_RELATED already present.", encoding="utf-8")
        changed = wire_eval_file(f, apply=True)
        assert changed is False

    @pytest.mark.unit
    def test_dry_run_no_write(self, tmp_path):
        f = tmp_path / "bld_eval_test.md"
        original = "---\nid: x\n---\n\n# Eval\nBody"
        f.write_text(original, encoding="utf-8")
        changed = wire_eval_file(f, apply=False)
        assert changed is True
        assert f.read_text(encoding="utf-8") == original


class TestConstants:
    @pytest.mark.unit
    def test_related_section_has_table(self):
        assert "| Artifact |" in RELATED_SECTION

    @pytest.mark.unit
    def test_s_related_gate_has_checklist(self):
        assert "- [ ]" in S_RELATED_GATE
        assert "S_RELATED" in S_RELATED_GATE
