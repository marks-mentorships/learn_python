"""Exercise: CSV to typed rows

Everything in a CSV file is text. Finish read_bookings(path): it returns a list with
one dictionary per booking, with only these keys:

    booking_id   text
    check_in     text
    nights       whole number
    amount_vnd   whole number

The first row of data/bookings.csv becomes:

    {"booking_id": "B0001", "check_in": "2026-01-18", "nights": 3, "amount_vnd": 4950000}

Run it:   python exercises/stage4/csv_rows.py
Check it: press v in the course window.
"""

import csv


def read_bookings(path):
    """Return the bookings in a CSV file as a list of dictionaries."""
    # TODO


if __name__ == "__main__":
    rows = read_bookings("data/bookings.csv")
    print(rows[0] if rows else rows)
