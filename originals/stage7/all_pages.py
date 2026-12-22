"""Exercise: Collect every page

GET <base_url>/bookings?page=1&per_page=100 answers:

    {"page": 1, "total": 600, "bookings": [...], "next_page": 2}

On the last page, next_page is null, which becomes None in Python.

Finish all_bookings(base_url, month=None). It returns one list with the bookings of
all pages. Ask for 100 rows per page. When month is given ("2026-03"), send it as the
parameter month. Use a timeout of 10 seconds, and raise an error for an error status.

A parameter with the value None is left out by requests, so params can always
contain month.

Start the practice API in another tab first:  python tools/stub_api.py

Run it:   python exercises/stage7/all_pages.py
Check it: press v in the course window.
"""

import requests


def all_bookings(base_url, month=None):
    """Return all bookings from the API as a list of dictionaries."""
    # TODO


if __name__ == "__main__":
    print(len(all_bookings("http://127.0.0.1:8642") or []))
