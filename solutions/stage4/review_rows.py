import csv
import json

COLUMNS = ["review_id", "booking_id", "rating", "guest_name", "country", "tag_count"]


def flatten(review):
    """Return one review as a flat dictionary with the keys in COLUMNS."""
    return {
        "review_id": review["review_id"],
        "booking_id": review["booking_id"],
        "rating": review["rating"],
        "guest_name": review["guest"]["name"],
        "country": review["guest"]["country"],
        "tag_count": len(review["tags"]),
    }


def save_reviews(json_path, csv_path):
    """Write the reviews in json_path to csv_path and return how many there are."""
    with open(json_path, encoding="utf-8") as f:
        reviews = json.load(f)
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows([flatten(review) for review in reviews])
    return len(reviews)
