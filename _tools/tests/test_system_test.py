"""Tests for cex_system_test.py -- System test runner functions."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_system_test as st


class TestTestFunction:
    def test_pass_increments(self):
        orig_pass = st.PASS
        orig_fail = st.FAIL
        st.test("unit_test_pass", True, "ok")
        assert st.PASS == orig_pass + 1
        assert st.FAIL == orig_fail
        # Cleanup
        st.PASS = orig_pass
        st.RESULTS.pop()

    def test_fail_increments(self):
        orig_pass = st.PASS
        orig_fail = st.FAIL
        st.test("unit_test_fail", False, "bad")
        assert st.FAIL == orig_fail + 1
        assert st.PASS == orig_pass
        # Cleanup
        st.FAIL = orig_fail
        st.RESULTS.pop()

    def test_result_recorded(self):
        orig_len = len(st.RESULTS)
        st.test("unit_record", True, "detail")
        assert len(st.RESULTS) == orig_len + 1
        last = st.RESULTS[-1]
        assert last["name"] == "unit_record"
        assert last["status"] == "PASS"
        assert last["detail"] == "detail"
        # Cleanup
        st.PASS -= 1
        st.RESULTS.pop()


class TestSkipFunction:
    def test_skip_increments(self):
        orig_skip = st.SKIP
        st.skip("unit_skip", "reason")
        assert st.SKIP == orig_skip + 1
        # Cleanup
        st.SKIP = orig_skip
        st.RESULTS.pop()


class TestRunCmd:
    def test_echo(self):
        rc, out, err = st.run_cmd([sys.executable, "-c", "print('hello')"])
        assert rc == 0
        assert "hello" in out

    def test_nonexistent_command(self):
        rc, out, err = st.run_cmd(["nonexistent_cmd_xyz"])
        assert rc != 0

    def test_timeout(self):
        rc, out, err = st.run_cmd(
            [sys.executable, "-c", "import time; time.sleep(10)"],
            timeout=1
        )
        assert rc == -1


class TestModuleImport:
    def test_imports(self):
        assert hasattr(st, "test_tools")
        assert hasattr(st, "test_doctor")
        assert hasattr(st, "main")

    def test_constants(self):
        assert st.CEX_ROOT.exists()
