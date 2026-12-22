import pandas as pd

from checks.helpers import DATA, check, load


def small():
    return pd.DataFrame({"status": ["confirmed", "cancelled", "pending", "cancelled"], "amount_vnd": [900, 500, 300, 100]})


def test_cancelled_rows_become_zero():
    result = load("stage5", "change_with_loc").zero_cancelled(small())
    check("amount_vnd after the call", result["amount_vnd"].tolist(), [900, 0, 300, 0])


def test_the_callers_table_is_unchanged():
    table = small()
    result = load("stage5", "change_with_loc").zero_cancelled(table)
    check("the sum in the returned table", int(result["amount_vnd"].sum()), 1200)
    check("amount_vnd in the caller's table", table["amount_vnd"].tolist(), [900, 500, 300, 100])


def test_real_bookings():
    result = load("stage5", "change_with_loc").zero_cancelled(pd.read_csv(DATA / "bookings.csv"))
    check("the new total of data/bookings.csv", int(result["amount_vnd"].sum()), 1_619_590_000)
