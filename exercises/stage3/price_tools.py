"""Helpers for the price_report exercise. Read this file, but do not change it."""


def to_usd(amount_vnd, rate=25_400):
    """Convert VND to USD, rounded to cents."""
    return round(amount_vnd / rate, 2)


def format_vnd(amount_vnd):
    """Write an amount as text: 2550000 becomes '2,550,000 VND'."""
    return f"{amount_vnd:,} VND"
