"""Meta-tests for test_wave1_builder_gen_v2.py (the test harness itself)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# test_wave1_builder_gen_v2.py imports wave1_builder_gen_v2.py which may
# not exist (it was a one-shot generator). Skip all tests if unavailable.
try:
    import test_wave1_builder_gen_v2
    HAS_MODULE = True
except (ImportError, ModuleNotFoundError):
    HAS_MODULE = False

pytestmark = pytest.mark.skipif(
    not HAS_MODULE,
    reason="wave1_builder_gen_v2.py not present (one-shot generator)",
)


class TestImport:
    def test_module_imports(self):
        assert hasattr(test_wave1_builder_gen_v2, "test_system_prompt_llm_function_is_become")
        assert hasattr(test_wave1_builder_gen_v2, "test_schema_quality_field_is_null")

    def test_has_pass_fail_constants(self):
        from test_wave1_builder_gen_v2 import PASS, FAIL
        assert PASS == "[PASS]"
        assert FAIL == "[FAIL]"

    def test_functions_callable(self):
        import test_wave1_builder_gen_v2 as mod
        for name in dir(mod):
            if name.startswith("test_"):
                func = getattr(mod, name)
                assert callable(func), f"{name} is not callable"
