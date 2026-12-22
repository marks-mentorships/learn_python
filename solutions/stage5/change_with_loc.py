def zero_cancelled(bookings):
    """Return a copy of bookings where cancelled rows have amount_vnd 0."""
    result = bookings.copy()
    result.loc[result["status"] == "cancelled", "amount_vnd"] = 0
    return result
