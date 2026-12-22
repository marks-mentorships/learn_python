"""Exercise: Ask the API for one listing

GET <base_url>/listings/L01 returns a listing as JSON.
Finish get_listing(base_url, listing_id):

    - send the request with a timeout of 10 seconds
    - when the status is 404, return None: this listing does not exist
    - for any other error status, raise the error with raise_for_status()
    - otherwise return the listing as a dictionary

Start the practice API in another tab first:  python tools/stub_api.py

Run it:   python exercises/stage7/get_listing.py
Check it: press v in the course window.
"""

import requests


def get_listing(base_url, listing_id):
    """Return one listing as a dictionary, or None when it does not exist."""
    # TODO


if __name__ == "__main__":
    print(get_listing("http://127.0.0.1:8642", "L01"))
    print(get_listing("http://127.0.0.1:8642", "L99"))
