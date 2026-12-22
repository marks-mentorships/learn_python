import os
import platform
import sys
from pathlib import Path

import pandas
import pytest

from checks.helpers import check, load


def test_python_path_is_the_course_environment():
    answer = load("stage0", "check_env").PYTHON_PATH.strip()
    if not answer:
        pytest.fail("PYTHON_PATH is empty: run `which python` in your second tab and copy the path")
    folder, course = Path(answer).expanduser().parent, Path(sys.executable).parent
    if not folder.is_dir() or not os.path.samefile(folder, course):
        pytest.fail(f"PYTHON_PATH should be inside {course}: activate .venv, then run `which python` again")


def test_python_version():
    check("PYTHON_VERSION", load("stage0", "check_env").PYTHON_VERSION.strip(), platform.python_version())


def test_pandas_version():
    check("PANDAS_VERSION", load("stage0", "check_env").PANDAS_VERSION.strip(), pandas.__version__)
