import pandas as pd
import pytest

from checks.helpers import DATA, check, load


def clean():
    df = load("stage5", "clean_bookings").clean_bookings(pd.read_csv(DATA / "bookings_raw.csv"))
    if not isinstance(df, pd.DataFrame):
        pytest.fail(f"clean_bookings should return a DataFrame, got {type(df).__name__}")
    return df


def test_row_count():
    check("the number of clean rows", len(clean()), 577)


def test_status():
    check("the different statuses", sorted(clean()["status"].unique()), ["cancelled", "confirmed", "pending"])


def test_amount_is_a_number():
    amounts = clean()["amount_vnd"]
    if not pd.api.types.is_numeric_dtype(amounts):
        pytest.fail(f"amount_vnd has type {amounts.dtype}: remove the commas, then use pd.to_numeric")
    if not pd.api.types.is_integer_dtype(amounts):
        pytest.fail(f"amount_vnd has type {amounts.dtype}, not a whole number type: remove the commas before pd.to_numeric")
    check("the sum of amount_vnd", int(amounts.sum()), 1_845_210_000)


def test_dates_and_nights():
    df = clean()
    if not pd.api.types.is_datetime64_any_dtype(df["check_in"]):
        pytest.fail("check_in is not a date column: use pd.to_datetime")
    check("the type of nights", str(df["nights"].dtype), "int64")


def test_raw_table_is_unchanged():
    raw = pd.read_csv(DATA / "bookings_raw.csv")
    before = raw.copy()
    result = load("stage5", "clean_bookings").clean_bookings(raw)
    check("the clean table is a new DataFrame", isinstance(result, pd.DataFrame) and result is not raw, True)
    check("the raw table is the same as before", raw.equals(before), True)
