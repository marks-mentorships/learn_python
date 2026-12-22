import pytest

from checks.helpers import DATA, check, load


def error_text(path, required):
    try:
        load("stage4", "check_columns").read_checked(path, required)
    except ValueError as error:
        return str(error)
    pytest.fail(f"read_checked should raise ValueError for required={required}")


def test_missing_columns():
    check("the error text", error_text(DATA / "listings.csv", ["status", "city", "nights", "guests", "amount_vnd"]),
          "missing columns: status, nights, guests, amount_vnd")


def test_no_rows(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("booking_id,nights\n", encoding="utf-8")
    check("the error text", error_text(path, ["booking_id"]), "no rows")


def test_good_file():
    rows = load("stage4", "check_columns").read_checked(DATA / "listings.csv", ["city"])
    check("the number of rows for a good file", len(rows), 24)
