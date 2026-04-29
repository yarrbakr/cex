"""Tests for audit_security_brand.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from audit_security_brand import (
    scan_text, in_safe_dir, is_safe_match, redact_snippet, PATTERNS,
)


class TestScanText:
    def test_detects_anthropic_key(self):
        text = "key = 'sk-ant-api03-abcdefghijklmnopqrstuvwxyz0123456789ABCDEF'"
        findings = scan_text("test.py", text)
        names = [f[0] for f in findings]
        assert "anthropic_key" in names

    def test_detects_brand_string(self):
        text = "Welcome to Gato3 platform"
        findings = scan_text("readme.md", text)
        names = [f[0] for f in findings]
        assert "brand_gato3" in names

    def test_brand_owner_skips_brand(self):
        text = "BRAND_NAME: Gato3"
        findings = scan_text(".cex/brand/brand_config.yaml", text)
        names = [f[0] for f in findings]
        assert "brand_gato3" not in names

    def test_allowlist_marker_skips(self):
        text = "key = 'sk-ant-api03-test' # allowlist-secret"
        findings = scan_text("example.py", text)
        assert len(findings) == 0

    def test_clean_text(self):
        text = "from pathlib import Path\nx = 42\n"
        findings = scan_text("clean.py", text)
        assert len(findings) == 0


class TestInSafeDir:
    def test_git_dir(self):
        assert in_safe_dir(".git/objects/abc") is True

    def test_runtime(self):
        assert in_safe_dir(".cex/runtime/signals/test.json") is True

    def test_normal_path(self):
        assert in_safe_dir("_tools/cex_doctor.py") is False

    def test_reports_audit(self):
        assert in_safe_dir("_reports/audit/test.md") is True


class TestIsSafeMatch:
    def test_anthropic_email_safe(self):
        assert is_safe_match("email_other", "noreply@anthropic.com") is True

    def test_example_email_safe(self):
        assert is_safe_match("email_other", "test@example.com") is True

    def test_real_email_not_safe(self):
        assert is_safe_match("email_other", "user@realcompany.io") is False

    def test_common_port_safe(self):
        assert is_safe_match("localhost_port", "localhost:8080") is True


class TestRedactSnippet:
    def test_redacts_critical(self):
        import re
        text = "key = sk-ant-api03-ABCDEFGH1234567890abcdefghijklmnopqrstuvwxyz"
        match = PATTERNS["anthropic_key"].search(text)
        if match:
            result = redact_snippet("anthropic_key", text, match)
            assert "<REDACTED-anthropic_key>" in result
            assert "ABCDEFGH" not in result

    def test_non_critical_unchanged(self):
        import re
        text = "path = C:\\Users\\test"
        match = re.search(r"C:\\", text)
        if match:
            result = redact_snippet("brand_cex_user", text, match)
            assert "C:\\" in result  # not in critical set

    def test_truncates_long(self):
        import re
        text = "x" * 200
        match = re.search(r"x+", text)
        if match:
            result = redact_snippet("other", text, match)
            assert len(result) <= 140
