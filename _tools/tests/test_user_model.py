"""Tests for cex_user_model.py -- Honcho-pattern Peer/Session/Message store."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_user_model import Peer, Session, _open_db, _tokens


class TestTokenEstimator:
    @pytest.mark.unit
    def test_basic(self):
        assert _tokens("abcd") == 1

    @pytest.mark.unit
    def test_empty_returns_one(self):
        assert _tokens("") == 1

    @pytest.mark.unit
    def test_longer_text(self):
        text = "a" * 100
        assert _tokens(text) == 25


class TestPeer:
    @pytest.mark.unit
    def test_create_and_exists(self, tmp_path):
        conn = _open_db("alice", db_dir=tmp_path)
        peer = Peer(conn, "alice")
        assert not peer.exists()
        peer.create()
        assert peer.exists()
        conn.close()

    @pytest.mark.unit
    def test_default_collections(self, tmp_path):
        conn = _open_db("bob", db_dir=tmp_path)
        peer = Peer(conn, "bob")
        peer.create()
        rows = conn.execute(
            "SELECT name FROM collections WHERE peer_id=?", ("bob",)
        ).fetchall()
        names = {r["name"] for r in rows}
        assert "preferences" in names
        assert "working_style" in names
        assert "context_history" in names
        conn.close()

    @pytest.mark.unit
    def test_add_to_collection(self, tmp_path):
        conn = _open_db("carol", db_dir=tmp_path)
        peer = Peer(conn, "carol")
        peer.create()
        doc_id = peer.add_to_collection("preferences", "Prefers dark mode")
        assert doc_id > 0
        conn.close()

    @pytest.mark.unit
    def test_heuristic_insight(self, tmp_path):
        conn = _open_db("dave", db_dir=tmp_path)
        peer = Peer(conn, "dave")
        peer.create()
        peer.add_to_collection("preferences", "Likes concise output")
        result = peer.chat("concise")
        assert "concise" in result.lower() or "No derived facts" not in result
        conn.close()


class TestSession:
    @pytest.mark.unit
    def test_add_message(self, tmp_path):
        conn = _open_db("eve", db_dir=tmp_path)
        peer = Peer(conn, "eve")
        peer.create()
        session = Session(conn, "eve", "s1")
        session.ensure()
        msg_id = session.add_message("user", "Hello world")
        assert msg_id > 0
        conn.close()

    @pytest.mark.unit
    def test_representation(self, tmp_path):
        conn = _open_db("frank", db_dir=tmp_path)
        peer = Peer(conn, "frank")
        peer.create()
        session = Session(conn, "frank", "s2")
        session.ensure()
        session.add_message("user", "Test message")
        rep = session.representation()
        assert "Test message" in rep
        conn.close()

    @pytest.mark.unit
    def test_context_with_budget(self, tmp_path):
        conn = _open_db("grace", db_dir=tmp_path)
        peer = Peer(conn, "grace")
        peer.create()
        peer.add_to_collection("preferences", "Likes tables")
        session = Session(conn, "grace", "s3")
        session.ensure()
        session.add_message("user", "Show me the data")
        ctx = session.context(token_budget=500)
        assert "No context available" not in ctx
        conn.close()

    @pytest.mark.unit
    def test_compact(self, tmp_path):
        conn = _open_db("heidi", db_dir=tmp_path)
        peer = Peer(conn, "heidi")
        peer.create()
        session = Session(conn, "heidi", "s4")
        session.ensure()
        # Insert enough messages to trigger compact when called manually
        for i in range(15):
            session.add_message("user", "Message number %d" % i)
        removed = session.compact()
        assert removed == 5  # 15 - COMPACT_KEEP(10)
        conn.close()
