# Pages and retries

The practice API runs on your own computer. Open a third tab, run `cd ~/learn_python`, `source .venv/bin/activate` and `python tools/stub_api.py`, and leave it running. The checks start their own copy.

## Lists come in pages

A long list does not arrive in one answer. The server sends one **page** at a time.

```python
import requests

url = "http://127.0.0.1:8642/bookings"
first = requests.get(url, timeout=10).json()
print(first["total"], len(first["bookings"]), first["next_page"])
```

```text
600 50 2
```

There are 600 bookings, this answer holds 50, and page 2 comes next. A script that reads only page 1 runs without an error, and its totals are wrong.

## The loop

You do not know in advance how many pages there are. A **`while` loop** repeats as long as its condition is true.

```python
import requests

url = "http://127.0.0.1:8642/bookings"
page, rows = 1, []
while page is not None:
    params = {"page": page, "per_page": 50, "month": "2026-03"}
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    answer = response.json()
    rows.extend(answer["bookings"])
    print(page, len(answer["bookings"]), answer["next_page"])
    page = answer["next_page"]
print(len(rows), answer["total"])
```

```text
1 50 2
2 49 None
99 99
```

- `page, rows = 1, []` sets two variables in one line.
- `rows.extend(...)` adds every item of a list to `rows`. `append` would add the whole list as one item.
- On the last page, `next_page` is `null` in JSON, which is `None` in Python. The condition becomes false and the loop ends.

If you forget to change `page`, the condition stays true and the loop never ends. Press **Ctrl + C** to stop it.

## Check the end

The last line above compares two numbers: the rows you collected and `total`. `99 99` means nothing is missing.

## Some errors pass

A **503**, or a lost connection, may work a second later. A **404** or **401** gives the same answer every time, so trying again only wastes time.

Real APIs have one 4xx that you may retry: **429**, "too many requests". Wait, then ask again. The practice API never sends it, so the exercise leaves it out.

`/rate` fails twice each time the practice API starts, then works. Stop the server with **Ctrl + C**, start it again, and ask three times:

```python
import requests

for attempt in range(3):
    response = requests.get("http://127.0.0.1:8642/rate", timeout=10)
    print(response.status_code, response.json())
```

```text
503 {'error': 'try again'}
503 {'error': 'try again'}
200 {'usd_vnd': 25400}
```

This script asks again at once. A real script waits between tries. In the exercise you retry on status 500 and higher, not on a lost connection.

## Wait longer each time

`time.sleep(seconds)` pauses the script. A busy server needs time to recover, so each wait is twice as long as the one before. This is called **exponential backoff**. `2 ** attempt` means 2 to the power of `attempt`:

```python
pause = 1
print([pause * 2 ** attempt for attempt in range(4)])
```

```text
[1, 2, 4, 8]
```

![A timeline of requests to /rate: 503, wait 1 second, 503, wait 2 seconds, 200. Below, a request answered with 404 and no retry.](../../images/stage7/pages_and_retries/01_backoff_timeline.png)

## Give up in the end

Set a highest number of tries. After the last one, do not wait again. Call `response.raise_for_status()`, so that the script stops and somebody sees the problem. A loop that retries for ever hides it.

## Common mistakes

- **Reading only page 1.** Compare your row count with `total`.
- **Not moving to the next page.** The `while` loop then never ends.
- **Retrying a 404 or 401.** The answer will not change.
- **No limit on tries.** The script can run for ever.
- **Testing `/rate` again without a restart.** After two failures it keeps working until you restart the server.

Press `n` and do the exercise.
