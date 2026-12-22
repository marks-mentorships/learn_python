import time

import requests


def get_with_retry(url, tries=4, pause=1.0):
    """Return the JSON answer of url. Try up to `tries` times when the server fails."""
    for attempt in range(tries):
        response = requests.get(url, timeout=10)
        if response.status_code < 500 or attempt == tries - 1:
            break
        time.sleep(pause * 2**attempt)
    response.raise_for_status()
    return response.json()
