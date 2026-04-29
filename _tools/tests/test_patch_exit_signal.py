"""Tests for cex_patch_exit_signal.py -- boot wrapper patching."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_patch_exit_signal import patch_file, RUNTIMES, NUCLEI


# =============================================================================
# Fixtures
# =============================================================================

MINIMAL_BOOT = """\
# Boot wrapper
. $PSScriptRoot/_shared/vt_enable.ps1
$cexRoot = Split-Path $PSScriptRoot -Parent
& claude --model opus $taskFile
Set-CexTitle "DONE"
"""

ALREADY_PATCHED_BOOT = """\
# Boot wrapper
. $PSScriptRoot/_shared/vt_enable.ps1
. $PSScriptRoot/_shared/emit_exit_signal.ps1
$cexRoot = Split-Path $PSScriptRoot -Parent
$cex_start_time = Get-Date
& claude --model opus $taskFile
Emit-ExitSignal -StartTime $cex_start_time
"""


@pytest.fixture
def boot_file(tmp_path):
    """Create a minimal boot script."""
    f = tmp_path / "n01_gemini.ps1"
    f.write_text(MINIMAL_BOOT, encoding="utf-8")
    return f


# =============================================================================
# patch_file
# =============================================================================


class TestPatchFile:
    @pytest.mark.unit
    def test_patches_unpatched_file(self, boot_file):
        result = patch_file(boot_file)
        assert result == "patched"
        content = boot_file.read_text(encoding="utf-8")
        assert "Emit-ExitSignal" in content
        assert "$cex_start_time = Get-Date" in content

    @pytest.mark.unit
    def test_skips_already_patched(self, tmp_path):
        f = tmp_path / "n02_codex.ps1"
        f.write_text(ALREADY_PATCHED_BOOT, encoding="utf-8")
        result = patch_file(f)
        assert result == "already-patched"

    @pytest.mark.unit
    def test_inserts_dot_source(self, boot_file):
        patch_file(boot_file)
        content = boot_file.read_text(encoding="utf-8")
        assert ". $PSScriptRoot/_shared/emit_exit_signal.ps1" in content

    @pytest.mark.unit
    def test_idempotent(self, boot_file):
        patch_file(boot_file)
        result = patch_file(boot_file)
        assert result == "already-patched"

    @pytest.mark.unit
    def test_fallback_cexroot_insertion(self, tmp_path):
        """When no `. $PSScriptRoot/_shared/` line exists, fall back to $cexRoot."""
        f = tmp_path / "n03_ollama.ps1"
        f.write_text("# Bare boot\n$cexRoot = Split-Path $PSScriptRoot\n& python main.py\n",
                      encoding="utf-8")
        result = patch_file(f)
        assert result == "patched"
        content = f.read_text(encoding="utf-8")
        assert "emit_exit_signal.ps1" in content


# =============================================================================
# Constants
# =============================================================================


class TestConstants:
    @pytest.mark.unit
    def test_runtimes_list(self):
        assert len(RUNTIMES) >= 4
        assert "gemini" in RUNTIMES
        assert "codex" in RUNTIMES

    @pytest.mark.unit
    def test_nuclei_list(self):
        assert len(NUCLEI) == 6
        assert "n07" not in NUCLEI  # N07 is orchestrator, not patched
