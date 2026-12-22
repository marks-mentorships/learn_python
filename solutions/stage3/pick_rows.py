def confirmed_ids(bookings):
    """Return a list of the booking_id of each confirmed booking, in the same order."""
    return [b["booking_id"] for b in bookings if b["status"] == "confirmed"]


def amount_by_id(bookings):
    """Return a dictionary: booking_id -> amount_vnd."""
    return {b["booking_id"]: b["amount_vnd"] for b in bookings}


def cities(bookings):
    """Return a list of the cities, each one once, in alphabetical order."""
    return sorted({b["city"] for b in bookings})
