"""The code to test in the test_refunds exercise. Read it, but do not change it."""


def refund(amount_vnd, days_before):
    """Return the refund in VND when a guest cancels days_before days before check-in.

    14 days or more: everything. 7 to 13 days: half. Less than 7 days: nothing.
    A negative number of days raises ValueError.
    """
    if days_before < 0:
        raise ValueError("days_before cannot be negative")
    if days_before >= 14:
        return amount_vnd
    if days_before >= 7:
        return amount_vnd // 2
    return 0
