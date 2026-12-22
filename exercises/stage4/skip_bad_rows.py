"""Exercise: Keep the good rows, collect the bad ones

Finish split_rows(rows). Each row looks like {"booking_id": "B0001", "nights": "3"}.
Return two lists:

    good   the rows whose nights is a whole number, with nights as a number:
           {"booking_id": "B0001", "nights": 3}
    bad    the other rows, unchanged

A row that has no "nights" key at all is a bug in the file, not a bad value. Do not
hide it: the KeyError must stop the function.

Run it:   python exercises/stage4/skip_bad_rows.py
Check it: press v in the course window.
"""


def split_rows(rows):
    """Return (good, bad)."""
    good = []
    bad = []
    # TODO
    return good, bad


if __name__ == "__main__":
    good, bad = split_rows([
        {"booking_id": "B0001", "nights": "3"},
        {"booking_id": "B0002", "nights": ""},
        {"booking_id": "B0003", "nights": "two"},
    ])
    print("good:", good)
    print("bad: ", bad)
