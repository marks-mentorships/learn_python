from checks.helpers import check, load_with

INPUTS = {"price_per_night": 850_000, "nights": 17, "cleaning_fee": 150_000}
OTHER = {"price_per_night": 500_000, "nights": 7, "cleaning_fee": 90_009}


def results(inputs):
    return load_with("stage1", "booking_total", **inputs)


def test_total():
    check("total", results(INPUTS)["total"], 14_600_000)


def test_deposit():
    check("deposit", results(INPUTS)["deposit"], 4_380_000)


def test_weeks_and_nights():
    values = results(INPUTS)
    check("full_weeks", values["full_weeks"], 2)
    check("extra_nights", values["extra_nights"], 3)


def test_other_inputs():
    values = results(OTHER)
    got = tuple(values[name] for name in ("total", "deposit", "full_weeks", "extra_nights"))
    check("(total, deposit, full_weeks, extra_nights) for 7 nights at 500000 plus 90009", got, (3_590_009, 1_077_003, 1, 0))
