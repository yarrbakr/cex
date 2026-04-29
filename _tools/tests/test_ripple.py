"""Tests for cex_ripple.py -- cross-reference propagation engine."""

import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# cex_ripple imports cex_retriever at module level. Mock it before import.
_mock_retriever = MagicMock()
_mock_retriever.find_similar = MagicMock(return_value=[])
_mock_retriever.load_index = MagicMock(return_value={})
sys.modules.setdefault("cex_retriever", _mock_retriever)

from cex_ripple import (
    parse_frontmatter,
    get_related_ids,
    get_artifact_id,
    get_quality,
    DEFAULT_MAX_RIPPLE,
    DEFAULT_MIN_SCORE,
)


# ======================================================================
# parse_frontmatter
# ======================================================================

class TestParseFrontmatter:
    def test_valid_yaml(self, tmp_path):
        md = tmp_path / "test.md"
        md.write_text(
            "---\nid: my_artifact\nkind: agent\nquality: 8.5\n---\n# Body",
            encoding="utf-8",
        )
        result = parse_frontmatter(md)
        assert result is not None
        meta, body = result
        assert meta["id"] == "my_artifact"
        assert meta["kind"] == "agent"
        assert "Body" in body

    def test_no_frontmatter(self, tmp_path):
        md = tmp_path / "plain.md"
        md.write_text("# No frontmatter here", encoding="utf-8")
        result = parse_frontmatter(md)
        assert result is None

    def test_nonexistent_file(self, tmp_path):
        result = parse_frontmatter(tmp_path / "nope.md")
        assert result is None


# ======================================================================
# get_related_ids
# ======================================================================

class TestGetRelatedIds:
    def test_extracts_related_list(self, tmp_path):
        md = tmp_path / "related.md"
        md.write_text(
            "---\nid: test\nrelated:\n  - id_a\n  - id_b\n---\n# Body",
            encoding="utf-8",
        )
        ids = get_related_ids(md)
        assert "id_a" in ids
        assert "id_b" in ids

    def test_no_related_field(self, tmp_path):
        md = tmp_path / "norel.md"
        md.write_text("---\nid: test\nkind: agent\n---\n# Body",
                       encoding="utf-8")
        ids = get_related_ids(md)
        assert ids == []

    def test_no_frontmatter(self, tmp_path):
        md = tmp_path / "plain.md"
        md.write_text("# No frontmatter", encoding="utf-8")
        ids = get_related_ids(md)
        assert ids == []


# ======================================================================
# get_artifact_id
# ======================================================================

class TestGetArtifactId:
    def test_extracts_id(self, tmp_path):
        md = tmp_path / "with_id.md"
        md.write_text("---\nid: my_custom_id\nkind: agent\n---\n# Body",
                       encoding="utf-8")
        assert get_artifact_id(md) == "my_custom_id"

    def test_fallback_to_stem(self, tmp_path):
        md = tmp_path / "no_id.md"
        md.write_text("# No frontmatter", encoding="utf-8")
        assert get_artifact_id(md) == "no_id"


# ======================================================================
# get_quality
# ======================================================================

class TestGetQuality:
    def test_numeric_quality(self, tmp_path):
        md = tmp_path / "scored.md"
        md.write_text("---\nquality: 8.7\n---\n# Scored", encoding="utf-8")
        assert get_quality(md) == 8.7

    def test_null_quality(self, tmp_path):
        md = tmp_path / "null.md"
        md.write_text("---\nquality: null\n---\n# Null", encoding="utf-8")
        assert get_quality(md) is None

    def test_no_frontmatter(self, tmp_path):
        md = tmp_path / "plain.md"
        md.write_text("# Plain", encoding="utf-8")
        assert get_quality(md) is None


# ======================================================================
# Constants
# ======================================================================

class TestConstants:
    def test_default_max_ripple(self):
        assert DEFAULT_MAX_RIPPLE == 15

    def test_default_min_score(self):
        assert DEFAULT_MIN_SCORE == 0.15
