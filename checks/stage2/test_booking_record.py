from checks.helpers import check, load_with

PLAIN = {"booking_id": "B0001", "nights": 3, "price_vnd": 850_000, "status": "pending"}
WITH_NOTE = {"booking_id": "B0044", "nights": 2, "price_vnd": 500_000, "status": "pending", "note": "late arrival"}


def test_amount_and_status():
    booking = load_with("stage2", "booking_record", booking=PLAIN)["booking"]
    check("booking", booking, {**PLAIN, "amount_vnd": 2_550_000, "status": "confirmed"})


def test_missing_note():
    check("note for a booking without one", load_with("stage2", "booking_record", booking=PLAIN)["note"], "none")


def test_another_booking():
    values = load_with("stage2", "booking_record", booking=WITH_NOTE)
    check("amount_vnd of B0044", values["booking"].get("amount_vnd"), 1_000_000)
    check("note of B0044", values["note"], "late arrival")
