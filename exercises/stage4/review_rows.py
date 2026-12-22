"""Exercise: Nested JSON to a flat table

data/reviews.json is a list of reviews such as:

    {"review_id": 1, "booking_id": "B0518", "rating": 5,
     "guest": {"name": "Emma Clark", "country": "Australia"},
     "tags": ["slow wifi", "friendly host"]}

    flatten(review)               returns one flat dictionary with the keys
                                  review_id, booking_id, rating, guest_name,
                                  country, tag_count
    save_reviews(json_path, csv_path)
                                  reads the JSON file, writes one CSV row per
                                  review with those six columns and a header, and
                                  returns the number of reviews

Run it:   python exercises/stage4/review_rows.py
          (it writes reviews.csv in the workspace/ folder)
Check it: press v in the course window.
"""

import csv
import json
from pathlib import Path

COLUMNS = ["review_id", "booking_id", "rating", "guest_name", "country", "tag_count"]


def flatten(review):
    """Return one review as a flat dictionary with the keys in COLUMNS."""
    # TODO


def save_reviews(json_path, csv_path):
    """Write the reviews in json_path to csv_path and return how many there are."""
    # TODO


if __name__ == "__main__":
    Path("workspace").mkdir(exist_ok=True)
    print(save_reviews("data/reviews.json", "workspace/reviews.csv"))
