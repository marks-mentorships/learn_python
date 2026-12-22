import time

import pytest
import requests

from checks.helpers import check, load


@pytest.fixture
def waits(monkeypatch):
    """Record the waits and skip them, so the check is fast."""
    seconds = []
    monkeypatch.setattr(time, "sleep", seconds.append)
    return seconds


def get(url, **options):
    return load("stage7", "retry_request").get_with_retry(url, **options)


def test_works_on_the_third_try(api, waits):
    check("the answer of /rate", get(f"{api.url}/rate"), {"usd_vnd": 25400})
    check("the number of requests", len(api.log), 3)


def test_the_requests_have_a_timeout(api, waits):
    get(f"{api.url}/health")
    check("the timeout of your request", api.timeouts, {10})


def test_each_wait_is_twice_as_long(api, waits):
    check("the answer of /rate", get(f"{api.url}/rate", pause=0.5), {"usd_vnd": 25400})
    check("the waits in seconds with pause=0.5", waits, [0.5, 1.0])


def test_gives_up_after_the_last_try(api, waits):
    try:
        get(f"{api.url}/rate", tries=2)
    except requests.HTTPError:
        check("the number of requests with tries=2", len(api.log), 2)
        return check("the waits with tries=2 (no wait after the last try)", waits, [1.0])
    pytest.fail("with tries=2 the server still fails, so requests.HTTPError must be raised")


def test_no_retry_for_404(api, waits):
    try:
        get(f"{api.url}/nothing-here")
    except requests.HTTPError:
        return check("the number of requests for a 404", len(api.log), 1)
    pytest.fail("status 404 must raise requests.HTTPError")
