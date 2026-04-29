"""Tests for cex_8f_tagger.py -- bulk 8f: field tagging in frontmatter."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_8f_tagger import parse_frontmatter, process_file


class TestParseFrontmatter:
    """parse_frontmatter extracts kind and 8f from YAML frontmatter."""

    @pytest.mark.unit
    def test_valid_frontmatter_with_kind(self):
        lines = ["---", "id: test_001", "kind: knowledge_card", "pillar: P01", "---", "# Body"]
        result = parse_frontmatter(lines)
        assert result is not None
        fm_start, fm_end, kind_idx, kind_value, ef_idx = result
        assert fm_start == 0
        assert fm_end == 4
        assert kind_value == "knowledge_card"
        assert ef_idx == -1  # no existing 8f field

    @pytest.mark.unit
    def test_frontmatter_with_existing_8f(self):
        lines = ["---", "kind: agent", "8f: F6_PRODUCE", "---", "# Body"]
        result = parse_frontmatter(lines)
        assert result is not None
        _, _, _, kind_value, ef_idx = result
        assert kind_value == "agent"
        assert ef_idx == 2  # 8f: line is at index 2

    @pytest.mark.unit
    def test_no_frontmatter(self):
        lines = ["# Just a heading", "", "Content here"]
        result = parse_frontmatter(lines)
        assert result is None

    @pytest.mark.unit
    def test_empty_lines(self):
        result = parse_frontmatter([])
        assert result is None

    @pytest.mark.unit
    def test_frontmatter_no_kind(self):
        lines = ["---", "id: something", "pillar: P03", "---", "# Body"]
        result = parse_frontmatter(lines)
        assert result is not None
        _, _, kind_idx, kind_value, _ = result
        assert kind_idx == -1
        assert kind_value is None


class TestProcessFile:
    """process_file tags individual artifact files with 8f: fields."""

    @pytest.mark.unit
    def test_tag_file_dry_run(self, tmp_path):
        # Create a minimal artifact with kind that matches a mapping entry
        mapping = {"knowledge_card": "F3_INJECT"}
        f = tmp_path / "N01_test" / "P01_test" / "kc_example.md"
        f.parent.mkdir(parents=True)
        f.write_text(
            "---\nid: kc_example\nkind: knowledge_card\npillar: P01\n---\n# KC\n",
            encoding="utf-8",
        )
        from unittest.mock import patch
        with patch("cex_8f_tagger.CEX_ROOT", tmp_path):
            status, msg = process_file(f, mapping, apply=False, force=False)
        assert status == "tagged"
        assert "F3_INJECT" in msg

    @pytest.mark.unit
    def test_tag_file_apply_writes_8f(self, tmp_path):
        mapping = {"agent": "F6_PRODUCE"}
        f = tmp_path / "N03_test" / "P02_test" / "p02_agent_test.md"
        f.parent.mkdir(parents=True)
        f.write_text(
            "---\nid: agent_test\nkind: agent\npillar: P02\n---\n# Agent\n",
            encoding="utf-8",
        )
        from unittest.mock import patch
        with patch("cex_8f_tagger.CEX_ROOT", tmp_path):
            status, msg = process_file(f, mapping, apply=True, force=False)
        assert status == "tagged"
        content = f.read_text(encoding="utf-8")
        assert "8f: F6_PRODUCE" in content

    @pytest.mark.unit
    def test_skip_existing_8f_no_force(self, tmp_path):
        mapping = {"agent": "F6_PRODUCE"}
        f = tmp_path / "N03_test" / "P02_test" / "p02_agent_test.md"
        f.parent.mkdir(parents=True)
        f.write_text(
            "---\nid: agent_test\nkind: agent\n8f: F2_BECOME\n---\n# Agent\n",
            encoding="utf-8",
        )
        from unittest.mock import patch
        with patch("cex_8f_tagger.CEX_ROOT", tmp_path):
            status, msg = process_file(f, mapping, apply=False, force=False)
        assert status == "skipped"

    @pytest.mark.unit
    def test_kind_not_in_mapping_warns(self, tmp_path):
        mapping = {"agent": "F6_PRODUCE"}  # no entry for "widget"
        f = tmp_path / "N03_test" / "P02_test" / "p02_widget.md"
        f.parent.mkdir(parents=True)
        f.write_text(
            "---\nid: widget_1\nkind: widget\npillar: P02\n---\n# Widget\n",
            encoding="utf-8",
        )
        from unittest.mock import patch
        with patch("cex_8f_tagger.CEX_ROOT", tmp_path):
            status, msg = process_file(f, mapping, apply=False, force=False)
        assert status == "warned"

    @pytest.mark.unit
    def test_no_frontmatter_returns_none(self, tmp_path):
        mapping = {"agent": "F6_PRODUCE"}
        f = tmp_path / "plain.md"
        f.write_text("# No frontmatter\n\nJust content.\n", encoding="utf-8")
        from unittest.mock import patch
        with patch("cex_8f_tagger.CEX_ROOT", tmp_path):
            status, msg = process_file(f, mapping, apply=False, force=False)
        assert status is None
        assert msg is None
