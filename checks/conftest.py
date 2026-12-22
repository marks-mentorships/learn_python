"""Fixtures for every check: time limit, dropped output, and the local practice API."""

import contextlib
import io
import signal
import threading

import pytest

from checks.helpers import SECONDS
from tools.stub_api import make_server


@pytest.fixture(autouse=True)
def time_limit():
    def stop(signum, frame):
        pytest.fail(f"your code ran for more than {SECONDS} seconds: look for a loop that never ends")

    old = signal.signal(signal.SIGALRM, stop)
    signal.setitimer(signal.ITIMER_REAL, SECONDS, 1)  # fires again each second, in case a bare `except:` eats it
    yield
    signal.setitimer(signal.ITIMER_REAL, 0)
    signal.signal(signal.SIGALRM, old)


@pytest.hookimpl(wrapper=True)
def pytest_runtest_call(item):
    # A capsys fixture is no use here: pytest prints what it holds just before it prints PASSED or FAILED.
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return (yield)


@pytest.fixture
def api(monkeypatch):
    """The practice API on a free port. `api.url` is its address, `api.log` the requests it received."""
    monkeypatch.setenv("NO_PROXY", "127.0.0.1")
    server = make_server(port=0)
    threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True).start()
    yield server
    server.shutdown()
    server.server_close()
