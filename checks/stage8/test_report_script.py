import pytest

from checks.helpers import check, last_error, run_script


def run(*args):
    return run_script("stage8", "report_script", *args)


def test_march():
    result = run("data/bookings.csv", "--month", "2026-03")
    if result.returncode != 0:
        pytest.fail(f"the exit code is {result.returncode}, expected 0: {last_error(result)}")
    check("the printed text", result.stdout.strip(), "2026-03: 78 bookings, 249,470,000 VND")


def test_month_without_bookings():
    check("the printed text for 2027-01", run("data/bookings.csv", "--month", "2027-01").stdout.strip(), "2027-01: 0 bookings, 0 VND")


def test_missing_file():
    result = run("data/nothing.csv", "--month", "2026-03")
    if "Traceback" in result.stderr:
        pytest.fail(f"a missing file should not crash the script: {last_error(result)}")
    check("the exit code for a missing file", result.returncode, 1)
    check("standard output for a missing file", result.stdout, "")
    if "ERROR" not in result.stderr:
        pytest.fail("log a message with logging.error when the file is missing")


def test_month_is_required():
    result = run("data/bookings.csv")
    check("the exit code without --month", result.returncode, 2)
    if "--month" not in result.stderr:
        pytest.fail("argparse should ask for --month: add required=True")
