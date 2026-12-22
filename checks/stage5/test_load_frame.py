import pandas as pd
import pytest

from checks.helpers import DATA, check, load


def frame(path=DATA / "bookings.csv"):
    df = load("stage5", "load_frame").load_bookings(path)
    if not isinstance(df, pd.DataFrame):
        pytest.fail(f"load_bookings should return a DataFrame, got {type(df).__name__}")
    return df


def column(df, name):
    if name not in df.columns:
        pytest.fail(f"the column {name} is missing")
    return df[name]


def test_all_rows():
    check("the number of rows", len(frame()), 600)


def test_check_in_is_a_date():
    if not pd.api.types.is_datetime64_any_dtype(column(frame(), "check_in")):
        pytest.fail("check_in is still text: use parse_dates in read_csv")


def test_price_per_night():
    check("price_per_night of the first row", float(column(frame(), "price_per_night").iloc[0]), 1_650_000.0)


def test_check_out():
    if not pd.api.types.is_datetime64_any_dtype(column(frame(), "check_out")):
        pytest.fail("check_out is not a date column: add pd.to_timedelta(...) to check_in")
    check("check_out of the first row", str(column(frame(), "check_out").iloc[0])[:10], "2026-01-21")


def test_stay_over_the_end_of_a_month(tmp_path):
    path = tmp_path / "one.csv"
    path.write_text("booking_id,check_in,nights,amount_vnd\nB1,2026-02-27,3,950\n", encoding="utf-8")
    df = frame(path)
    check("check_out for 3 nights from 2026-02-27", str(column(df, "check_out").iloc[0])[:10], "2026-03-02")
    check("price_per_night for 950 over 3 nights", float(column(df, "price_per_night").iloc[0]), 950 / 3)
