## Hint 1

Decide first which answers end the loop: every status below 500, and the last try. Everything else waits and goes round again.

## Hint 2

`for attempt in range(tries):` counts 0, 1, 2. The wait is `pause * 2 ** attempt`. The last attempt has the number `tries - 1`.

## Hint 3

In the loop: send the request, then `if response.status_code < 500 or attempt == tries - 1: break`, then `time.sleep(pause * 2**attempt)`. After the loop: `response.raise_for_status()` and `return response.json()`.
