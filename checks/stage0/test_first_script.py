import ast

import pytest

from checks.helpers import check, last_error, path_of, run_script


def test_script_runs():
    run = run_script("stage0", "first_script")
    if run.returncode != 0:
        pytest.fail(f"the script stopped with an error: {last_error(run)}")


def test_prints_the_two_lines():
    lines = [line.rstrip() for line in run_script("stage0", "first_script").stdout.splitlines()]
    check("the printed lines", lines, ["Hello, data", "Nights booked: 12"])


def test_python_does_the_multiplication():
    tree = ast.parse(path_of("stage0", "first_script").read_text(encoding="utf-8"))
    if not any(isinstance(node, ast.Mult) for node in ast.walk(tree)):
        pytest.fail("use 3 * 4 in the script instead of typing 12")
