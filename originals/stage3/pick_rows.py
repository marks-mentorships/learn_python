"""Exercise: Three comprehensions

Each function gets a list of bookings such as:

    {"booking_id": "B0001", "city": "Hue", "status": "confirmed", "amount_vnd": 900000}

Write each body as one return line with a comprehension.

Run it:   python exercises/stage3/pick_rows.py
Check it: press v in the course window.
"""


def confirmed_ids(bookings):
    """Return a list of the booking_id of each confirmed booking, in the same order."""
    # TODO


def amount_by_id(bookings):
    """Return a dictionary: booking_id -> amount_vnd."""
    # TODO


def cities(bookings):
    """Return a list of the cities, each one once, in alphabetical order."""
    # TODO


if __name__ == "__main__":
    rows = [
        {"booking_id": "B0001", "city": "Hue", "status": "confirmed", "amount_vnd": 900_000},
        {"booking_id": "B0002", "city": "Hanoi", "status": "cancelled", "amount_vnd": 650_000},
        {"booking_id": "B0003", "city": "Hue", "status": "confirmed", "amount_vnd": 500_000},
    ]
    print(confirmed_ids(rows))
    print(amount_by_id(rows))
    print(cities(rows))
