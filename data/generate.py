"""Write the course data files. Same seed, same bytes: python data/generate.py [folder]"""

import csv
import json
import random
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

CITIES = {"Hanoi": 650_000, "Hoi An": 800_000, "Da Nang": 750_000, "Hue": 500_000, "Sa Pa": 700_000}
ROOMS = {"room": 1.0, "studio": 1.4, "house": 2.2}
WORDS = ["Lotus", "Bamboo", "Lantern", "River", "Jasmine", "Old Quarter", "Rice Field", "Sunrise"]
GUESTS = [("Nguyễn Hà", "Vietnam"), ("Trần Minh", "Vietnam"), ("Lê Thảo", "Vietnam"), ("Emma Clark", "Australia"),
          ("Lucas Martin", "France"), ("Yuki Sato", "Japan"), ("Mina Kim", "South Korea"), ("Noah Weber", "Germany")]
TAGS = ["clean", "quiet", "central", "good breakfast", "slow wifi", "friendly host"]


def build(seed=42):
    rng = random.Random(seed)
    listings = []
    for i in range(1, 25):
        city = list(CITIES)[(i - 1) % 5]
        room = rng.choice(list(ROOMS))
        price = round(CITIES[city] * ROOMS[room] * rng.uniform(0.8, 1.3) / 10_000) * 10_000
        listings.append({"listing_id": f"L{i:02d}", "name": f"{WORDS[(i - 1) % 8]} {room.title()} {i}", "city": city,
                         "room_type": room, "price_vnd": price, "max_guests": {"room": 2, "studio": 3, "house": 6}[room]})

    bookings = []
    for i in range(1, 601):
        listing = rng.choice(listings)
        nights = rng.choices([1, 2, 3, 4, 5, 7, 10], [20, 30, 22, 12, 8, 6, 2])[0]
        bookings.append({
            "booking_id": f"B{i:04d}", "listing_id": listing["listing_id"], "guest_email": f"guest{rng.randint(1, 250):03d}@example.com",
            "check_in": (date(2026, 1, 1) + timedelta(days=rng.randrange(181))).isoformat(), "nights": nights,
            "guests": rng.randint(1, listing["max_guests"]),
            "status": rng.choices(["confirmed", "pending", "cancelled"], [75, 10, 15])[0],
            "amount_vnd": listing["price_vnd"] * nights})

    raw = [dict(b) for b in bookings]
    picks = rng.sample(range(600), 95)
    for i in picks[:60]:
        raw[i]["status"] = rng.choice([" Confirmed", "CONFIRMED", "confirmed "]) if raw[i]["status"] == "confirmed" else raw[i]["status"].upper()
    for i in picks[20:60]:
        raw[i]["amount_vnd"] = f"{raw[i]['amount_vnd']:,}"
    for i in picks[60:75]:
        raw[i]["nights"] = ""
    for i in picks[75:83]:
        raw[i]["check_in"] = "not given"
    raw += [dict(raw[i]) for i in rng.sample(range(600), 20)]
    rng.shuffle(raw)

    reviews = []
    for i, booking in enumerate(rng.sample([b for b in bookings if b["status"] == "confirmed"], 90), 1):
        name, country = rng.choice(GUESTS)
        reviews.append({"review_id": i, "booking_id": booking["booking_id"], "rating": rng.choices([1, 2, 3, 4, 5], [3, 6, 15, 36, 40])[0],
                        "guest": {"name": name, "country": country}, "tags": rng.sample(TAGS, rng.randint(0, 3))})

    log, clock = [], datetime(2026, 1, 5, 8, 0, 0)
    for _ in range(200):
        clock += timedelta(seconds=rng.randint(5, 400))
        level = rng.choices(["INFO", "WARNING", "ERROR"], [80, 13, 7])[0]
        text = {"INFO": "booking saved", "WARNING": "slow query", "ERROR": "payment timeout"}[level]
        log.append(f"{clock:%Y-%m-%d %H:%M:%S} {level} {text} booking=B{rng.randint(1, 600):04d}")
    return listings, bookings, raw, reviews, log


def write(folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    listings, bookings, raw, reviews, log = build()
    for name, rows in (("listings", listings), ("bookings", bookings), ("bookings_raw", raw)):
        with open(folder / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    (folder / "reviews.json").write_text(json.dumps(reviews, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (folder / "app.log").write_text("\n".join(log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    write(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent)
