"""Tests for cex_agent_spawn.py -- agent spawn/fork dispatch."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_agent_spawn import (
    Isolation,
    SpawnMode,
    TaskNotification,
    WorkerState,
    WorkerStatus,
    validate_agent_config,
    write_task_notification,
)


# ======================================================================
# Enums
# ======================================================================

class TestEnums:
    def test_spawn_mode_values(self):
        assert SpawnMode.SPAWN.value == "spawn"
        assert SpawnMode.FORK.value == "fork"

    def test_isolation_values(self):
        assert Isolation.DEFAULT.value == "default"
        assert Isolation.WORKTREE.value == "worktree"

    def test_worker_status_values(self):
        assert WorkerStatus.PENDING.value == "pending"
        assert WorkerStatus.COMPLETED.value == "completed"
        assert WorkerStatus.FAILED.value == "failed"


# ======================================================================
# WorkerState
# ======================================================================

class TestWorkerState:
    def test_is_alive_pending(self):
        ws = WorkerState(worker_id="w1", nucleus="n03", mode="spawn",
                         status="pending")
        assert ws.is_alive is True

    def test_is_alive_running(self):
        ws = WorkerState(worker_id="w1", nucleus="n03", mode="spawn",
                         status="running")
        assert ws.is_alive is True

    def test_is_alive_completed(self):
        ws = WorkerState(worker_id="w1", nucleus="n03", mode="spawn",
                         status="completed")
        assert ws.is_alive is False

    def test_is_alive_failed(self):
        ws = WorkerState(worker_id="w1", nucleus="n03", mode="spawn",
                         status="failed")
        assert ws.is_alive is False

    def test_elapsed_ms(self):
        import time
        ws = WorkerState(worker_id="w1", nucleus="n03", mode="spawn",
                         started_at=time.time() - 2.0, completed_at=time.time())
        assert ws.elapsed_ms >= 1900
        assert ws.elapsed_ms <= 2200


# ======================================================================
# TaskNotification
# ======================================================================

class TestTaskNotification:
    def test_to_dict(self):
        tn = TaskNotification(
            task_id="w1", status="completed", summary="done",
            nucleus="n03", quality_score=9.0,
        )
        d = tn.to_dict()
        assert d["task_id"] == "w1"
        assert d["status"] == "completed"
        assert d["quality_score"] == 9.0

    def test_to_yaml(self):
        tn = TaskNotification(task_id="w2", status="failed", summary="oops")
        y = tn.to_yaml()
        assert "task_id: w2" in y
        assert "failed" in y

    def test_defaults(self):
        tn = TaskNotification(task_id="w3", status="completed", summary="ok")
        assert tn.result == ""
        assert tn.total_tokens == 0
        assert tn.tool_uses == 0
        assert tn.continuations == 0


# ======================================================================
# validate_agent_config
# ======================================================================

class TestValidateAgentConfig:
    def test_valid(self):
        assert validate_agent_config("n03", "build something") is True

    def test_invalid_nucleus(self):
        import pytest
        with pytest.raises(ValueError, match="Invalid nucleus"):
            validate_agent_config("n99", "task")

    def test_empty_task(self):
        import pytest
        with pytest.raises(ValueError, match="empty"):
            validate_agent_config("n03", "")

    def test_whitespace_task(self):
        import pytest
        with pytest.raises(ValueError, match="empty"):
            validate_agent_config("n03", "   ")

    def test_uppercase_nucleus(self):
        assert validate_agent_config("N03", "task") is True


# ======================================================================
# write_task_notification
# ======================================================================

class TestWriteTaskNotification:
    def test_writes_yaml(self, tmp_path, monkeypatch):
        import cex_agent_spawn
        monkeypatch.setattr(cex_agent_spawn, "SIGNAL_DIR", tmp_path)

        result_path = write_task_notification(
            worker_id="test_worker",
            status="completed",
            summary="all good",
            nucleus="n03",
            quality_score=8.5,
        )
        assert Path(result_path).exists()
        import yaml
        data = yaml.safe_load(Path(result_path).read_text(encoding="utf-8"))
        assert data["task_id"] == "test_worker"
        assert data["status"] == "completed"
        assert data["quality_score"] == 8.5
