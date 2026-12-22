from checks.helpers import check, load_with

FIRST = {"booking_id": "B0001", "city": "Hoi An", "nights": 3, "amount_text": "2550000", "city_total": 20_000_000}
OTHER = {"booking_id": "B0044", "city": "Hue", "nights": 2, "amount_text": "1000000", "city_total": 8_000_000}


def test_amount_is_a_number():
    check("amount", load_with("stage1", "booking_label", **FIRST)["amount"], 2_550_000)


def test_label():
    check("label", load_with("stage1", "booking_label", **FIRST)["label"],
          "B0001 | Hoi An | 3 nights | 2,550,000 VND | 12.8% of city")


def test_label_for_another_booking():
    check("label", load_with("stage1", "booking_label", **OTHER)["label"],
          "B0044 | Hue | 2 nights | 1,000,000 VND | 12.5% of city")
