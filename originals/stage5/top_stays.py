"""Exercise: The biggest stays

Finish top_stays(bookings, n). It returns a DataFrame with the n confirmed bookings
of 3 nights or more that have the highest amount_vnd:

    - highest amount first; for equal amounts, booking_id from A to Z
    - only the columns booking_id, nights and amount_vnd, in that order
    - the index numbered 0, 1, 2, ...

Run it:   python exercises/stage5/top_stays.py
Check it: press v in the course window.
"""

import pandas as pd


def top_stays(bookings, n=5):
    """Return the n biggest confirmed stays of 3 nights or more."""
    # TODO


if __name__ == "__main__":
    print(top_stays(pd.read_csv("data/bookings.csv")))
