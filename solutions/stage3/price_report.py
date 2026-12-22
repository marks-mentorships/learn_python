from price_tools import format_vnd, to_usd


def price_line(booking_id, amount_vnd):
    """Return one line of the price report."""
    return f"{booking_id}: {format_vnd(amount_vnd)} ({to_usd(amount_vnd)} USD)"


if __name__ == "__main__":
    print(price_line("B0001", 2_550_000))
