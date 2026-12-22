from checks.helpers import check, load_with


def results(raw_city):
    values = load_with("stage1", "clean_city", raw_city=raw_city)
    return values["city"], values["code"], values["is_hanoi"]


def test_the_typo():
    check("(city, code, is_hanoi) for '  HANIO '", results("  HANIO "), ("Hanoi", "HAN", True))
    check("(city, code, is_hanoi) for 'hanio '", results("hanio "), ("Hanoi", "HAN", True))


def test_a_clean_name_stays_the_same():
    check("(city, code, is_hanoi) for 'Hanoi'", results("Hanoi"), ("Hanoi", "HAN", True))


def test_another_city():
    check("(city, code, is_hanoi) for 'da nang  '", results("da nang  "), ("Da Nang", "DA ", False))
