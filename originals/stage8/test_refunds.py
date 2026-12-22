"""Exercise: Write the tests

refunds.py, in this folder, has a function refund(amount_vnd, days_before). Read it.
This time you write the tests and the course checks them. Your tests must:

    - pass on the correct refund function
    - fail on each of four broken versions: one with a wrong edge at 14 days, one with
      a wrong edge at 7 days, one with a wrong amount for the middle group, and one
      that accepts negative days

Give each test function a name that starts with test_.

Run it:   pytest exercises/stage8/test_refunds.py
Check it: press v in the course window.
"""

import pytest

from refunds import refund


def test_early_cancellation():
    assert refund(1_000_000, 30) == 1_000_000


# TODO: more tests
