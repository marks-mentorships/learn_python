import pytest

from refunds import refund


def test_full_refund_from_14_days():
    assert refund(1_000_000, 14) == 1_000_000


def test_half_refund_from_7_to_13_days():
    assert refund(1_000_000, 13) == 500_000
    assert refund(1_000_000, 7) == 500_000


def test_no_refund_below_7_days():
    assert refund(1_000_000, 6) == 0


def test_negative_days():
    with pytest.raises(ValueError):
        refund(1_000_000, -1)
