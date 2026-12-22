import pytest
import requests

from checks.helpers import check, load
from tools.stub_api import Handler


def test_a_listing(api):
    listing = load("stage7", "get_listing").get_listing(api.url, "L02")
    check("the city of L02", (listing or {}).get("city"), "Hoi An")
    check("the whole listing L02", listing, api.listings[1])


def test_a_listing_that_does_not_exist(api):
    get_listing = load("stage7", "get_listing").get_listing
    try:
        result = get_listing(api.url, "L99")
    except requests.HTTPError:
        pytest.fail("get_listing should return None for status 404, not raise an error")
    check("get_listing for L99", result, None)
    check("the number of requests sent", len(api.log), 1)


def test_other_errors_are_raised(api, monkeypatch):
    monkeypatch.setattr(Handler, "answer", lambda self, path, query: (500, {"error": "database is down"}))
    try:
        load("stage7", "get_listing").get_listing(api.url, "L01")
    except requests.HTTPError:
        return
    pytest.fail("status 500 must raise requests.HTTPError: call response.raise_for_status()")


def test_the_request_has_a_timeout(api, monkeypatch):
    seen, real = [], requests.Session.request

    def spy(self, method, url, **options):
        seen.append(options.get("timeout"))
        return real(self, method, url, **options)

    monkeypatch.setattr(requests.Session, "request", spy)
    load("stage7", "get_listing").get_listing(api.url, "L01")
    check("the timeout of your request", seen, [10])
