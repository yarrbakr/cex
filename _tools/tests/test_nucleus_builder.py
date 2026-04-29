"""Tests for cex_nucleus_builder.py -- build nucleus artifacts via 8F Runner."""

import subprocess
import sys
from pathlib import Path
from unittest import mock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import cex_nucleus_builder as nb


# ======================================================================
# Module-level constants
# ======================================================================


class TestConstants:
    """Validate module-level constants are well-formed."""

    def test_build_order_has_seven_kinds(self):
        assert len(nb.BUILD_ORDER) == 7

    def test_build_order_kinds_in_kind_to_subdir(self):
        for kind in nb.BUILD_ORDER:
            assert kind in nb.KIND_TO_SUBDIR, (
                "%s in BUILD_ORDER but not in KIND_TO_SUBDIR" % kind
            )

    def test_nucleus_dirs_covers_n01_through_n07(self):
        expected = {"N01", "N02", "N03", "N04", "N05", "N06", "N07"}
        assert set(nb.NUCLEUS_DIRS.keys()) == expected

    def test_kind_to_subdir_values_are_strings(self):
        for kind, subdir in nb.KIND_TO_SUBDIR.items():
            assert isinstance(subdir, str), (
                "%s -> %r is not a string" % (kind, subdir)
            )

    def test_agent_card_maps_to_architecture(self):
        assert nb.KIND_TO_SUBDIR["agent_card"] == "architecture"


# ======================================================================
# Import and structure
# ======================================================================


class TestImport:
    def test_module_imports(self):
        assert hasattr(nb, "main")
        assert hasattr(nb, "BUILD_ORDER")
        assert hasattr(nb, "KIND_TO_SUBDIR")
        assert hasattr(nb, "NUCLEUS_DIRS")

    def test_cex_root_points_to_repo(self):
        assert nb.CEX_ROOT.is_dir()
        assert (nb.CEX_ROOT / "_tools").is_dir()


# ======================================================================
# main() with --dry-run (no LLM calls)
# ======================================================================


class TestMainDryRun:
    """main() with --dry-run should print plan without subprocess calls."""

    def test_dry_run_no_subprocess(self, capsys, monkeypatch):
        """--dry-run still calls subprocess but with --dry-run flag."""
        fake_result = subprocess.CompletedProcess(
            args=[], returncode=0,
            stdout="Verdict: PASS (dry-run)\n", stderr=""
        )
        with mock.patch("subprocess.run", return_value=fake_result) as mock_run:
            monkeypatch.setattr(
                "sys.argv",
                ["prog", "--nucleus", "N01", "--name", "research",
                 "--domain", "Research", "--dry-run"],
            )
            nb.main()
        # subprocess.run should be called once per kind in BUILD_ORDER
        assert mock_run.call_count == len(nb.BUILD_ORDER)
        # Each call should include --dry-run
        for call_args in mock_run.call_args_list:
            cmd = call_args[0][0]
            assert "--dry-run" in cmd

    def test_dry_run_prints_summary(self, capsys, monkeypatch):
        fake_result = subprocess.CompletedProcess(
            args=[], returncode=0,
            stdout="Verdict: PASS (dry-run)\n", stderr=""
        )
        with mock.patch("subprocess.run", return_value=fake_result):
            monkeypatch.setattr(
                "sys.argv",
                ["prog", "--nucleus", "N03", "--name", "engineering",
                 "--domain", "Engineering", "--dry-run"],
            )
            nb.main()
        captured = capsys.readouterr()
        assert "DRY-RUN" in captured.out
        assert "SUMMARY" in captured.out


# ======================================================================
# Partial --kinds filter
# ======================================================================


class TestKindsFilter:
    def test_only_specified_kinds_built(self, capsys, monkeypatch):
        fake_result = subprocess.CompletedProcess(
            args=[], returncode=0,
            stdout="Verdict: PASS\n", stderr=""
        )
        with mock.patch("subprocess.run", return_value=fake_result) as mock_run:
            monkeypatch.setattr(
                "sys.argv",
                ["prog", "--nucleus", "N01", "--name", "research",
                 "--domain", "Research", "--dry-run",
                 "--kinds", "agent_card", "workflow"],
            )
            nb.main()
        # Should only call subprocess twice (agent_card + workflow)
        assert mock_run.call_count == 2


# ======================================================================
# Error handling
# ======================================================================


class TestErrorHandling:
    def test_timeout_handled(self, capsys, monkeypatch):
        with mock.patch(
            "subprocess.run",
            side_effect=subprocess.TimeoutExpired(cmd="test", timeout=120),
        ):
            monkeypatch.setattr(
                "sys.argv",
                ["prog", "--nucleus", "N01", "--name", "research",
                 "--domain", "Research", "--dry-run",
                 "--kinds", "agent_card"],
            )
            nb.main()
        captured = capsys.readouterr()
        assert "TIMEOUT" in captured.out

    def test_exception_handled(self, capsys, monkeypatch):
        with mock.patch(
            "subprocess.run",
            side_effect=OSError("disk full"),
        ):
            monkeypatch.setattr(
                "sys.argv",
                ["prog", "--nucleus", "N01", "--name", "research",
                 "--domain", "Research", "--dry-run",
                 "--kinds", "agent_card"],
            )
            nb.main()
        captured = capsys.readouterr()
        assert "ERROR" in captured.out

    def test_unknown_kind_skipped(self, capsys, monkeypatch):
        fake_result = subprocess.CompletedProcess(
            args=[], returncode=0,
            stdout="Verdict: PASS\n", stderr=""
        )
        with mock.patch("subprocess.run", return_value=fake_result) as mock_run:
            monkeypatch.setattr(
                "sys.argv",
                ["prog", "--nucleus", "N01", "--name", "research",
                 "--domain", "Research", "--dry-run",
                 "--kinds", "nonexistent_kind"],
            )
            nb.main()
        captured = capsys.readouterr()
        assert "SKIP" in captured.out
        assert mock_run.call_count == 0


# ======================================================================
# Seed file loading
# ======================================================================


class TestSeedLoading:
    def test_seed_file_loaded_when_exists(self, tmp_path, capsys, monkeypatch):
        monkeypatch.setattr("cex_nucleus_builder.CEX_ROOT", tmp_path)
        seeds_dir = tmp_path / "_seeds"
        seeds_dir.mkdir()
        seed = seeds_dir / "seed_n01_research.txt"
        seed.write_text("Custom seed context for research", encoding="utf-8")
        (tmp_path / "_tools").mkdir()

        fake_result = subprocess.CompletedProcess(
            args=[], returncode=0,
            stdout="Verdict: PASS\n", stderr=""
        )
        with mock.patch("subprocess.run", return_value=fake_result) as mock_run:
            monkeypatch.setattr(
                "sys.argv",
                ["prog", "--nucleus", "N01", "--name", "research",
                 "--domain", "Research", "--dry-run",
                 "--kinds", "agent_card"],
            )
            nb.main()
        # Verify the seed was injected into the --context arg
        cmd = mock_run.call_args_list[0][0][0]
        ctx_idx = cmd.index("--context")
        context_value = cmd[ctx_idx + 1]
        assert "Custom seed context" in context_value
