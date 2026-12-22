"""Exercise: A request with a token

GET <base_url>/payouts needs a token. It answers:

    {"payouts": [{"listing_id": "L01", "paid_vnd": 12200000}, ...]}

Finish total_paid(base_url):

    - read the token from the environment variable PRACTICE_API_TOKEN
    - when the variable is not set, raise RuntimeError("PRACTICE_API_TOKEN is not set")
    - send the header  Authorization: Bearer <token>  with a timeout of 10 seconds
    - raise an error when the answer is an error status, such as 401
    - return the sum of paid_vnd

Do not write the token in this file. Set it in your terminal instead:

    export PRACTICE_API_TOKEN=demo-token

Start the practice API in another tab first:  python tools/stub_api.py

Run it:   python exercises/stage7/send_token.py
Check it: press v in the course window.
"""

import os

import requests


def total_paid(base_url):
    """Return the total of all payouts in VND."""
    # TODO


if __name__ == "__main__":
    print(total_paid("http://127.0.0.1:8642"))
