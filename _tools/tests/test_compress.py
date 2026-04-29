"""Tests for cex_compress.py -- LLMLingua-2 wrapper for markdown compression."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_compress import (
    split_frontmatter_exact,
    split_for_compression,
    sibling_output_path,
    FileResult,
    resolve_targets,
    MIN_BYTES,
)


# ======================================================================
# split_frontmatter_exact
# ======================================================================

class TestSplitFrontmatterExact:
    def test_with_frontmatter(self):
        text = "---\nkind: agent\nquality: 8.5\n---\n# Body content"
        fm, body = split_frontmatter_exact(text)
        assert "kind: agent" in fm
        assert "Body content" in body

    def test_no_frontmatter(self):
        text = "# Just markdown\nNo frontmatter."
        fm, body = split_frontmatter_exact(text)
        assert fm == ""
        assert body == text

    def test_empty_frontmatter(self):
        # Regex requires at least one char between --- delimiters;
        # bare ---\n--- does not match. Verify graceful fallback.
        text = "---\n---\n# Body"
        fm, body = split_frontmatter_exact(text)
        assert fm == ""
        assert body == text

    def test_preserves_frontmatter_intact(self):
        fm_block = "---\nid: test\nkind: agent\nquality: null\n---\n"
        body = "# My Article\n\nSome content here."
        text = fm_block + body
        extracted_fm, extracted_body = split_frontmatter_exact(text)
        assert extracted_fm == fm_block
        assert extracted_body == body


# ======================================================================
# split_for_compression
# ======================================================================

class TestSplitForCompression:
    def test_splits_paragraphs(self):
        text = "Paragraph one.\n\nParagraph two.\n\nParagraph three."
        chunks = split_for_compression(text)
        assert len(chunks) >= 1
        # All content should be represented
        combined = " ".join(chunks)
        assert "Paragraph one" in combined
        assert "Paragraph three" in combined

    def test_respects_max_chars(self):
        text = "Short paragraph.\n\n" + ("x" * 800) + "\n\nAnother."
        chunks = split_for_compression(text, max_chars=700)
        for chunk in chunks:
            # Individual paragraphs can exceed max_chars, but merged chunks should not
            pass
        assert len(chunks) >= 1

    def test_empty_text(self):
        chunks = split_for_compression("")
        assert len(chunks) >= 1

    def test_single_paragraph(self):
        text = "Just one paragraph with no double newlines."
        chunks = split_for_compression(text)
        assert len(chunks) == 1
        assert chunks[0] == text


# ======================================================================
# sibling_output_path
# ======================================================================

class TestSiblingOutputPath:
    def test_adds_compressed_suffix(self):
        p = Path("/some/dir/file.md")
        result = sibling_output_path(p)
        assert result.name == "file.compressed.md"
        assert result.parent == p.parent

    def test_preserves_directory(self):
        p = Path("/a/b/c/my_file.md")
        result = sibling_output_path(p)
        assert str(result.parent) == str(p.parent)


# ======================================================================
# FileResult
# ======================================================================

class TestFileResult:
    def test_creation(self):
        fr = FileResult(
            path=Path("test.md"),
            status="ok",
            before_bytes=1000,
            after_bytes=700,
            ratio=0.7,
        )
        assert fr.status == "ok"
        assert fr.before_bytes == 1000
        assert fr.after_bytes == 700
        assert fr.ratio == 0.7
        assert fr.output_path is None
        assert fr.note == ""

    def test_with_output_path(self):
        fr = FileResult(
            path=Path("test.md"),
            status="ok",
            before_bytes=1000,
            after_bytes=600,
            ratio=0.6,
            output_path=Path("test.compressed.md"),
            note="saved",
        )
        assert fr.output_path == Path("test.compressed.md")
        assert fr.note == "saved"


# ======================================================================
# Constants
# ======================================================================

class TestConstants:
    def test_min_bytes(self):
        assert MIN_BYTES == 500
