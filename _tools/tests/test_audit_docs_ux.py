"""Tests for audit_docs_ux.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from audit_docs_ux import (
    detect_license, scan_readme_sections, check_file_exists,
    REQUIRED_TOP, OSI_LICENSES, README_SECTIONS,
)


class TestDetectLicense:
    def test_mit_license(self, tmp_path):
        f = tmp_path / "LICENSE"
        f.write_text(
            "MIT License\n\nPermission is hereby granted, free of charge...\n",
            encoding="utf-8",
        )
        assert detect_license(f) == "MIT"

    def test_missing_license(self, tmp_path):
        assert detect_license(tmp_path / "LICENSE") == "MISSING"

    def test_unrecognized_license(self, tmp_path):
        f = tmp_path / "LICENSE"
        f.write_text("Some custom license text.\n", encoding="utf-8")
        assert detect_license(f) == "UNRECOGNIZED"


class TestOsiLicenses:
    def test_known_licenses_defined(self):
        assert "MIT" in OSI_LICENSES
        assert "Apache-2.0" in OSI_LICENSES
        assert "GPL-3.0" in OSI_LICENSES


class TestRequiredTop:
    def test_readme_required(self):
        assert "README.md" in REQUIRED_TOP

    def test_license_required(self):
        assert "LICENSE" in REQUIRED_TOP


class TestReadmeSections:
    def test_section_keys_defined(self):
        assert "install" in README_SECTIONS
        assert "quickstart" in README_SECTIONS
        assert "usage" in README_SECTIONS
        assert "badges" in README_SECTIONS
