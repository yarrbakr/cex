"""Meta-tests for test_agentic_capabilities_v2.py (the test harness itself)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


class TestImport:
    def test_module_imports(self):
        import test_agentic_capabilities_v2
        assert hasattr(test_agentic_capabilities_v2, "call_ollama")
        assert hasattr(test_agentic_capabilities_v2, "e7_long_context")
        assert hasattr(test_agentic_capabilities_v2, "e8_code_correctness")

    def test_out_dir_exists_attr(self):
        from test_agentic_capabilities_v2 import OUT
        assert isinstance(OUT, Path)

    def test_has_experiment_functions(self):
        import test_agentic_capabilities_v2 as mod
        experiments = [
            "e7_long_context", "e8_code_correctness",
            "e9_error_recovery", "e10_planning",
            "e11_tool_loop", "e12_strict_format",
        ]
        for name in experiments:
            assert hasattr(mod, name), f"Missing experiment: {name}"
            assert callable(getattr(mod, name))
