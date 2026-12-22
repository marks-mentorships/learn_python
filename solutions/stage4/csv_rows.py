import csv


def read_bookings(path):
    """Return the bookings in a CSV file as a list of dictionaries."""
    with open(path, newline="", encoding="utf-8") as f:
        return [
            {
                "booking_id": row["booking_id"],
                "check_in": row["check_in"],
                "nights": int(row["nights"]),
                "amount_vnd": int(row["amount_vnd"]),
            }
            for row in csv.DictReader(f)
        ]
