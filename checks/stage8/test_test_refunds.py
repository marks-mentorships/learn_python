import os
import subprocess
import sys

import pytest

from checks.helpers import ROOT, path_of

CORRECT = (ROOT / "exercises" / "stage8" / "refunds.py").read_text(encoding="utf-8")


def run_tests(folder, old="", new=""):
    """Run the learner's tests on refunds.py with `old` replaced by `new`. Returns pytest's exit code."""
    code = CORRECT.replace(old, new) if old else CORRECT
    assert not old or code != CORRECT, f"{old!r} is not in refunds.py"
    (folder / "refunds.py").write_text(code, encoding="utf-8")
    (folder / "test_refunds.py").write_text(path_of("stage8", "test_refunds").read_text(encoding="utf-8"), encoding="utf-8")
    env = {key: value for key, value in os.environ.items() if key not in ("PYTHONPATH", "PYTEST_ADDOPTS")}
    env["PYTHONDONTWRITEBYTECODE"] = "1"  # a .pyc from a run in the same second would hide the broken version
    command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--rootdir", str(folder), "test_refunds.py"]
    return subprocess.run(command, cwd=folder, env=env, capture_output=True, stdin=subprocess.DEVNULL, timeout=9).returncode


def must_catch(folder, old, new, bug):
    if run_tests(folder) != 0:
        pytest.fail("first make your tests pass on the correct function: run pytest exercises/stage8/test_refunds.py")
    if run_tests(folder, old, new) != 1:
        pytest.fail(f"your tests still pass when {bug}")


def test_your_tests_pass_on_the_correct_code(tmp_path):
    code = run_tests(tmp_path)
    if code != 0:
        pytest.fail("pytest found no tests" if code == 5 else "your tests fail on the correct refund function: run them yourself to see why")


def test_catches_a_wrong_edge_at_14_days(tmp_path):
    must_catch(tmp_path, ">= 14", "> 14", "day 14 gives only half")


def test_catches_a_wrong_edge_at_7_days(tmp_path):
    must_catch(tmp_path, ">= 7", "> 7", "day 7 gives nothing")


def test_catches_a_wrong_half(tmp_path):
    must_catch(tmp_path, "// 2", "// 3", "the middle group gets a third, not a half")


def test_catches_missing_validation(tmp_path):
    must_catch(tmp_path, "days_before < 0", "days_before < -1000", "negative days are accepted")
