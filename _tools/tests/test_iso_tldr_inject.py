"""Tests for cex_iso_tldr_inject.py -- TLDR injection into ISOs."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_iso_tldr_inject


class TestImport:
    @pytest.mark.unit
    def test_importable(self):
        assert hasattr(cex_iso_tldr_inject, "inject_tldr")
        assert hasattr(cex_iso_tldr_inject, "parse_frontmatter")
        assert hasattr(cex_iso_tldr_inject, "generate_tldr")


class TestParseFrontmatter:
    @pytest.mark.unit
    def test_valid(self):
        text = "---\nid: test\nkind: kc\npillar: P01\n---\nBody"
        fm = cex_iso_tldr_inject.parse_frontmatter(text)
        assert fm["id"] == "test"
        assert fm["kind"] == "kc"

    @pytest.mark.unit
    def test_no_frontmatter(self):
        fm = cex_iso_tldr_inject.parse_frontmatter("# Just markdown")
        assert fm == {}


class TestGetIsoType:
    @pytest.mark.unit
    def test_config(self):
        assert cex_iso_tldr_inject.get_iso_type("bld_config_agent.md") == "config"

    @pytest.mark.unit
    def test_eval(self):
        assert cex_iso_tldr_inject.get_iso_type("bld_eval_agent.md") == "eval"

    @pytest.mark.unit
    def test_feedback(self):
        assert cex_iso_tldr_inject.get_iso_type("bld_feedback_agent.md") == "feedback"

    @pytest.mark.unit
    def test_unknown(self):
        assert cex_iso_tldr_inject.get_iso_type("bld_zzz_agent.md") is None


class TestGenerateTldr:
    @pytest.mark.unit
    def test_with_purpose(self):
        fm = {"purpose": "This ISO does something very specific and important",
              "title": "X", "kind": "kc", "pillar": "P01"}
        result = cex_iso_tldr_inject.generate_tldr(fm, "bld_config_agent.md", "agent-builder")
        assert "something very specific" in result

    @pytest.mark.unit
    def test_with_iso_type(self):
        fm = {"title": "Agent Config", "kind": "kc", "pillar": "P09"}
        result = cex_iso_tldr_inject.generate_tldr(fm, "bld_config_agent.md", "agent-builder")
        assert len(result) > 10


class TestInjectTldr:
    @pytest.mark.unit
    def test_inject_adds_tldr(self, tmp_path):
        f = tmp_path / "bld_config_agent.md"
        f.write_text("---\nid: test\nkind: kc\npillar: P09\n---\n\n# Body\n",
                     encoding="utf-8")
        changed, tldr = cex_iso_tldr_inject.inject_tldr(f)
        assert changed is True
        assert tldr is not None
        content = f.read_text(encoding="utf-8")
        assert "tldr:" in content

    @pytest.mark.unit
    def test_skip_existing_tldr(self, tmp_path):
        f = tmp_path / "bld_config_agent.md"
        f.write_text('---\nid: test\ntldr: "existing"\n---\n', encoding="utf-8")
        changed, tldr = cex_iso_tldr_inject.inject_tldr(f)
        assert changed is False

    @pytest.mark.unit
    def test_dry_run(self, tmp_path):
        f = tmp_path / "bld_config_agent.md"
        original = "---\nid: test\nkind: kc\npillar: P09\n---\n# Body\n"
        f.write_text(original, encoding="utf-8")
        changed, tldr = cex_iso_tldr_inject.inject_tldr(f, dry_run=True)
        assert changed is True
        # File unchanged in dry run
        assert f.read_text(encoding="utf-8") == original
