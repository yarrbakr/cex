"""Tests for audit_cross_platform.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from audit_cross_platform import scan_text, PATTERNS, find_ps1_without_bash


class TestScanText:
    def test_detects_hardcoded_drive(self):
        text = "path = 'C:\\\\Users\\\\test'"
        findings = scan_text("test.py", text)
        names = [f[0] for f in findings]
        assert "hardcoded_drive" in names

    def test_detects_powershell_file(self):
        text = "os.system('powershell -File script.ps1')"
        findings = scan_text("test.py", text)
        names = [f[0] for f in findings]
        assert "powershell_file" in names

    def test_clean_file_no_findings(self):
        text = "from pathlib import Path\ndata = Path.home()\n"
        findings = scan_text("clean.py", text)
        assert len(findings) == 0

    def test_detects_winreg(self):
        text = "import winreg\nkey = winreg.OpenKey(...)"
        findings = scan_text("test.py", text)
        names = [f[0] for f in findings]
        assert "winreg_import" in names


class TestPatterns:
    def test_all_patterns_compile(self):
        for name, pat in PATTERNS.items():
            assert pat is not None, f"Pattern {name} is None"
            assert hasattr(pat, "search"), f"Pattern {name} not a regex"


class TestFindPs1WithoutBash:
    def test_finds_missing_sh(self):
        records = [
            {"path": "boot/n01.ps1", "lines": 50},
            {"path": "boot/n01.sh", "lines": 30},
            {"path": "boot/n02.ps1", "lines": 40},
        ]
        rows = find_ps1_without_bash(records)
        ps1_names = [r["ps1"] for r in rows]
        assert "boot/n01.ps1" in ps1_names
        n01_row = [r for r in rows if r["ps1"] == "boot/n01.ps1"][0]
        assert n01_row["has_sh"] is True

    def test_empty_records(self):
        assert find_ps1_without_bash([]) == []
