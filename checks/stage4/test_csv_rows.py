from checks.helpers import DATA, check, load

FIRST = {"booking_id": "B0001", "check_in": "2026-01-18", "nights": 3, "amount_vnd": 4_950_000}


def rows(path=DATA / "bookings.csv"):
    return load("stage4", "csv_rows").read_bookings(path)


def test_first_row():
    result = rows()
    check("the first row", result[0] if result else None, FIRST)


def test_all_rows():
    result = rows()
    check("the number of rows", None if result is None else len(result), 600)
    check("the sum of nights", sum(row["nights"] for row in result), 1785)


def test_columns_in_another_order(tmp_path):
    path = tmp_path / "other.csv"
    path.write_text('amount_vnd,note,nights,check_in,booking_id\n500,"late, please call",2,2026-02-01,B9\n', encoding="utf-8")
    check("the rows of a file with other column order", rows(path), [{"booking_id": "B9", "check_in": "2026-02-01", "nights": 2, "amount_vnd": 500}])
