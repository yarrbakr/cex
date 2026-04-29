"""Tests for litellm_nucleus.py (import + constants only, no network calls)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from litellm_nucleus import NUCLEUS_ROLES, SYS_TEMPLATE


class TestNucleusRoles:
    def test_all_seven(self):
        for i in range(1, 8):
            key = f"N{i:02d}"
            assert key in NUCLEUS_ROLES, f"Missing {key}"

    def test_role_tuple_shape(self):
        for nuc, (role, domain) in NUCLEUS_ROLES.items():
            assert isinstance(role, str) and len(role) > 0
            assert isinstance(domain, str) and len(domain) > 0

    def test_n07_is_orchestrator(self):
        role, _ = NUCLEUS_ROLES["N07"]
        assert "Orchestrator" in role


class TestSysTemplate:
    def test_has_placeholders(self):
        assert "{nuc_id}" in SYS_TEMPLATE
        assert "{role}" in SYS_TEMPLATE
        assert "{domain}" in SYS_TEMPLATE

    def test_format_works(self):
        result = SYS_TEMPLATE.format(nuc_id="N03", role="Builder", domain="artifacts")
        assert "N03" in result
        assert "Builder" in result

    def test_ascii_only(self):
        for ch in SYS_TEMPLATE:
            assert ord(ch) < 128, f"Non-ASCII in SYS_TEMPLATE: {repr(ch)}"
