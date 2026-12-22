"""Exercise: Try again, but not for ever

A busy server answers 503 for a moment and works again soon after.
Finish get_with_retry(url, tries=4, pause=1.0). It returns the JSON answer.

    - status 500 or higher: wait, then try again. Wait pause seconds after the first
      failure, 2 * pause after the second, 4 * pause after the third.
    - after the last try: do not wait. Raise the error with raise_for_status().
    - status 400 to 499: raise the error at once. Trying again would not help.

Use a timeout of 10 seconds. time.sleep(seconds) waits.

/rate fails twice each time the practice API starts, then works. Restart the API to
see it fail again.

Run it:   python exercises/stage7/retry_request.py
Check it: press v in the course window.
"""

import time

import requests


def get_with_retry(url, tries=4, pause=1.0):
    """Return the JSON answer of url. Try up to `tries` times when the server fails."""
    # TODO


if __name__ == "__main__":
    print(get_with_retry("http://127.0.0.1:8642/rate"))
