import pytest
import requests

from checks.helpers import check, load


def test_total(api, monkeypatch):
    monkeypatch.setenv("PRACTICE_API_TOKEN", "demo-token")
    check("total_paid(...)", load("stage7", "send_token").total_paid(api.url), sum(row["price_vnd"] * 10 for row in api.listings))


def test_the_request_has_a_timeout(api, monkeypatch):
    monkeypatch.setenv("PRACTICE_API_TOKEN", "demo-token")
    load("stage7", "send_token").total_paid(api.url)
    check("the timeout of your request", api.timeouts, {10})


def test_the_token_comes_from_the_environment(api, monkeypatch):
    api.token = "another-token"
    monkeypatch.setenv("PRACTICE_API_TOKEN", "another-token")
    try:
        total = load("stage7", "send_token").total_paid(api.url)
    except requests.HTTPError:
        pytest.fail("the server refused your token: read it from PRACTICE_API_TOKEN, do not write it in the file")
    check("total_paid with another token", total, sum(row["price_vnd"] * 10 for row in api.listings))


def test_a_wrong_token_raises(api, monkeypatch):
    monkeypatch.setenv("PRACTICE_API_TOKEN", "wrong")
    try:
        load("stage7", "send_token").total_paid(api.url)
    except requests.HTTPError:
        return
    pytest.fail("status 401 must raise requests.HTTPError: call response.raise_for_status()")


def test_no_token(api, monkeypatch):
    monkeypatch.delenv("PRACTICE_API_TOKEN", raising=False)
    try:
        load("stage7", "send_token").total_paid(api.url)
    except RuntimeError as error:
        return check("the error text", str(error), "PRACTICE_API_TOKEN is not set")
    except KeyError:
        pytest.fail('without the variable, raise RuntimeError("PRACTICE_API_TOKEN is not set"), not KeyError')
    pytest.fail('without the variable, raise RuntimeError("PRACTICE_API_TOKEN is not set")')
