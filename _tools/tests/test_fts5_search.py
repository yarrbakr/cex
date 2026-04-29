"""Tests for cex_fts5_search.py -- FTS5 full-text search."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_fts5_search import (
    _chunk,
    _now_iso,
    _open_db,
    _tokens,
    index_text,
    search,
)


class TestImport:
    def test_module_loads(self):
        assert callable(search)
        assert callable(index_text)


class TestTokens:
    def test_empty(self):
        assert _tokens("") == 1

    def test_short(self):
        assert _tokens("hi") == 1

    def test_normal(self):
        text = "x" * 100
        assert _tokens(text) == 25


class TestChunk:
    def test_empty(self):
        assert list(_chunk("")) == []

    def test_whitespace_only(self):
        assert list(_chunk("   ")) == []

    def test_small_text(self):
        chunks = list(_chunk("hello world", size=100))
        assert len(chunks) == 1
        assert chunks[0] == "hello world"

    def test_splits_large_text(self):
        text = "a" * 2000
        chunks = list(_chunk(text, size=800))
        assert len(chunks) >= 2


class TestNowIso:
    def test_format(self):
        ts = _now_iso()
        assert "T" in ts
        assert len(ts) > 10


class TestDatabase:
    def test_open_creates_tables(self, tmp_path):
        db_path = tmp_path / "test.db"
        conn = _open_db(db_path)
        # Check tables exist
        tables = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()
        table_names = [t["name"] for t in tables]
        assert "docs" in table_names
        conn.close()

    def test_index_and_search(self, tmp_path):
        db_path = tmp_path / "test.db"
        count = index_text("sess1", "test_source", "hello world testing search", db_path)
        assert count >= 1

        results = search("hello", top_k=5, db_path=db_path)
        assert len(results) >= 1
        assert "content" in results[0]

    def test_search_empty_db(self, tmp_path):
        db_path = tmp_path / "empty.db"
        results = search("anything", top_k=5, db_path=db_path)
        assert results == []

    def test_multiple_chunks(self, tmp_path):
        db_path = tmp_path / "multi.db"
        text = "alpha " * 500 + " beta " * 500
        count = index_text("s", "src", text, db_path)
        assert count >= 2
