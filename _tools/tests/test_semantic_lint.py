"""Tests for cex_semantic_lint.py -- Semantic linting checks."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_semantic_lint import (
    Finding,
    parse_file,
    collect_artifacts,
    build_link_graph,
    check_broken_links,
    check_orphans,
    check_density_low,
    WIKILINK_RE,
    SKIP_DIRS,
)


def _make_artifact(tmp_path, name, aid, body="# Title\n\nContent.", related=None, wikilinks=None):
    """Helper to create a minimal artifact file."""
    rel_str = ""
    if related:
        rel_str = "related:\n" + "\n".join(f"  - {r}" for r in related)
    fm = f"---\nid: {aid}\nkind: knowledge_card\npillar: P01\ntitle: Test\nversion: 1.0\nquality: null\n{rel_str}\n---\n\n"
    wl_str = ""
    if wikilinks:
        wl_str = "\n".join(f"See [[{w}]]" for w in wikilinks)
    content = fm + body + "\n" + wl_str
    f = tmp_path / name
    f.write_text(content, encoding="utf-8")
    return f


class TestFinding:
    @pytest.mark.unit
    def test_str_representation(self, tmp_path):
        import cex_semantic_lint as mod
        orig = mod.CEX_ROOT
        mod.CEX_ROOT = tmp_path
        try:
            p = tmp_path / "test.md"
            p.write_text("", encoding="utf-8")
            f = Finding("ERROR", "BROKEN_LINK", p, "test_id", "target not found")
            s = str(f)
            assert "ERROR" in s
            assert "BROKEN_LINK" in s
        finally:
            mod.CEX_ROOT = orig

    @pytest.mark.unit
    def test_to_tsv(self, tmp_path):
        import cex_semantic_lint as mod
        orig = mod.CEX_ROOT
        mod.CEX_ROOT = tmp_path
        try:
            p = tmp_path / "x.md"
            p.write_text("", encoding="utf-8")
            f = Finding("WARN", "ORPHAN", p, "x_id", "isolated")
            tsv = f.to_tsv()
            assert "\t" in tsv
            assert "ORPHAN" in tsv
        finally:
            mod.CEX_ROOT = orig


class TestParseFile:
    @pytest.mark.unit
    def test_valid_frontmatter(self, tmp_path):
        f = _make_artifact(tmp_path, "kc_test.md", "kc_test")
        result = parse_file(f)
        assert result is not None
        meta, body = result
        assert meta["id"] == "kc_test"

    @pytest.mark.unit
    def test_no_frontmatter(self, tmp_path):
        f = tmp_path / "plain.md"
        f.write_text("# No frontmatter\nJust text.", encoding="utf-8")
        result = parse_file(f)
        assert result is None

    @pytest.mark.unit
    def test_nonexistent_file(self, tmp_path):
        result = parse_file(tmp_path / "nope.md")
        assert result is None


class TestWikilinkRegex:
    @pytest.mark.unit
    def test_finds_wikilinks(self):
        text = "See [[kc_testing]] and [[agent_sales]]."
        matches = WIKILINK_RE.findall(text)
        assert "kc_testing" in matches
        assert "agent_sales" in matches

    @pytest.mark.unit
    def test_no_wikilinks(self):
        assert WIKILINK_RE.findall("no links here") == []


class TestBuildLinkGraph:
    @pytest.mark.unit
    def test_graph_from_related_field(self, tmp_path):
        a = _make_artifact(tmp_path, "a.md", "a", related=["b"])
        b = _make_artifact(tmp_path, "b.md", "b")
        id_to_path, outlinks, inlinks = build_link_graph([a, b])
        assert "b" in outlinks["a"]
        assert "a" in inlinks["b"]

    @pytest.mark.unit
    def test_graph_from_wikilinks(self, tmp_path):
        a = _make_artifact(tmp_path, "a.md", "a", wikilinks=["c"])
        c = _make_artifact(tmp_path, "c.md", "c")
        id_to_path, outlinks, inlinks = build_link_graph([a, c])
        assert "c" in outlinks["a"]


class TestCheckBrokenLinks:
    @pytest.mark.unit
    def test_detects_broken_link(self, tmp_path):
        a = _make_artifact(tmp_path, "a.md", "a", related=["nonexistent"])
        id_to_path, outlinks, inlinks = build_link_graph([a])
        findings = check_broken_links(id_to_path, outlinks, id_to_path)
        assert len(findings) >= 1
        assert findings[0].check == "BROKEN_LINK"

    @pytest.mark.unit
    def test_no_broken_links(self, tmp_path):
        a = _make_artifact(tmp_path, "a.md", "a", related=["b"])
        b = _make_artifact(tmp_path, "b.md", "b")
        id_to_path, outlinks, inlinks = build_link_graph([a, b])
        findings = check_broken_links(id_to_path, outlinks, id_to_path)
        assert len(findings) == 0


class TestCheckOrphans:
    @pytest.mark.unit
    def test_detects_orphan(self, tmp_path):
        a = _make_artifact(tmp_path, "a.md", "a")
        id_to_path, outlinks, inlinks = build_link_graph([a])
        findings = check_orphans(id_to_path, outlinks, inlinks)
        assert len(findings) >= 1
        assert findings[0].check == "ORPHAN"

    @pytest.mark.unit
    def test_connected_not_orphan(self, tmp_path):
        a = _make_artifact(tmp_path, "a.md", "a", related=["b"])
        b = _make_artifact(tmp_path, "b.md", "b")
        id_to_path, outlinks, inlinks = build_link_graph([a, b])
        findings = check_orphans(id_to_path, outlinks, inlinks)
        # a has outlinks, b has inlinks -- neither is orphan
        orphan_ids = [f.artifact_id for f in findings]
        assert "a" not in orphan_ids
        assert "b" not in orphan_ids
