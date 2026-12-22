import csv
import json

import pytest

from checks.helpers import DATA, check, load

REVIEW = {"review_id": 7, "booking_id": "B0044", "rating": 4, "guest": {"name": "Trần Minh", "country": "Vietnam"}, "tags": ["quiet", "clean"]}
FLAT = {"review_id": 7, "booking_id": "B0044", "rating": 4, "guest_name": "Trần Minh", "country": "Vietnam", "tag_count": 2}


def read(path):
    if not path.exists():
        pytest.fail("save_reviews did not write csv_path")
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_flatten():
    check("flatten(review)", load("stage4", "review_rows").flatten(REVIEW), FLAT)


def test_save_one_review(tmp_path):
    (tmp_path / "in.json").write_text(json.dumps([REVIEW]), encoding="utf-8")
    result = load("stage4", "review_rows").save_reviews(tmp_path / "in.json", tmp_path / "out.csv")
    check("save_reviews(...)", result, 1)
    check("the CSV rows", read(tmp_path / "out.csv"), [{key: str(value) for key, value in FLAT.items()}])


def test_save_all_reviews(tmp_path):
    check("save_reviews('data/reviews.json', ...)", load("stage4", "review_rows").save_reviews(DATA / "reviews.json", tmp_path / "all.csv"), 90)
    rows = read(tmp_path / "all.csv")
    check("the number of CSV rows", len(rows), 90)
    check("the columns", list(rows[0]), list(FLAT))
