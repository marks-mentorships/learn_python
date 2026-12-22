import pytest
import requests

from checks.helpers import check, load
from tools.stub_api import Handler


def test_all_rows(api):
    rows = load("stage7", "all_pages").all_bookings(api.url)
    check("the number of rows", None if rows is None else len(rows), 600)
    check("the number of different booking ids", len({row["booking_id"] for row in rows}), 600)


def test_a_hundred_rows_per_page(api):
    load("stage7", "all_pages").all_bookings(api.url)
    check("the number of requests", len(api.log), 6)


def test_the_requests_have_a_timeout(api):
    load("stage7", "all_pages").all_bookings(api.url, month="2026-03")
    check("the timeout of your requests", api.timeouts, {10})


def test_one_month(api):
    rows = load("stage7", "all_pages").all_bookings(api.url, month="2026-03")
    check("the number of rows for 2026-03", None if rows is None else len(rows), 99)


def test_month_without_bookings(api):
    check("all_bookings for 2027-01", load("stage7", "all_pages").all_bookings(api.url, month="2027-01"), [])


def test_errors_are_raised(api, monkeypatch):
    monkeypatch.setattr(Handler, "answer", lambda self, path, query: (500, {"error": "database is down"}))
    try:
        load("stage7", "all_pages").all_bookings(api.url)
    except requests.HTTPError:
        return
    pytest.fail("status 500 must raise requests.HTTPError: call response.raise_for_status()")
