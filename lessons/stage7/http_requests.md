# Requests and answers

The practice API runs on your own computer. Open a third tab (**Mac:** **Cmd + T**, **WSL:** **Ctrl + Shift + D**), run these three lines, and leave it running. The checks start their own copy.

```bash
cd ~/learn_python
source .venv/bin/activate
python tools/stub_api.py
```

```text
Practice API running at http://127.0.0.1:8642 (press Ctrl + C to stop)
```

Run your own scripts in your second tab.

## What an API is

An **API** here is a program that answers requests over **HTTP**, the protocol of the web. You send a method and a URL. `GET` is the method that asks for data. You get back a **status code** (a number that says how it went) and a **body**, usually **JSON**.

A URL has parts. Take `http://127.0.0.1:8642/bookings?page=2`:

| Part | Name | Meaning |
|---|---|---|
| `http://` | protocol | how to talk |
| `127.0.0.1` | host | which computer. This one means "my own" |
| `8642` | port | which program on that computer |
| `/bookings` | path | what you ask for |
| `?page=2` | parameters | details of the question |

![A script sends GET /listings/L01 to the server and gets 200 with a small JSON body. It sends GET /listings/L99 and gets 404 with an error.](../../images/stage7/http_requests/01_request_and_answer.png)

## Look at one first

`curl` sends a request from the terminal. `-i` also prints the status line and the headers.

```bash
curl -i http://127.0.0.1:8642/listings/L01
```

```text
HTTP/1.0 200 OK
Server: BaseHTTP/0.6 Python/3.13.15
Date: Tue, 22 Dec 2026 13:14:00 GMT
Content-Type: application/json
Content-Length: 124

{"listing_id": "L01", "name": "Lotus House 1", "city": "Hanoi", "room_type": "house", "price_vnd": 1220000, "max_guests": 6}
```

The first line holds the status code, `200`. The lines after it are **headers**: facts about the answer. After the empty line comes the body. Your date will differ.

## The same in Python

The `requests` library sends the request. This script asks three questions:

```python
import requests

url = "http://127.0.0.1:8642"
response = requests.get(f"{url}/listings/L01", timeout=10)
print(response.status_code, response.json()["city"])
response = requests.get(f"{url}/listings/L99", timeout=10)
print(response.status_code, response.json())
response = requests.get(f"{url}/bookings", params={"month": "2026-03", "per_page": 2}, timeout=10)
print(response.url)
print(response.json()["total"], len(response.json()["bookings"]))
```

```text
200 Hanoi
404 {'error': 'no listing L99'}
http://127.0.0.1:8642/bookings?month=2026-03&per_page=2
99 2
```

- `response.status_code` is the number.
- `response.json()` turns the JSON body into dictionaries and lists.
- `params={...}` builds the part after `?`. Do not glue it into the URL yourself: `requests` also handles spaces and characters like `&` for you.
- `response.url` shows the URL that was sent.

The last line says: 99 bookings match March, and this answer holds 2 of them.

## Status codes

| Code | Meaning |
|---|---|
| 2xx, such as 200 | it worked |
| 4xx, such as 401 or 404 | your request is wrong: 401 is a missing or wrong token, 404 is "not found" |
| 5xx, such as 503 | the server has a problem: 503 means it cannot answer right now |

`requests` does **not** stop on a 4xx or 5xx. The error body arrives like data. `response.raise_for_status()` turns 4xx and 5xx into an `HTTPError`:

```python
import requests

response = requests.get("http://127.0.0.1:8642/listings/L99", timeout=10)
response.raise_for_status()
```

The last line of the traceback:

```text
requests.exceptions.HTTPError: 404 Client Error: Not Found for url: http://127.0.0.1:8642/listings/L99
```

When one code is normal for you, check for it first with `if`, and let `raise_for_status()` handle the rest.

## Always set a timeout

Without `timeout`, `requests` can wait for ever, and your script hangs with no message. `timeout=10` means: give up after 10 seconds of waiting, either to connect or for the server to send something. It is not a limit on the whole download.

## Tokens

Many APIs want to know who you are. You prove it with a **token**, a secret text, sent in a header.

Do not write a token in your code. Code goes into git, and then everyone who reads the repo has the token. Keep it in an **environment variable**: a named value that your terminal hands to the programs it starts. Set it in the same tab where you run the script, not in the server's tab:

```bash
export PRACTICE_API_TOKEN=demo-token
```

`demo-token` is a practice value. In Python, `os.environ` holds the environment variables:

```python
import os

import requests

token = os.environ["PRACTICE_API_TOKEN"]
response = requests.get("http://127.0.0.1:8642/payouts", headers={"Authorization": f"Bearer {token}"}, timeout=10)
print(response.status_code, response.json()["payouts"][0])
```

```text
200 {'listing_id': 'L01', 'paid_vnd': 12200000}
```

If the variable is not set, `os.environ["PRACTICE_API_TOKEN"]` stops the script:

```text
KeyError: 'PRACTICE_API_TOKEN'
```

`os.environ.get("PRACTICE_API_TOKEN")` gives `None` instead, so you can raise your own, clearer error.

## Common mistakes

- **The server is not running.** The error ends in `requests.exceptions.ConnectionError` and says `Failed to establish a new connection`. Start `python tools/stub_api.py` in the third tab.
- **No `timeout`.** The script can hang.
- **Reading the body before the status.** An error body has other keys, so you get a `KeyError` far from the real problem.
- **`export` in the wrong tab.** Each tab has its own variables, and a new tab does not have them.
- **A token in the file.** Read it from the environment.

Press `n` and do the exercise.
