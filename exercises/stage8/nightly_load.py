"""Exercise: The nightly load

This script copies one month of bookings from the API into DuckDB. It runs every
night, so it must be safe to run again. fetch_month is ready: you wrote it in Stage 7.
Finish two functions.

load_month(db_path, month, rows)
    - creates the table when it is not there (the statement is in CREATE)
    - in one transaction: deletes the rows of that month, then inserts rows.
      If anything fails, the old rows must still be there.
    - returns the number of rows the table now has for that month

run(base_url, db_path, month)
    - fetches the month
    - when the API returns no rows, raises ValueError("no bookings for " + month) and
      leaves the table alone. An empty answer usually means that something is wrong.
    - otherwise loads the rows and returns the count

Start the practice API in another tab first:  python tools/stub_api.py

Run it:   python exercises/stage8/nightly_load.py 2026-03
          Run it twice: the count must stay the same.
Check it: press v in the course window.
"""

import argparse
from pathlib import Path

import duckdb
import requests

CREATE = "CREATE TABLE IF NOT EXISTS bookings (booking_id VARCHAR, check_in DATE, status VARCHAR, amount_vnd BIGINT)"


def fetch_month(base_url, month):
    """Return the bookings of one month from the API."""
    rows, page = [], 1
    while page is not None:
        response = requests.get(f"{base_url}/bookings", params={"page": page, "per_page": 100, "month": month}, timeout=10)
        response.raise_for_status()
        answer = response.json()
        rows.extend(answer["bookings"])
        page = answer["next_page"]
    return rows


def load_month(db_path, month, rows):
    """Replace the rows of one month and return how many there are."""
    # TODO


def run(base_url, db_path, month):
    """Fetch one month and load it. Return the number of rows."""
    # TODO


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Load one month of bookings.")
    parser.add_argument("month", help="for example 2026-03")
    args = parser.parse_args()
    Path("workspace").mkdir(exist_ok=True)
    print(run("http://127.0.0.1:8642", "workspace/nightly.duckdb", args.month), "rows")
