from checks.helpers import check, load, load_with

OTHER = [
    {"booking_id": "B0010", "status": "pending", "amount_vnd": 100},
    {"booking_id": "B0011", "status": "confirmed", "amount_vnd": 20},
    {"booking_id": "B0012", "status": "pending", "amount_vnd": 3},
]


def test_revenue():
    check("revenue", load("stage2", "loop_totals").revenue, 3_750_000)


def test_count_by_status():
    check("count_by_status", load("stage2", "loop_totals").count_by_status, {"confirmed": 2, "cancelled": 1, "pending": 1})


def test_other_bookings():
    values = load_with("stage2", "loop_totals", bookings=OTHER)
    check("revenue for the second list", values["revenue"], 20)
    check("count_by_status for the second list", values["count_by_status"], {"pending": 2, "confirmed": 1})


def test_empty_list():
    values = load_with("stage2", "loop_totals", bookings=[])
    check("results for an empty list", (values["revenue"], values["count_by_status"]), (0, {}))
