"""A wrong answer must get the message that helps: the engine shows only the first error line of a failed test."""

import shutil

import pytest

from tests.test_engine_smoke import ROOT, verify

WRONG = [
    ("stage1", "booking_total", "total * 0.3", "totl * 0.3", "line 6 of booking_total.py: NameError: name 'totl'"),
    ("stage1", "clean_city", ".strip()", "", "got ('␣␣Hanoi ', '␣␣H', False)"),
    ("stage3", "top_listings", "return [", "[", "`print` does not return it"),
    ("stage7", "retry_request", " or attempt == tries - 1", "", "no wait after the last try): expected [1.0], got [1.0, 2.0]"),
]


@pytest.mark.parametrize(("stage", "name", "old", "new", "message"), WRONG)
def test_message(tmp_path, stage, name, old, new, message):
    course = tmp_path / "course"
    shutil.copytree(ROOT, course, ignore=shutil.ignore_patterns(".git", ".venv", "node_modules", "images", "workspace", "progress.txt"))
    solution = (course / "solutions" / stage / f"{name}.py").read_text(encoding="utf-8")
    assert old in solution
    (course / "exercises" / stage / f"{name}.py").write_text(solution.replace(old, new), encoding="utf-8")
    assert message in " ".join(verify(course, name).split())
