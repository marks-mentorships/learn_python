"""Exercise: Revenue per city

bookings has listing_id but no city. listings has listing_id and city.

Finish revenue_by_city(bookings, listings). It counts only confirmed bookings and
returns a DataFrame with one row per city and these columns:

    city, stays, revenue_vnd

Highest revenue first, with the index numbered 0, 1, 2, ...

If a listing_id appears twice in listings, every one of its bookings would count
twice. Pass validate="many_to_one" to merge, so pandas raises an error instead.

Run it:   python exercises/stage5/revenue_by_city.py
Check it: press v in the course window.
"""

import pandas as pd


def revenue_by_city(bookings, listings):
    """Return stays and revenue per city, for confirmed bookings."""
    # TODO


if __name__ == "__main__":
    print(revenue_by_city(pd.read_csv("data/bookings.csv"), pd.read_csv("data/listings.csv")))
