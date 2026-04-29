"""Tests for gen_tool_kind_supplement.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from gen_tool_kind_supplement import (
    PILLAR_TOOLS, KIND_TOOLS, build_supplement,
)


class TestPillarTools:
    def test_all_12_pillars(self):
        for i in range(1, 13):
            key = f"P{i:02d}"
            assert key in PILLAR_TOOLS, f"Missing pillar {key}"

    def test_each_has_tools(self):
        for pillar, tools in PILLAR_TOOLS.items():
            assert len(tools) >= 1, f"{pillar} has no tools"

    def test_tools_are_py_files(self):
        for pillar, tools in PILLAR_TOOLS.items():
            for tool in tools:
                assert tool.endswith(".py"), f"{tool} in {pillar} is not a .py file"


class TestKindTools:
    def test_knowledge_card_mapped(self):
        assert "knowledge_card" in KIND_TOOLS
        assert len(KIND_TOOLS["knowledge_card"]) >= 1

    def test_agent_mapped(self):
        assert "agent" in KIND_TOOLS

    def test_quality_gate_mapped(self):
        assert "quality_gate" in KIND_TOOLS


class TestBuildSupplement:
    def test_returns_dict(self):
        # This reads real kinds_meta.json from repo
        result = build_supplement()
        assert isinstance(result, dict)
        assert "kind_to_tools" in result
        assert "tool_to_kinds" in result
        assert result["kind_count"] > 0
