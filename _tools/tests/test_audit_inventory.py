"""Tests for audit_inventory.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from audit_inventory import (
    classify_path, extract_frontmatter_kind, extract_refs,
    should_skip, inventory_file,
)


class TestClassifyPath:
    def test_py_tool(self):
        assert classify_path(Path("_tools/cex_doctor.py")) == "tool"

    def test_py_test(self):
        assert classify_path(Path("_tools/tests/test_doctor.py")) == "test"

    def test_py_sdk(self):
        assert classify_path(Path("cex_sdk/core/engine.py")) == "sdk"

    def test_md_builder_iso(self):
        assert classify_path(Path("archetypes/builders/agent-builder/bld_model.md")) == "builder_iso"

    def test_script(self):
        assert classify_path(Path("boot/n01.ps1")) == "script"
        assert classify_path(Path("boot/n01.sh")) == "script"

    def test_yaml_schema(self):
        assert classify_path(Path("P01_knowledge/_schema.yaml")) == "schema"

    def test_unknown_ext(self):
        assert classify_path(Path("random.xyz")) == "unknown"


class TestExtractFrontmatterKind:
    def test_valid_kind(self):
        text = "---\nid: test\nkind: knowledge_card\n---\n# Body\n"
        assert extract_frontmatter_kind(text) == "knowledge_card"

    def test_no_frontmatter(self):
        assert extract_frontmatter_kind("# Just a heading\n") is None

    def test_no_kind_field(self):
        text = "---\nid: test\ntitle: Hello\n---\n# Body\n"
        assert extract_frontmatter_kind(text) is None


class TestExtractRefs:
    def test_py_imports(self):
        text = "import os\nfrom pathlib import Path\n"
        refs = extract_refs(text, ".py")
        assert "os" in refs
        assert "pathlib" in refs

    def test_md_links(self):
        text = "See [docs](../docs/readme.md) and [api](api.md)\n"
        refs = extract_refs(text, ".md")
        assert len(refs) == 2

    def test_md_ignores_http(self):
        text = "Visit [site](https://example.com)\n"
        refs = extract_refs(text, ".md")
        assert len(refs) == 0


class TestShouldSkip:
    def test_git_dir(self, monkeypatch):
        import audit_inventory
        root = Path(audit_inventory.ROOT)
        f = root / ".git" / "objects" / "abc" / "file"
        # We only need the parts check, not actual file existence
        assert should_skip(f) is True

    def test_venv(self, monkeypatch):
        import audit_inventory
        root = Path(audit_inventory.ROOT)
        f = root / ".venv_litellm" / "lib" / "test.py"
        assert should_skip(f) is True


class TestInventoryFile:
    def test_basic_py_file(self, tmp_path, monkeypatch):
        import audit_inventory
        monkeypatch.setattr(audit_inventory, "ROOT", tmp_path)
        f = tmp_path / "tool.py"
        f.write_text("import os\ndef main():\n    pass\n", encoding="utf-8")
        rec = inventory_file(f)
        assert rec["lines"] >= 1
        assert rec["size_bytes"] > 0

    def test_md_file_with_frontmatter(self, tmp_path, monkeypatch):
        import audit_inventory
        monkeypatch.setattr(audit_inventory, "ROOT", tmp_path)
        f = tmp_path / "kc_test.md"
        f.write_text("---\nid: test\nkind: knowledge_card\n---\n# Hello\n", encoding="utf-8")
        rec = inventory_file(f)
        assert rec["frontmatter_kind"] == "knowledge_card"
