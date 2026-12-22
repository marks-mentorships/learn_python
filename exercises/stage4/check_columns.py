"""Exercise: Refuse a bad file

A file with a missing column should stop the job at once, with a message that says
what is wrong. Finish read_checked(path, required):

    - If one or more required columns are missing, raise a ValueError. Its text is
      "missing columns: " and then the missing names, in the order of required,
      joined with ", ":
          missing columns: nights, status
    - If the file has a header but no rows, raise ValueError("no rows").
    - Otherwise return the rows as a list of dictionaries.

csv.DictReader(f).fieldnames is the list of column names.

Run it:   python exercises/stage4/check_columns.py
Check it: press v in the course window.
"""

import csv


def read_checked(path, required):
    """Return the rows of a CSV file, or raise ValueError when it is not usable."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        # TODO: check the columns
        rows = list(reader)
    # TODO: check that there are rows
    return rows


if __name__ == "__main__":
    print(len(read_checked("data/bookings.csv", ["booking_id", "nights"])))
    read_checked("data/listings.csv", ["city", "nights", "status"])  # should stop with your error
