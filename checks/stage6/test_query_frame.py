import pandas as pd
import pytest

from checks.helpers import DATA, check, load


def result(bookings):
    df = load("stage6", "query_frame").monthly_revenue(bookings)
    if not isinstance(df, pd.DataFrame):
        pytest.fail(f"monthly_revenue should return a DataFrame, got {type(df).__name__}: end with .df()")
    return df


def test_small_table():
    small = pd.DataFrame({
        "check_in": pd.to_datetime(["2026-02-10", "2026-01-31", "2026-02-01", "2026-02-02"]),
        "status": ["confirmed", "confirmed", "confirmed", "pending"], "amount_vnd": [5, 7, 10, 900],
    })
    check("the rows for a small table", result(small).values.tolist(), [["2026-01", 1, 7], ["2026-02", 2, 15]])


def test_real_bookings():
    df = result(pd.read_csv(DATA / "bookings.csv", parse_dates=["check_in"]))
    check("the columns", df.columns.tolist(), ["month", "stays", "revenue_vnd"])
    check("the months", df["month"].tolist(), ["2026-01", "2026-02", "2026-03", "2026-04", "2026-05", "2026-06"])
    check("the first row", df.values.tolist()[0], ["2026-01", 72, 222_020_000])


def test_revenue_is_a_whole_number_type():
    df = result(pd.read_csv(DATA / "bookings.csv", parse_dates=["check_in"]))
    check("the type of revenue_vnd", str(df["revenue_vnd"].dtype), "int64")
