def revenue_by_city(bookings, listings):
    """Return stays and revenue per city, for confirmed bookings."""
    confirmed = bookings[bookings["status"] == "confirmed"]
    joined = confirmed.merge(listings, on="listing_id", how="left", validate="many_to_one")
    totals = joined.groupby("city", as_index=False).agg(stays=("booking_id", "count"), revenue_vnd=("amount_vnd", "sum"))
    return totals.sort_values("revenue_vnd", ascending=False).reset_index(drop=True)
