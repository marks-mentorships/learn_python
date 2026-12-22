import pandas as pd
import pytest

from checks.helpers import DATA, check, load

BOOKINGS = pd.DataFrame({
    "booking_id": ["B1", "B2", "B3", "B4"], "listing_id": ["L1", "L2", "L1", "L2"],
    "status": ["confirmed", "confirmed", "confirmed", "cancelled"], "amount_vnd": [100, 700, 200, 9000],
})
LISTINGS = pd.DataFrame({"listing_id": ["L1", "L2"], "city": ["Hue", "Hanoi"]})


def result(bookings, listings):
    df = load("stage5", "revenue_by_city").revenue_by_city(bookings, listings)
    if not isinstance(df, pd.DataFrame):
        pytest.fail(f"revenue_by_city should return a DataFrame, got {type(df).__name__}")
    return df


def test_columns_and_index():
    df = result(BOOKINGS, LISTINGS)
    check("the columns", df.columns.tolist(), ["city", "stays", "revenue_vnd"])
    check("the index", df.index.tolist(), [0, 1])


def test_small_tables():
    check("the rows for a small table", result(BOOKINGS, LISTINGS).values.tolist(), [["Hanoi", 1, 700], ["Hue", 2, 300]])


def test_real_tables():
    df = result(pd.read_csv(DATA / "bookings.csv"), pd.read_csv(DATA / "listings.csv"))
    check("the first two rows for the course data", df.head(2).values.tolist(), [["Da Nang", 114, 367_880_000], ["Hoi An", 82, 324_400_000]])
    check("the total revenue", int(df["revenue_vnd"].sum()), 1_427_240_000)


def test_duplicate_listing_is_refused():
    twice = pd.concat([LISTINGS, LISTINGS.head(1)])
    try:
        load("stage5", "revenue_by_city").revenue_by_city(BOOKINGS, twice)
    except pd.errors.MergeError:
        return
    pytest.fail('a listing that appears twice must raise MergeError: add validate="many_to_one" to merge')
