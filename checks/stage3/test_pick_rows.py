from checks.helpers import check, load

ROWS = [
    {"booking_id": "B9", "city": "Sa Pa", "status": "confirmed", "amount_vnd": 70},
    {"booking_id": "B2", "city": "Hanoi", "status": "pending", "amount_vnd": 50},
    {"booking_id": "B5", "city": "Sa Pa", "status": "cancelled", "amount_vnd": 20},
    {"booking_id": "B1", "city": "Da Nang", "status": "confirmed", "amount_vnd": 90},
]


def test_confirmed_ids():
    check("confirmed_ids(rows)", load("stage3", "pick_rows").confirmed_ids(ROWS), ["B9", "B1"])


def test_amount_by_id():
    check("amount_by_id(rows)", load("stage3", "pick_rows").amount_by_id(ROWS), {"B9": 70, "B2": 50, "B5": 20, "B1": 90})


def test_cities():
    check("cities(rows)", load("stage3", "pick_rows").cities(ROWS), ["Da Nang", "Hanoi", "Sa Pa"])


def test_no_rows():
    module = load("stage3", "pick_rows")
    check("results for an empty list", (module.confirmed_ids([]), module.amount_by_id([]), module.cities([])), ([], {}, []))
