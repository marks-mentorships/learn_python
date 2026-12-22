from checks.helpers import check, load


def test_short_stay():
    check("stay_cost(850000, 3)", load("stage3", "stay_cost").stay_cost(850_000, 3), 2_700_000)


def test_discount_starts_at_seven_nights():
    stay_cost = load("stage3", "stay_cost").stay_cost
    check("stay_cost(500000, 6)", stay_cost(500_000, 6), 3_150_000)
    check("stay_cost(500000, 7)", stay_cost(500_000, 7), 3_300_000)


def test_other_cleaning_fee():
    stay_cost = load("stage3", "stay_cost").stay_cost
    check("stay_cost(500000, 10, cleaning_fee=0)", stay_cost(500_000, 10, cleaning_fee=0), 4_500_000)
