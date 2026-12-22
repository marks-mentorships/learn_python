"""Exercise: SQL on a DataFrame

bookings is a pandas DataFrame. Inside the function, DuckDB can read it by its name:
FROM bookings.

Finish monthly_revenue(bookings). It returns a DataFrame with one row per month, from
the first month to the last, for confirmed bookings only:

    month         text such as "2026-01"      strftime(check_in, '%Y-%m')
    stays         the number of bookings
    revenue_vnd   the sum of amount_vnd as a whole number: SUM(amount_vnd)::BIGINT

Run it:   python exercises/stage6/query_frame.py
Check it: press v in the course window.
"""

import duckdb
import pandas as pd


def monthly_revenue(bookings):
    """Return stays and revenue per month as a DataFrame."""
    # TODO


if __name__ == "__main__":
    print(monthly_revenue(pd.read_csv("data/bookings.csv", parse_dates=["check_in"])))
