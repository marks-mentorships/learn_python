import csv

import pytest

from checks.helpers import DATA, check, load

ROWS = [
    {"booking_id": "B1", "nights": "3"},
    {"booking_id": "B2", "nights": ""},
    {"booking_id": "B3", "nights": "two"},
    {"booking_id": "B4", "nights": "10"},
]


def split(rows):
    return load("stage4", "skip_bad_rows").split_rows(rows)


def test_good_rows():
    check("good", split([dict(r) for r in ROWS])[0], [{"booking_id": "B1", "nights": 3}, {"booking_id": "B4", "nights": 10}])


def test_bad_rows():
    check("bad", split([dict(r) for r in ROWS])[1], [ROWS[1], ROWS[2]])


def test_missing_key_is_not_hidden():
    try:
        split([{"booking_id": "B5"}])
    except KeyError:
        return
    pytest.fail("a row without the key 'nights' must raise KeyError: catch only ValueError")


def test_raw_bookings_file():
    with open(DATA / "bookings_raw.csv", newline="", encoding="utf-8") as f:
        good, bad = split(list(csv.DictReader(f)))
    check("(good, bad) row counts for data/bookings_raw.csv", (len(good), len(bad)), (605, 15))
