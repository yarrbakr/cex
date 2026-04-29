"""Tests for cex_capability_index.py -- Capability registry builder."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_capability_index as ci


class TestParseFm:
    def test_valid_frontmatter(self):
        text = '---\nid: test_agent\nkind: agent\ntitle: "Test Agent"\n---\nBody'
        fm = ci.parse_fm(text)
        assert fm["id"] == "test_agent"
        assert fm["kind"] == "agent"
        assert fm["title"] == "Test Agent"

    def test_no_frontmatter(self):
        fm = ci.parse_fm("No frontmatter here")
        assert fm == {}

    def test_list_values(self):
        text = '---\ncapabilities:\n  - research\n  - analysis\n---\n'
        fm = ci.parse_fm(text)
        assert isinstance(fm["capabilities"], list)
        assert "research" in fm["capabilities"]

    def test_empty_value(self):
        text = '---\ntools:\ntitle: Test\n---\n'
        fm = ci.parse_fm(text)
        assert fm["tools"] == []

    def test_comment_lines_skipped(self):
        text = '---\n# this is a comment\nid: foo\n---\n'
        fm = ci.parse_fm(text)
        assert fm["id"] == "foo"


class TestScanBuilderSubagents:
    def test_scans_agents_dir(self, monkeypatch, tmp_path):
        agents_dir = tmp_path / ".claude" / "agents"
        agents_dir.mkdir(parents=True)
        agent_file = agents_dir / "test-builder.md"
        agent_file.write_text(
            '---\nname: test-builder\ndescription: builds tests\n---\nBody\n',
            encoding="utf-8"
        )
        monkeypatch.setattr(ci, "ROOT", tmp_path)
        entries = ci.scan_builder_subagents()
        assert len(entries) == 1
        assert entries[0]["source"] == "builder_subagent"
        assert entries[0]["kind"] == "test"

    def test_empty_dir(self, monkeypatch, tmp_path):
        agents_dir = tmp_path / ".claude" / "agents"
        agents_dir.mkdir(parents=True)
        monkeypatch.setattr(ci, "ROOT", tmp_path)
        entries = ci.scan_builder_subagents()
        assert entries == []


class TestScanNucleusCards:
    def test_finds_agent_cards(self, monkeypatch, tmp_path):
        nuc_dir = tmp_path / "N01_intelligence"
        nuc_dir.mkdir()
        card = nuc_dir / "agent_card_n01.md"
        card.write_text(
            '---\nid: agent_card_n01\ntitle: N01 Card\n---\nBody\n',
            encoding="utf-8"
        )
        monkeypatch.setattr(ci, "ROOT", tmp_path)
        entries = ci.scan_nucleus_cards()
        assert len(entries) == 1
        assert entries[0]["nucleus"] == "n01"
        assert entries[0]["source"] == "nucleus_card"


class TestBuildRegistry:
    def test_structure(self, monkeypatch, tmp_path):
        # Set up minimal dirs so scans return empty
        (tmp_path / ".claude" / "agents").mkdir(parents=True)
        monkeypatch.setattr(ci, "ROOT", tmp_path)
        reg = ci.build_registry()
        assert "version" in reg
        assert "counts" in reg
        assert "indexes" in reg
        assert "agents" in reg
        assert reg["counts"]["total"] == 0


class TestQuery:
    def test_keyword_match(self):
        reg = {
            "agents": [
                {"id": "foo_agent", "name": "Foo", "domain": "test",
                 "capabilities": ["builds foo"], "description": "builds foo artifacts"},
                {"id": "bar_agent", "name": "Bar", "domain": "other",
                 "capabilities": ["builds bar"], "description": "bar stuff"},
            ]
        }
        matches = ci.query(reg, "foo")
        assert len(matches) == 1
        assert matches[0]["id"] == "foo_agent"

    def test_no_match(self):
        reg = {"agents": [
            {"id": "x", "name": "x", "domain": "x",
             "capabilities": [], "description": "x"}
        ]}
        matches = ci.query(reg, "zzzzz")
        assert matches == []

    def test_case_insensitive(self):
        reg = {"agents": [
            {"id": "Test_Agent", "name": "Test", "domain": "domain",
             "capabilities": [], "description": "desc"}
        ]}
        matches = ci.query(reg, "test_agent")
        assert len(matches) == 1
