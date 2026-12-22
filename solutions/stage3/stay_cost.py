def stay_cost(price_per_night, nights, cleaning_fee=150_000):
    """Return the cost of a stay in VND."""
    amount = price_per_night * nights
    if nights >= 7:
        amount = amount * 90 // 100
    return amount + cleaning_fee
