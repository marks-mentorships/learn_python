"""Exercise: The most expensive listings

Finish top_listings. It gets a list of listings such as:

    {"name": "Lotus House 1", "price_vnd": 1220000}

and returns the names of the n most expensive ones, the highest price first.
When two prices are equal, the name that comes first in the alphabet goes first.
Do not change the order of the list you were given: the caller still needs it.

Run it:   python exercises/stage3/top_listings.py
Check it: press v in the course window.
"""


def top_listings(listings, n=3):
    """Return the names of the n most expensive listings."""
    # TODO


if __name__ == "__main__":
    rows = [
        {"name": "River Room 4", "price_vnd": 510_000},
        {"name": "Lotus House 1", "price_vnd": 1_220_000},
        {"name": "Bamboo House 2", "price_vnd": 1_650_000},
        {"name": "Hue House 9", "price_vnd": 1_220_000},
    ]
    print(top_listings(rows))
