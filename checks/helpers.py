"""Load and run learner files from the exercise checks. See "Check helpers" in SPEC.md."""

import ast
import importlib.util
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SECONDS = 10


def path_of(stage, name):
    return ROOT / "exercises" / stage / f"{name}.py"


def load(stage, name):
    """Import the learner's file fresh and return the module."""
    path = path_of(stage, name)
    if str(path.parent) not in sys.path:
        sys.path.insert(0, str(path.parent))  # so `import price_tools` works
    spec = importlib.util.spec_from_file_location(f"learner_{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_with(stage, name, **inputs):
    """Run the learner's file with other values in its input lines. Returns its variables as a dict."""
    path = path_of(stage, name)
    tree = ast.parse(path.read_text(encoding="utf-8"))
    left = dict(inputs)
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in left:
            node.value = ast.parse(repr(left.pop(node.targets[0].id)), mode="eval").body
    if left:
        pytest.fail(f"keep the input line that starts with `{next(iter(left))} =`")
    variables = {"__name__": "exercise"}
    exec(compile(ast.fix_missing_locations(tree), str(path), "exec"), variables)
    return variables


def run_script(stage, name, *args, env=None):
    """Run the learner's file as `python file.py args...` from the course root."""
    path = path_of(stage, name)
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", **(env or {})}
    try:
        return subprocess.run([sys.executable, str(path), *map(str, args)], cwd=ROOT, env=env, encoding="utf-8",
                              capture_output=True, stdin=subprocess.DEVNULL, timeout=SECONDS - 1)
    except subprocess.TimeoutExpired:
        pytest.fail("your script did not finish: look for a loop that never ends")


def last_error(run):
    """The last line a script wrote to stderr: for a crash, the error itself."""
    lines = run.stderr.strip().splitlines()
    return lines[-1] if lines else "no error text"


def same(actual, expected):
    """Equal, but 3.0 is not accepted for the whole number 3, also inside lists and dictionaries."""
    if actual != expected:
        return False
    if isinstance(expected, dict):
        return all(same(actual[key], expected[key]) for key in expected)
    if isinstance(expected, (list, tuple)):
        return all(map(same, actual, expected))
    return isinstance(actual, float) == isinstance(expected, float)


def check(what, actual, expected):
    """Fail with one sentence when actual is not the same as expected."""
    __tracebackhide__ = True
    if actual is None and expected is not None:
        if re.match(r"\w+\(", what):  # a call, such as "top_listings(rows, 3)"
            pytest.fail(f"{what} gave None: end the function with `return` and the result. `print` does not return it")
        pytest.fail(f"{what} is None: give it a value, or `return` it if a function makes it")
    if not same(actual, expected):
        message = f"{what}: expected {expected!r}, got {actual!r}"
        if "  " in message:  # the engine prints several spaces as one, which would hide the mistake
            message = re.sub("  +", lambda run: "␣" * len(run[0]), message) + " (␣ is a space)"
        pytest.fail(message)
