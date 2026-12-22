def top_listings(listings, n=3):
    """Return the names of the n most expensive listings."""
    ranked = sorted(listings, key=lambda row: (-row["price_vnd"], row["name"]))
    return [row["name"] for row in ranked[:n]]
