import pandas as pd
import pytest

from checks.helpers import DATA, check, load

SMALL = pd.DataFrame({
    "booking_id": ["B5", "B4", "B3", "B2", "B1"],
    "status": ["confirmed", "confirmed", "cancelled", "confirmed", "confirmed"],
    "nights": [3, 5, 9, 2, 4],
    "amount_vnd": [700, 900, 5000, 4000, 700],
})


def result(bookings, *args):
    df = load("stage5", "top_stays").top_stays(bookings, *args)
    if not isinstance(df, pd.DataFrame):
        pytest.fail(f"top_stays should return a DataFrame, got {type(df).__name__}")
    return df


def test_filter_and_order():
    check("the booking ids for a small table", result(SMALL, 5)["booking_id"].tolist(), ["B4", "B1", "B5"])


def test_columns_and_index():
    df = result(SMALL, 2)
    check("the columns", df.columns.tolist(), ["booking_id", "nights", "amount_vnd"])
    check("the index", df.index.tolist(), [0, 1])


def test_real_bookings():
    df = result(pd.read_csv(DATA / "bookings.csv"), 3)
    check("the top 3 of data/bookings.csv", df.values.tolist(), [["B0211", 10, 18_200_000], ["B0002", 10, 17_700_000], ["B0102", 10, 16_500_000]])
    check("the number of rows without n", len(result(pd.read_csv(DATA / "bookings.csv"))), 5)
