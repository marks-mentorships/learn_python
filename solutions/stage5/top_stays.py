def top_stays(bookings, n=5):
    """Return the n biggest confirmed stays of 3 nights or more."""
    keep = (bookings["status"] == "confirmed") & (bookings["nights"] >= 3)
    ranked = bookings[keep].sort_values(["amount_vnd", "booking_id"], ascending=[False, True])
    return ranked[["booking_id", "nights", "amount_vnd"]].head(n).reset_index(drop=True)
