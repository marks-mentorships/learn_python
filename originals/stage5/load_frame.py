"""Exercise: Load the bookings

Finish load_bookings(path). It reads a bookings CSV into a DataFrame and:

    1. turns check_in into real dates (not text)
    2. adds price_per_night: amount_vnd divided by nights
    3. adds check_out: check_in plus the number of nights

    pd.to_timedelta(df["nights"], unit="D")  turns a column of numbers into days.

Run it:   python exercises/stage5/load_frame.py
Check it: press v in the course window.
"""

import pandas as pd


def load_bookings(path):
    """Return the bookings as a DataFrame with price_per_night and check_out."""
    # TODO


if __name__ == "__main__":
    print(load_bookings("data/bookings.csv"))
