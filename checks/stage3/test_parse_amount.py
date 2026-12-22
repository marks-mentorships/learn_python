import pytest

from checks.helpers import check, load


def test_commas_and_currency():
    parse_amount = load("stage3", "parse_amount").parse_amount
    check("parse_amount('1,250,000 VND')", parse_amount("1,250,000 VND"), 1_250_000)
    check("parse_amount(' 900000 ')", parse_amount(" 900000 "), 900_000)


def test_zero_is_a_value():
    check("parse_amount('0')", load("stage3", "parse_amount").parse_amount("0"), 0)


def test_missing_values_and_real_ones():
    parse_amount = load("stage3", "parse_amount").parse_amount
    for value in ("", "   ", None):
        if parse_amount(value) is not None:
            pytest.fail(f"parse_amount({value!r}) should be None, got {parse_amount(value)!r}")
    check("parse_amount('75 VND')", parse_amount("75 VND"), 75)
