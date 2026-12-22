import io
from contextlib import redirect_stdout

import pytest

from checks.helpers import check, last_error, load_with, run_script


def test_script_runs():
    run = run_script("stage0", "read_traceback")
    if run.returncode != 0:
        pytest.fail(f"still stops with an error: {last_error(run)}")


def test_prints_the_booking():
    check("the printed text", run_script("stage0", "read_traceback").stdout.strip(), "Booking B0001: 3 nights, 2550000 VND")


def test_works_for_another_booking():
    with redirect_stdout(io.StringIO()) as out:
        load_with("stage0", "read_traceback", booking_id="B0002", nights="2", price=500000)
    check("the text for booking B0002", out.getvalue().strip(), "Booking B0002: 2 nights, 1000000 VND")
