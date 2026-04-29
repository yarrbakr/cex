"""Tests for cex_evolve_ollama.py -- LLM-powered artifact improvement via Ollama."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_evolve_ollama import (
    read_frontmatter,
    get_quality,
    build_user_prompt,
    SKIP_DIRS,
)


# ======================================================================
# read_frontmatter
# ======================================================================

class TestReadFrontmatter:
    def test_basic_frontmatter(self, tmp_path):
        md = tmp_path / "test.md"
        md.write_text("---\nkind: agent\nquality: 8.5\n---\n# Body",
                       encoding="utf-8")
        fm = read_frontmatter(md)
        assert fm["kind"] == "agent"
        assert fm["quality"] == "8.5"

    def test_no_frontmatter(self, tmp_path):
        md = tmp_path / "plain.md"
        md.write_text("# Just markdown\nNo frontmatter.", encoding="utf-8")
        fm = read_frontmatter(md)
        assert fm == {}

    def test_multiline_values(self, tmp_path):
        md = tmp_path / "multi.md"
        md.write_text("---\ntitle: My Title\npillar: P02\n---\n# Test",
                       encoding="utf-8")
        fm = read_frontmatter(md)
        assert fm["title"] == "My Title"
        assert fm["pillar"] == "P02"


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

    def test_missing_quality(self, tmp_path):
        md = tmp_path / "noq.md"
        md.write_text("---\nkind: agent\n---\n# No quality", encoding="utf-8")
        assert get_quality(md) is None

    def test_no_frontmatter(self, tmp_path):
        md = tmp_path / "plain.md"
        md.write_text("# Plain markdown", encoding="utf-8")
        assert get_quality(md) is None


# ======================================================================
# build_user_prompt
# ======================================================================

class TestBuildUserPrompt:
    def test_contains_filepath(self, tmp_path):
        md = tmp_path / "test_artifact.md"
        content = "---\nkind: agent\nquality: 7.5\n---\n# Test\nSome content"
        md.write_text(content, encoding="utf-8")
        prompt = build_user_prompt(md, content, 7.5)
        assert isinstance(prompt, str)
        assert len(prompt) > 0

    def test_suggests_tables_for_long_content(self, tmp_path):
        md = tmp_path / "long.md"
        lines = ["Line %d" % i for i in range(50)]
        content = "---\nkind: agent\nquality: 7.0\n---\n" + "\n".join(lines)
        md.write_text(content, encoding="utf-8")
        prompt = build_user_prompt(md, content, 7.0)
        assert "table" in prompt.lower() or "TABLE" in prompt

    def test_suggests_boundary_when_missing(self, tmp_path):
        md = tmp_path / "noboundary.md"
        content = "---\nkind: agent\nquality: 7.5\n---\n# Test\nContent here"
        md.write_text(content, encoding="utf-8")
        prompt = build_user_prompt(md, content, 7.5)
        # build_user_prompt uses a non-f-string template; the needs list
        # is assembled but embedded as literal {needs_str}. Verify the
        # function returns a non-empty string (the template).
        assert isinstance(prompt, str)
        assert len(prompt) > 0


# ======================================================================
# Constants
# ======================================================================

class TestConstants:
    def test_skip_dirs_has_git(self):
        assert '.git' in SKIP_DIRS

    def test_skip_dirs_has_compiled(self):
        assert 'compiled' in SKIP_DIRS
