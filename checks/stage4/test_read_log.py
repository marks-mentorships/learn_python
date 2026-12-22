import pytest

from checks.helpers import DATA, check, load

SMALL = """2026-01-05 08:00:00 INFO booking saved booking=B0001

2026-01-05 08:01:00 ERROR payment timeout booking=B0002
2026-01-05 08:02:00 INFO no ERROR here booking=B0003
2026-01-05 08:03:00 ERROR Nguyễn Hà was charged twice booking=B0004
"""


@pytest.fixture
def small(tmp_path):
    path = tmp_path / "small.log"
    path.write_text(SMALL, encoding="utf-8")
    return path


def test_counts_in_the_app_log():
    check("count_levels('data/app.log')", load("stage4", "read_log").count_levels(DATA / "app.log"), {"INFO": 171, "WARNING": 21, "ERROR": 8})


def test_counts_with_an_empty_line(small):
    check("count_levels for a file with an empty line", load("stage4", "read_log").count_levels(small), {"INFO": 2, "ERROR": 2})


def test_save_errors(small, tmp_path):
    out = tmp_path / "errors.log"
    check("save_errors(...)", load("stage4", "read_log").save_errors(small, out), 2)
    if not out.exists():
        pytest.fail("save_errors did not write out_path")
    lines = SMALL.splitlines()
    check("the lines in the new file", out.read_text(encoding="utf-8").splitlines(), [lines[2], lines[4]])
