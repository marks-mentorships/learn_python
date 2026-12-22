from checks.helpers import check, load


def test_hanoi():
    check("city_revenue('Hanoi')", load("stage6", "query_csv").city_revenue("Hanoi"), 274_400_000)


def test_sa_pa():
    check("city_revenue('Sa Pa')", load("stage6", "query_csv").city_revenue("Sa Pa"), 221_680_000)


def test_a_name_with_a_quote():
    check('city_revenue("O\'Hara")', load("stage6", "query_csv").city_revenue("O'Hara"), 0)
