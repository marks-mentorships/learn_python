"""Exercise: Clean the raw bookings

data/bookings_raw.csv has repeated rows, messy statuses, amounts with commas, empty
nights and dates that are not dates. Finish clean_bookings(raw). In the result:

    1. rows that are equal in every column appear once
    2. status has no spaces at the ends and is in lowercase
    3. amount_vnd is a whole number ("6,500,000" becomes 6500000)
    4. check_in is a real date
    5. rows without nights, or without a usable check_in, are gone
    6. nights is a whole number type (int64), not a decimal

Do not change the raw table.

Run it:   python exercises/stage5/clean_bookings.py
Check it: press v in the course window.
"""

import pandas as pd


def clean_bookings(raw):
    """Return a clean copy of the raw bookings."""
    # TODO


if __name__ == "__main__":
    clean = clean_bookings(pd.read_csv("data/bookings_raw.csv"))
    print(clean)
    print(clean.dtypes)
