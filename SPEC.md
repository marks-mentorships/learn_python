# Learn Python for data: course design

This file is the design record of the course and the work order for its builders. It lists every item in curriculum order. The code blocks in it are complete files. Each one was run on the pinned versions: every solution passes its check, every untouched scaffold fails it, and every printed output was copied from a real run.

| | |
|---|---|
| Repo | `learn_python` |
| Command | `python-learn` |
| Learner | A beginner who knows the terminal, git and basic SQL, and wants a job as data analyst, analytics engineer or data engineer |
| Outcome | The learner can write a tested script that fetches data from an API, cleans it and loads it into a database, and can run it again safely |
| Size | 9 stages, 21 lessons, 37 exercises |
| Checks | pytest, on the learner's computer, without internet |

| Stage | Lessons | Exercises |
|---|---|---|
| 0 — Setup | 2 | 3 |
| 1 — Values and text | 2 | 3 |
| 2 — Collections and loops | 2 | 4 |
| 3 — Functions and modules | 3 | 5 |
| 4 — Files and errors | 2 | 5 |
| 5 — pandas | 3 | 5 |
| 6 — DuckDB from Python | 2 | 4 |
| 7 — HTTP APIs | 2 | 4 |
| 8 — A tested script | 3 | 4 |

Left out on purpose: classes, decorators, async, type hints, notebooks, plotting, and publishing packages. None of them is needed for the outcome above.

## Versions and prerequisites

Checked on 22 December 2026 on macOS (Apple silicon). Not run on WSL.

| Tool | Version | How it is fixed |
|---|---|---|
| Python | 3.13 | `.python-version` holds `3.13`; `requires-python = ">=3.13,<3.14"`. uv downloads it when it is missing |
| pandas | 3.1.2 | `==` in `pyproject.toml` |
| duckdb | 2.0.1 | `==` in `pyproject.toml` |
| requests | 2.34.2 | `==` in `pyproject.toml` |
| pytest | 9.2.0 | `==` in `pyproject.toml` |
| uv | tested with 0.13.6 | the learner's own install. `uv self update` brings an older standalone install up to date |

`requires:` in `curriculum.yaml` uses the keys of `learn_engine`'s `doctor` command: Python 3.13, uv, no Docker, and port 8642 for the practice API. `doctor` reports that port as taken while the learner's own practice API is running. That is expected.

The internet is needed twice: for the installation, and in exercise 8.4, where the learner runs `uv add`. No check uses it.

`pyproject.toml`:

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "python-learn"
version = "0.1.0"
description = "Learn Python for data: an interactive terminal course."
readme = "README.md"
requires-python = ">=3.13,<3.14"
dependencies = [
    "learn-engine @ git+https://github.com/marks-mentorships/learn_engine@v0.1.2",
    "pandas==3.1.2",
    "duckdb==2.0.1",
    "requests==2.34.2",
    "pytest==9.2.0",
]

[project.scripts]
python-learn = "cli.main:app"

[tool.setuptools.packages.find]
where = ["."]
include = ["cli*"]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]
```

Commit `uv.lock`: `uv sync` installs from it. The other files at the root (`cli/main.py`, `build_lessons.py`, `tests/test_engine_smoke.py`, `.github/`, `LICENSE`, `GLOSSARY.md`) come from the template in `learn_engine`. `cli/main.py` needs no settings beyond the name.

## Files

| Path | What it holds |
|---|---|
| `data/` | The generator and its committed output |
| `tools/stub_api.py` | The practice API |
| `lessons/stageN/<id>.md`, `.html` | Lesson pages |
| `exercises/stageN/<id>.py` | The learner's file, with the task in its docstring |
| `originals/stageN/<id>.py` | The same bytes, for the reset key |
| `exercises/stage3/price_tools.py`, `exercises/stage8/refunds.py` | Two given files that exercises import. They have no original; `given:` in `curriculum.yaml` names them, so that lint knows they are used |
| `solutions/stageN/<id>.py` | Reference solutions, used by the course tests |
| `checks/stageN/test_<id>.py` | The check that `v` runs |
| `checks/helpers.py`, `checks/conftest.py` | Shared by all checks |
| `hints/stageN/<id>.md` | `## Hint 1`, `## Hint 2`, `## Hint 3` |
| `quiz/stageN.yaml` | 8 questions on the topics listed at the start of each stage below |
| `images/stageN/<id>/` | One drawing per lesson |
| `workspace/` | Files that the learner's scripts write. Ignored by git |

`.gitignore`: `.venv/`, `__pycache__/`, `*.egg-info/`, `.pytest_cache/`, `build/`, `.DS_Store`, `progress.txt`, `curriculum.html`, `certificate.html`, `workspace/`, `drawings/node_modules`.

## Verifier design

The course needs **one verifier class, `LocalVerifier`, and it is built into the engine**. There is no `verifier/` folder. `LocalVerifier` checks the syntax of the exercise file and runs the item's `test:` file with pytest.

Every exercise is a `.py` file for that reason, also `uv_project`, where most of the work happens in the terminal. Its check reads the project files that the learner made.

Three rules hold for every check:

1. **Other inputs.** Functions are called with values that the exercise text does not show. In Stages 1 and 2, where learners cannot write functions yet, `load_with` runs the file again with other values in its input lines.
2. **Behaviour, not style.** Any correct solution passes. The two exceptions are stated in the task: 0.4 needs a multiplication, and 3.8 needs the import.
3. **Plain messages.** A failed check says what was expected and what came, or what to do.

## Data

Everything is about a small homestay booking app in Vietnam. Amounts are whole numbers in VND.

| File | Rows | Columns |
|---|---|---|
| `data/listings.csv` | 24 | `listing_id` (L01 to L24), `name`, `city` (Hanoi, Hoi An, Da Nang, Hue: 5 each; Sa Pa: 4), `room_type` (room, studio, house), `price_vnd`, `max_guests` |
| `data/bookings.csv` | 600 | `booking_id` (B0001 to B0600), `listing_id`, `guest_email`, `check_in` (2026-01-02 to 2026-06-30), `nights`, `guests`, `status` (453 confirmed, 61 pending, 86 cancelled), `amount_vnd` (price times nights) |
| `data/bookings_raw.csv` | 620 | The same bookings and columns, shuffled and damaged: 20 repeated rows, 60 statuses with capitals or spaces, 40 amounts with commas, 15 without nights, 8 with `not given` as the date (counts before the 20 repeats) |
| `data/reviews.json` | 90 | A list of objects: `review_id`, `booking_id`, `rating`, `guest` (`name`, `country`), `tags` (0 to 3 texts) |
| `data/app.log` | 200 lines | Date, time, level (171 INFO, 21 WARNING, 8 ERROR), text, `booking=B....` |

The generator uses only the standard library and one seed. Python 3.11, 3.13 and 3.14 wrote the same bytes.

## Library behaviour that the content relies on

Each line was run on the pinned versions. Older articles and AI answers often say something else.

**pandas 3.1**
- Text columns have the type `str`, not `object`. Dates from `read_csv` are `datetime64[us]`.
- A chained assignment, `df[rows]["column"] = value`, never changes `df`. pandas prints a `ChainedAssignmentError` warning. It is a warning, not an exception.
- A column with one text value among numbers becomes `str`, so `.str.replace` works on it.

**DuckDB 2.0**
- `duckdb.sql(...)` returns a relation. It has `.fetchall()`, `.df()` and `.columns`, but **no `.fetchone()`** (`AttributeError`).
- After `con.execute(...).fetchone()` the connection still holds an unfinished result. The next `con.sql(...)` or `con.register(...)` on it raises `ResourceInUseException`. Every page and solution uses `.fetchall()` or `.df()`.
- `SUM` of whole numbers is a HUGEINT, which `.df()` turns into `float64`. `::BIGINT` keeps `int64`.
- Named parameters (`$name`) work in `duckdb.sql(..., params={...})`, in `read_csv($path)`, in `CREATE TABLE ... AS`, and in both places of `COPY (...) TO $out`. They do not work in `CREATE VIEW`.
- A second program that opens a database file in use gets `IOException: Could not set lock on file`. In the same program, opening it with `read_only=True` while a writing connection is open raises `ConnectionException`. The checks report this as "the database is still open". A connection in a local variable that is never closed passes, because Python closes it when the function ends.
- Leaving `with duckdb.connect(...)` before `commit()` drops the open transaction.

**uv 0.13**
- `uv init NAME` makes a package with a `src/` folder and no `main.py`. `uv init --no-package NAME` makes `main.py`.
- `uv init` inside another project adds the new one to the outer `pyproject.toml` as a workspace member. In the course folder this would change the course. Exercise 8.4 therefore works in the home folder.
- With the course environment active, uv commands in another project print a `VIRTUAL_ENV=... does not match` warning. Exercise 8.4 starts with `deactivate`.
- Default `uv init` can write the author's name and email from git into `pyproject.toml`. `--no-package` does not. Never paste such output into a lesson.

**pytest 9.2**
- The engine runs pytest with `--capture=no` and reads the printed text. A learner's `print` can then hide or fake a result. `checks/conftest.py` prevents this; see below.
- The `capsys` fixture prints what it holds just before pytest prints `PASSED` or `FAILED`, so it does not prevent this.

## How to read an item

- **Lessons** list the sections in order, one drawing, and one worked example. Turn each section into a short `##` section with its own code and real output. The common mistakes go under `## Common mistakes`.
- **Exercises** give four files and three hints. The scaffold is the task statement as the learner reads it. Copy the code as it is. The hints go to `hints/stageN/<id>.md`.
- If you change a check, a solution or the data, run `uv run pytest -q tests` again and correct every number that depends on it.

## Shared files

The integrator builds these before any stage. Every stage uses them. They are complete: copy them as they are.

### Data generator

`data/generate.py` writes every data file from one seed. Its output is committed, so a learner never has to run it. A course test runs it into a temp folder and compares the bytes with the committed files.

**File** `data/generate.py`:

```python
"""Write the course data files. Same seed, same bytes: python data/generate.py [folder]"""

import csv
import json
import random
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

CITIES = {"Hanoi": 650_000, "Hoi An": 800_000, "Da Nang": 750_000, "Hue": 500_000, "Sa Pa": 700_000}
ROOMS = {"room": 1.0, "studio": 1.4, "house": 2.2}
WORDS = ["Lotus", "Bamboo", "Lantern", "River", "Jasmine", "Old Quarter", "Rice Field", "Sunrise"]
GUESTS = [("Nguyễn Hà", "Vietnam"), ("Trần Minh", "Vietnam"), ("Lê Thảo", "Vietnam"), ("Emma Clark", "Australia"),
          ("Lucas Martin", "France"), ("Yuki Sato", "Japan"), ("Mina Kim", "South Korea"), ("Noah Weber", "Germany")]
TAGS = ["clean", "quiet", "central", "good breakfast", "slow wifi", "friendly host"]


def build(seed=42):
    rng = random.Random(seed)
    listings = []
    for i in range(1, 25):
        city = list(CITIES)[(i - 1) % 5]
        room = rng.choice(list(ROOMS))
        price = round(CITIES[city] * ROOMS[room] * rng.uniform(0.8, 1.3) / 10_000) * 10_000
        listings.append({"listing_id": f"L{i:02d}", "name": f"{WORDS[(i - 1) % 8]} {room.title()} {i}", "city": city,
                         "room_type": room, "price_vnd": price, "max_guests": {"room": 2, "studio": 3, "house": 6}[room]})

    bookings = []
    for i in range(1, 601):
        listing = rng.choice(listings)
        nights = rng.choices([1, 2, 3, 4, 5, 7, 10], [20, 30, 22, 12, 8, 6, 2])[0]
        bookings.append({
            "booking_id": f"B{i:04d}", "listing_id": listing["listing_id"], "guest_email": f"guest{rng.randint(1, 250):03d}@example.com",
            "check_in": (date(2026, 1, 1) + timedelta(days=rng.randrange(181))).isoformat(), "nights": nights,
            "guests": rng.randint(1, listing["max_guests"]),
            "status": rng.choices(["confirmed", "pending", "cancelled"], [75, 10, 15])[0],
            "amount_vnd": listing["price_vnd"] * nights})

    raw = [dict(b) for b in bookings]
    picks = rng.sample(range(600), 95)
    for i in picks[:60]:
        raw[i]["status"] = rng.choice([" Confirmed", "CONFIRMED", "confirmed "]) if raw[i]["status"] == "confirmed" else raw[i]["status"].upper()
    for i in picks[20:60]:
        raw[i]["amount_vnd"] = f"{raw[i]['amount_vnd']:,}"
    for i in picks[60:75]:
        raw[i]["nights"] = ""
    for i in picks[75:83]:
        raw[i]["check_in"] = "not given"
    raw += [dict(raw[i]) for i in rng.sample(range(600), 20)]
    rng.shuffle(raw)

    reviews = []
    for i, booking in enumerate(rng.sample([b for b in bookings if b["status"] == "confirmed"], 90), 1):
        name, country = rng.choice(GUESTS)
        reviews.append({"review_id": i, "booking_id": booking["booking_id"], "rating": rng.choices([1, 2, 3, 4, 5], [3, 6, 15, 36, 40])[0],
                        "guest": {"name": name, "country": country}, "tags": rng.sample(TAGS, rng.randint(0, 3))})

    log, clock = [], datetime(2026, 1, 5, 8, 0, 0)
    for _ in range(200):
        clock += timedelta(seconds=rng.randint(5, 400))
        level = rng.choices(["INFO", "WARNING", "ERROR"], [80, 13, 7])[0]
        text = {"INFO": "booking saved", "WARNING": "slow query", "ERROR": "payment timeout"}[level]
        log.append(f"{clock:%Y-%m-%d %H:%M:%S} {level} {text} booking=B{rng.randint(1, 600):04d}")
    return listings, bookings, raw, reviews, log


def write(folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    listings, bookings, raw, reviews, log = build()
    for name, rows in (("listings", listings), ("bookings", bookings), ("bookings_raw", raw)):
        with open(folder / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    (folder / "reviews.json").write_text(json.dumps(reviews, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (folder / "app.log").write_text("\n".join(log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    write(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent)
```

### Check helpers

The engine's `LocalVerifier` runs one pytest file per exercise with `-v --capture=no` and reads the text that pytest prints. It stops a run only after 300 seconds. These helpers close the gaps that this leaves:

- Learner code runs **inside a test**, never at import time or in a fixture. An error then shows its own message, not "collection error".
- A test that runs longer than 10 seconds fails with a message, so an endless loop cannot hang the course.
- Text printed by learner code is dropped during the test. A check that needs the text uses `redirect_stdout` itself, never `capsys`. Without this, `print("x", end="")` glues itself to pytest's `FAILED` and the engine loses that result.
- `check()` fails with one plain sentence that fits the engine's 200-character limit. It shows several spaces in a row as `␣␣`, because the engine prints them as one.
- An error in learner code names the line and the file. A `pytest.fail` or `check` inside an `except` block shows its own message, not the error that was caught.

**File** `checks/helpers.py`:

```python
"""Load and run learner files from the exercise checks. See "Check helpers" in SPEC.md."""

import ast
import importlib.util
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SECONDS = 10


def path_of(stage, name):
    return ROOT / "exercises" / stage / f"{name}.py"


def load(stage, name):
    """Import the learner's file fresh and return the module."""
    path = path_of(stage, name)
    if str(path.parent) not in sys.path:
        sys.path.insert(0, str(path.parent))  # so `import price_tools` works
    spec = importlib.util.spec_from_file_location(f"learner_{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_with(stage, name, **inputs):
    """Run the learner's file with other values in its input lines. Returns its variables as a dict."""
    path = path_of(stage, name)
    tree = ast.parse(path.read_text(encoding="utf-8"))
    left = dict(inputs)
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in left:
            node.value = ast.parse(repr(left.pop(node.targets[0].id)), mode="eval").body
    if left:
        pytest.fail(f"keep the input line that starts with `{next(iter(left))} =`")
    variables = {"__name__": "exercise"}
    exec(compile(ast.fix_missing_locations(tree), str(path), "exec"), variables)
    return variables


def run_script(stage, name, *args, env=None):
    """Run the learner's file as `python file.py args...` from the course root."""
    path = path_of(stage, name)
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", **(env or {})}
    try:
        return subprocess.run([sys.executable, str(path), *map(str, args)], cwd=ROOT, env=env, encoding="utf-8",
                              capture_output=True, stdin=subprocess.DEVNULL, timeout=SECONDS - 1)
    except subprocess.TimeoutExpired:
        pytest.fail("your script did not finish: look for a loop that never ends")


def last_error(run):
    """The last line a script wrote to stderr: for a crash, the error itself."""
    lines = run.stderr.strip().splitlines()
    return lines[-1] if lines else "no error text"


def same(actual, expected):
    """Equal, but 3.0 is not accepted for the whole number 3, also inside lists and dictionaries."""
    if actual != expected:
        return False
    if isinstance(expected, dict):
        return all(same(actual[key], expected[key]) for key in expected)
    if isinstance(expected, (list, tuple)):
        return all(map(same, actual, expected))
    return isinstance(actual, float) == isinstance(expected, float)


def check(what, actual, expected):
    """Fail with one sentence when actual is not the same as expected."""
    __tracebackhide__ = True
    if actual is None and expected is not None:
        if re.match(r"\w+\(", what):  # a call, such as "top_listings(rows, 3)"
            pytest.fail(f"{what} gave None: end the function with `return` and the result. `print` does not return it")
        pytest.fail(f"{what} is None: give it a value, or `return` it if a function makes it")
    if not same(actual, expected):
        message = f"{what}: expected {expected!r}, got {actual!r}"
        if "  " in message:  # the engine prints several spaces as one, which would hide the mistake
            message = re.sub("  +", lambda run: "␣" * len(run[0]), message) + " (␣ is a space)"
        pytest.fail(message)
```

**File** `checks/conftest.py`:

```python
"""Fixtures for every check: time limit, dropped output, and the local practice API."""

import contextlib
import io
import signal
import threading
import traceback
from pathlib import Path

import pytest
import requests

from checks.helpers import ROOT, SECONDS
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
        try:
            return (yield)
        except pytest.fail.Exception as failure:
            # The engine shows the first error of a chain. Hide the one that was being handled, show our message.
            failure.__suppress_context__ = True
            raise
        except Exception as error:
            lines = [frame for frame in traceback.extract_tb(error.__traceback__)
                     if (ROOT / "exercises") in Path(frame.filename).parents]
            if not lines:
                raise
            where = f"line {lines[-1].lineno} of {Path(lines[-1].filename).name}"
            raise pytest.fail.Exception(f"{where}: {type(error).__name__}: {error}") from None


@pytest.fixture
def api(monkeypatch):
    """The practice API on a free port: `api.url`, `api.log` (requests received), `api.timeouts` (timeouts used)."""
    monkeypatch.setenv("NO_PROXY", "127.0.0.1")
    server = make_server(port=0)
    server.timeouts, real = set(), requests.Session.request

    def spy(self, method, url, **options):
        server.timeouts.add(options.get("timeout"))
        return real(self, method, url, **options)

    monkeypatch.setattr(requests.Session, "request", spy)
    threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True).start()
    yield server
    server.shutdown()
    server.server_close()
```

### Practice API

A small HTTP server built only from the standard library. It serves the files in `data/` on `127.0.0.1` and never uses the internet. In Stages 7 and 8 the learner starts it in another tab with `python tools/stub_api.py`. It listens on port 8642 and prints one line per request. `python tools/stub_api.py 9000` uses another port. The checks start their own copy on a free port, so they pass whether or not the learner's copy is running.

| Request | Answer |
|---|---|
| `GET /health` | 200 `{"status": "ok"}` |
| `GET /listings/L01` | 200 and the listing, or 404 `{"error": "no listing L99"}` |
| `GET /bookings?page=1&per_page=50` | 200 `{"page", "total", "bookings", "next_page"}`. `next_page` is a number, or `null` on the last page. `per_page` is 50 by default and 100 at most. `month=2026-03` keeps one month of check-ins. |
| `GET /payouts` | 401 `{"error": "missing or wrong token"}` unless the header is `Authorization: Bearer demo-token`. Then 200 `{"payouts": [...]}` with 24 rows |
| `GET /rate` | 503 `{"error": "try again"}` for the first two requests after the server starts, then 200 `{"usd_vnd": 25400}` |
| anything else | 404 `{"error": "no such path"}` |

**File** `tools/stub_api.py`:

```python
"""The practice API. Start it from the course folder: python tools/stub_api.py [port]"""

import csv
import json
import socketserver
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

DATA = Path(__file__).resolve().parents[1] / "data"


def read_csv(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        for key in row.keys() & {"price_vnd", "max_guests", "nights", "guests", "amount_vnd"}:
            row[key] = int(row[key])
    return rows


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        server, url = self.server, urlsplit(self.path)
        query = {key: values[0] for key, values in parse_qs(url.query).items()}
        server.log.append({"path": url.path, "query": query, "headers": dict(self.headers)})
        status, body = self.answer(url.path, query)
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def answer(self, path, query):
        server = self.server
        if path == "/health":
            return 200, {"status": "ok"}
        if path.startswith("/listings/"):
            wanted = path.removeprefix("/listings/")
            for listing in server.listings:
                if listing["listing_id"] == wanted:
                    return 200, listing
            return 404, {"error": f"no listing {wanted}"}
        if path == "/bookings":
            try:
                page, size = int(query.get("page", 1)), min(int(query.get("per_page", 50)), 100)
            except ValueError:
                return 400, {"error": "page and per_page must be numbers"}
            if page < 1 or size < 1:
                return 400, {"error": "page and per_page start at 1"}
            rows = [b for b in server.bookings if b["check_in"].startswith(query.get("month", ""))]
            return 200, {"page": page, "total": len(rows), "bookings": rows[(page - 1) * size:page * size],
                         "next_page": page + 1 if page * size < len(rows) else None}
        if path == "/payouts":
            if self.headers.get("Authorization") != f"Bearer {server.token}":
                return 401, {"error": "missing or wrong token"}
            return 200, {"payouts": [{"listing_id": row["listing_id"], "paid_vnd": row["price_vnd"] * 10} for row in server.listings]}
        if path == "/rate":
            server.rate_calls += 1
            return (503, {"error": "try again"}) if server.rate_calls <= 2 else (200, {"usd_vnd": 25400})
        return 404, {"error": "no such path"}

    def log_message(self, format, *args):
        if self.server.verbose:
            super().log_message(format, *args)


class StubServer(ThreadingHTTPServer):
    daemon_threads = True

    def server_bind(self):
        # http.server looks up the machine's name here, which can take seconds on a Mac.
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address


def make_server(port=8642, verbose=False):
    server = StubServer(("127.0.0.1", port), Handler)
    server.listings, server.bookings = read_csv("listings.csv"), read_csv("bookings.csv")
    server.log, server.rate_calls, server.verbose = [], 0, verbose
    server.token = "demo-token"
    server.url = f"http://127.0.0.1:{server.server_port}"
    return server


if __name__ == "__main__":
    server = make_server(int(sys.argv[1]) if len(sys.argv) > 1 else 8642, verbose=True)
    print(f"Practice API running at {server.url} (press Ctrl + C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
```

## Stage 0 — Setup

Quiz topics (`quiz/stage0.yaml`, 8 questions): what `python file.py` does; what a virtual environment is for; what `source .venv/bin/activate` changes; how to tell which Python runs (`which python`); what `print` does with commas between values; which line of a traceback to read first; what a `NameError` means; what a `SyntaxError` means and why nothing runs.

### 0.1 `welcome` (lesson)

**Goal:** the learner knows what the course builds, how one exercise goes, and which two terminal tabs they need.

**Sections:**
1. *What you will build.* The data is a small homestay booking app: 24 listings, 600 bookings. You start with one booking and finish with a tested script that loads bookings from an API into a database.
2. *Why Python after SQL.* SQL answers questions about tables. Python fetches the data, cleans it, runs the SQL and does it again every night.
3. *How an exercise works.* The course window (`l`, `v`, `h`, `n`, `s`, `x`) and a second tab with `cd ~/learn_python` and `source .venv/bin/activate`. Open the exercise file, read the text at the top, replace the parts marked `TODO`, save, run it yourself, then press `v`.
4. *What the check does.* It runs your code, often with values that are not in the file. An answer typed in by hand will fail.
5. *Common mistakes.* Forgetting to save. Running from another folder (paths such as `data/bookings.csv` start at the course folder). A second tab without `(python-learn)` in front of the prompt.

**Diagram:** two terminal tabs and an editor. Tab 1 shows the course window with `v`. Tab 2 shows `(python-learn)` and `python exercises/stage0/first_script.py`. An arrow loops edit, save, run, `v`.

**Worked example:** the full loop on a two-line file: edit, `python exercises/stage0/first_script.py`, read the output, press `v`.

### 0.2 `python_and_uv` (lesson)

**Goal:** the learner can say which Python runs their code, why each project has its own environment, and where to look when a script stops with an error.

**Sections:**
1. *Running a file.* `python file.py` reads the file from top to bottom and runs each line. `python` alone opens the interactive prompt `>>>`; `exit()` leaves it.
2. *One computer, many Pythons.* `which python` shows the one this tab uses. `python --version` shows its version.
3. *The virtual environment.* `.venv/` holds a Python and the packages of one project. `uv sync` made it. `source .venv/bin/activate` puts `.venv/bin` first on PATH, for this tab only, and adds `(python-learn)` to the prompt. `deactivate` undoes it.
4. *Packages.* `uv sync` read this course's `pyproject.toml` and `uv.lock`, made `.venv/` and installed pandas, DuckDB, requests and pytest. Stage 8 shows how to start a project like this yourself.
5. *When a script stops.* Python prints a traceback. Read the **last** line first: the kind of error and a reason. Then look up for the nearest line that starts with `File`: it has the file and the line number. Show one of each: `NameError` (a name that does not exist, often a typo), `TypeError` (`"a" + 1`: `can only concatenate str (not "int") to str`), and `SyntaxError` (Python cannot read the file, so not even the first line runs).
6. *Common mistakes.* `ModuleNotFoundError: No module named 'pandas'` almost always means the environment is not active. Installing into the system Python. Naming your own file `pandas.py` or `csv.py`: Python then imports your file instead of the library.

**Diagram:** PATH searched left to right. With the environment active, `~/learn_python/.venv/bin` comes first and holds `python` with pandas, DuckDB, requests and pytest next to it. The system Python sits further right, without them.

**Worked example:** the same command before and after activation.

```bash
which python            # a system Python, or "python not found"
source .venv/bin/activate
which python            # /Users/an/learn_python/.venv/bin/python
python --version        # Python 3.13.x
```

### 0.3 `check_env` (exercise)

**Goal:** prove that the second tab uses the course's Python, and read version numbers from it.

**Scaffold** `originals/stage0/check_env.py`:

```python
"""Exercise: Check your Python

Open a second terminal tab. Go to the course folder and turn on its environment:

    cd ~/learn_python
    source .venv/bin/activate

Run each command below. Copy what it prints between the quotes.

Check it: save this file, then press v in the course window.
"""

# which python
PYTHON_PATH = ""

# python --version          (copy only the number, such as 3.13.1)
PYTHON_VERSION = ""

# python -c "import pandas; print(pandas.__version__)"
PANDAS_VERSION = ""
```

**Solution** `solutions/stage0/check_env.py`:

```python
import platform
import sys
from pathlib import Path

import pandas

PYTHON_PATH = str(Path(sys.executable).parent / "python")
PYTHON_VERSION = platform.python_version()
PANDAS_VERSION = pandas.__version__
```

The learner types plain text. The solution computes the values so that it is right on every machine.

**Check** `checks/stage0/test_check_env.py`:

```python
import os
import platform
import sys
from pathlib import Path

import pandas
import pytest

from checks.helpers import check, load


def test_python_path_is_the_course_environment():
    answer = load("stage0", "check_env").PYTHON_PATH.strip()
    if not answer:
        pytest.fail("PYTHON_PATH is empty: run `which python` in your second tab and copy the path")
    folder, course = Path(answer).expanduser().parent, Path(sys.executable).parent
    if not folder.is_dir() or not os.path.samefile(folder, course):
        pytest.fail(f"PYTHON_PATH should be inside {course}: activate .venv, then run `which python` again")


def test_python_version():
    check("PYTHON_VERSION", load("stage0", "check_env").PYTHON_VERSION.strip(), platform.python_version())


def test_pandas_version():
    check("PANDAS_VERSION", load("stage0", "check_env").PANDAS_VERSION.strip(), pandas.__version__)
```

**Pass or fail:** the path's folder must be the folder of the Python that runs the course, and both versions must equal the installed ones. **The untouched scaffold fails** because all three strings are empty.

**Hints:**
1. Look at the start of the prompt in your second tab. It must start with `(python-learn)`. If it does not, the environment is off.
2. Run `source .venv/bin/activate` inside `~/learn_python` first. Then run the three commands. Each prints one line. Copy that line without spaces around it.
3. Your file should look like this, with your own values: `PYTHON_PATH = "/Users/you/learn_python/.venv/bin/python"`, `PYTHON_VERSION = "3.13.1"`, `PANDAS_VERSION = "3.1.2"`.

### 0.4 `first_script` (exercise)

**Goal:** write, run and change a script that prints.

**Scaffold** `originals/stage0/first_script.py`:

```python
"""Exercise: Your first script

Make this script print exactly these two lines:

    Hello, data
    Nights booked: 12

One guest booked 3 stays of 4 nights. Let Python work out the 12: multiply with *,
do not type 12.
print() puts a space between two values: print("Rooms:", 5) shows  Rooms: 5

Run it:   python exercises/stage0/first_script.py
Check it: press v in the course window.
"""

print("Hello")
# TODO: change the line above, and add a second print line
```

**Solution** `solutions/stage0/first_script.py`:

```python
print("Hello, data")
print("Nights booked:", 3 * 4)
```

**Check** `checks/stage0/test_first_script.py`:

```python
import ast

import pytest

from checks.helpers import check, last_error, path_of, run_script


def test_script_runs():
    run = run_script("stage0", "first_script")
    if run.returncode != 0:
        pytest.fail(f"the script stopped with an error: {last_error(run)}")


def test_prints_the_two_lines():
    lines = [line.rstrip() for line in run_script("stage0", "first_script").stdout.splitlines()]
    check("the printed lines", lines, ["Hello, data", "Nights booked: 12"])


def test_python_does_the_multiplication():
    tree = ast.parse(path_of("stage0", "first_script").read_text(encoding="utf-8"))
    if not any(isinstance(node, ast.Mult) for node in ast.walk(tree)):
        pytest.fail("use 3 * 4 in the script instead of typing 12")
```

**Pass or fail:** the script exits with code 0, prints exactly the two lines, and contains a multiplication. **The untouched scaffold fails** because it prints only `Hello`.

**Hints:**
1. Text goes between quotes. A calculation does not. Spelling, capitals and the comma in `Hello, data` must match.
2. `print` can take text and a number, with a comma between them. `*` multiplies.
3. The second line is `print("Nights booked:", 3 * 4)`. The first is `print("Hello, data")`.

### 0.5 `read_traceback` (exercise)

**Goal:** read a traceback from the bottom up and fix the line it names.

**Scaffold** `originals/stage0/read_traceback.py`:

```python
"""Exercise: Read the error, fix the line

This script should print:

    Booking B0001: 3 nights, 2550000 VND

It has two mistakes. Run it, read the LAST line of the error, then find the line
number in the nearest `File` line above it. Fix that line and run it again.
A new error means progress.

Keep the first three lines as they are.

Run it:   python exercises/stage0/read_traceback.py
Check it: press v in the course window.
"""

booking_id = "B0001"
nights = "3"
price = 850000

total = int(nigths) * price
print("Booking " + booking_id + ": " + nights + " nights, " + total + " VND")
```

**Solution** `solutions/stage0/read_traceback.py`:

```python
booking_id = "B0001"
nights = "3"
price = 850000

total = int(nights) * price
print("Booking " + booking_id + ": " + nights + " nights, " + str(total) + " VND")
```

**Check** `checks/stage0/test_read_traceback.py`:

```python
import io
from contextlib import redirect_stdout

import pytest

from checks.helpers import check, last_error, load_with, run_script


def test_script_runs():
    run = run_script("stage0", "read_traceback")
    if run.returncode != 0:
        pytest.fail(f"still stops with an error: {last_error(run)}")


def test_prints_the_booking():
    check("the printed text", run_script("stage0", "read_traceback").stdout.strip(), "Booking B0001: 3 nights, 2550000 VND")


def test_works_for_another_booking():
    with redirect_stdout(io.StringIO()) as out:
        load_with("stage0", "read_traceback", booking_id="B0002", nights="2", price=500000)
    check("the text for booking B0002", out.getvalue().strip(), "Booking B0002: 2 nights, 1000000 VND")
```

**Pass or fail:** the script exits with code 0, prints the line, and prints the right line again when the check changes the three input lines. **The untouched scaffold fails** with `NameError: name 'nigths' is not defined`.

**Hints:**
1. The last line of the error says what went wrong. The nearest line above it that starts with `File` gives the line number. For a misspelled name, Python even suggests the right one.
2. After the first fix you get `TypeError: can only concatenate str (not "int") to str`. `+` joins text with text only. `total` is a number.
3. Use `int(nights)` in the `total` line. In the `print` line, change `total` to `str(total)`.

## Stage 1 — Values and text

Quiz topics (8): `=` stores and `==` compares; `/` gives a float while `//` gives a whole number; what `%` returns; why `"3" * 2` is `"33"`; what `int("3")` does and what `int("3.5")` raises; string methods return a new string; what an f-string is; what `:,` and `:.1%` do in an f-string.

### 1.1 `names_and_numbers` (lesson)

**Goal:** the learner can store values in variables and calculate with whole numbers and decimals.

**Sections:**
1. *Variables.* `nights = 3` gives the value a name. Lowercase words with underscores. A later line can give the name a new value.
2. *Number types.* `int` for whole numbers, `float` for decimals. `850_000` is the same as `850000` and easier to read. `type(x)` shows the type.
3. *Operators.* `+ - * /`, then `//` (divide and drop the remainder) and `%` (the remainder). `/` always gives a float.
4. *Floats are not exact.* `0.1 + 0.2` shows `0.30000000000000004`. Keep money in whole units: VND has no cents, so amounts in this course are `int`. `round(x)` turns a float into the nearest whole number.
5. *Common mistakes.* Using a name before it has a value. Commas inside numbers (`850,000` is two values, not one). Expecting `6 / 2` to be `3`: it is `3.0`.

**Diagram:** 17 nights as 17 small boxes in rows of 7. Two full rows are marked `17 // 7 = 2`. The three boxes left over are marked `17 % 7 = 3`.

**Worked example:**

```python
nights = 17
price = 850_000
print(nights * price)
print(nights // 7, nights % 7)
print(6 / 2)
print(0.1 + 0.2)
```

Output:

```text
14450000
2 3
3.0
0.30000000000000004
```

### 1.2 `booking_total` (exercise)

**Goal:** calculate with variables, `//`, `%` and `round`.

**Scaffold** `originals/stage1/booking_total.py`:

```python
"""Exercise: What does the stay cost?

Work out four values from the three inputs. Use the names of the inputs, not their
numbers: the check runs your file again with other inputs.

    total         price per night times nights, plus the cleaning fee once
    deposit       30% of total, rounded to a whole number with round()
    full_weeks    how many full weeks fit in the stay
    extra_nights  the nights left over after the full weeks

Run it:   python exercises/stage1/booking_total.py
Check it: press v in the course window.
"""

price_per_night = 850_000
nights = 17
cleaning_fee = 150_000

total = None  # TODO
deposit = None  # TODO
full_weeks = None  # TODO
extra_nights = None  # TODO

print(total, deposit, full_weeks, extra_nights)
```

**Solution** `solutions/stage1/booking_total.py`:

```python
price_per_night = 850_000
nights = 17
cleaning_fee = 150_000

total = price_per_night * nights + cleaning_fee
deposit = round(total * 0.3)
full_weeks = nights // 7
extra_nights = nights % 7

print(total, deposit, full_weeks, extra_nights)
```

**Check** `checks/stage1/test_booking_total.py`:

```python
from checks.helpers import check, load_with

INPUTS = {"price_per_night": 850_000, "nights": 17, "cleaning_fee": 150_000}
OTHER = {"price_per_night": 500_000, "nights": 7, "cleaning_fee": 90_009}


def results(inputs):
    return load_with("stage1", "booking_total", **inputs)


def test_total():
    check("total", results(INPUTS)["total"], 14_600_000)


def test_deposit():
    check("deposit", results(INPUTS)["deposit"], 4_380_000)


def test_weeks_and_nights():
    values = results(INPUTS)
    check("full_weeks", values["full_weeks"], 2)
    check("extra_nights", values["extra_nights"], 3)


def test_other_inputs():
    values = results(OTHER)
    got = tuple(values[name] for name in ("total", "deposit", "full_weeks", "extra_nights"))
    check("(total, deposit, full_weeks, extra_nights) for 7 nights at 500000 plus 90009", got, (3_590_009, 1_077_003, 1, 0))
```

**Pass or fail:** the four variables must be right for the inputs in the file and for a second set. **The untouched scaffold fails** because all four are `None`.

**Hints:**
1. Four small calculations, one line each. The cleaning fee is paid once, not per night.
2. 30% of a number is the number times `0.3`. That gives a float, so put it inside `round( )`. For weeks, look at `//` and `%` in the lesson.
3. `total = price_per_night * nights + cleaning_fee`, `deposit = round(total * 0.3)`, `full_weeks = nights // 7`. The last line uses `%` in the same way.

### 1.3 `strings` (lesson)

**Goal:** the learner can clean text with string methods and build text with f-strings.

**Sections:**
1. *Text is a `str`.* Quotes, `len()`, and picking characters: `city[0]`, `city[:3]`. Counting starts at 0.
2. *Methods.* `.strip()`, `.lower()`, `.upper()`, `.title()`, `.replace(old, new)`. Each returns a **new** string. Nothing changes unless you store the result. Methods chain from left to right.
3. *Comparing.* `==` gives `True` or `False`. `"Hanoi" == "hanoi"` is `False`, so clean text before you compare it.
4. *f-strings.* `f"{city}: {nights} nights"`. Formats after a colon: `:,` for thousands, `:.1f` for one decimal, `:.1%` for a percentage.
5. *Text and numbers.* `int("3")`, `float("3.5")`, `str(3)`. `int("3.5")` and `int("1,000")` raise `ValueError`. `"3" * 2` is `"33"`: text times a number repeats it.
6. *Common mistakes.* Calling `city.strip()` without storing it. Forgetting the `f` before the quotes, which prints the braces.

**Diagram:** `"  HANIO "` passes through three boxes in a row: `.strip()` gives `"HANIO"`, `.title()` gives `"Hanio"`, `.replace("Hanio", "Hanoi")` gives `"Hanoi"`.

**Worked example:**

```python
raw = "  da nang "
city = raw.strip().title()
print(city, len(raw), len(city))
print(city[0], city[:2])
print(city == "Da Nang", raw == city)
print(f"{city}: {2550000:,} VND, {0.256:.1%} of the total")
```

Output:

```text
Da Nang 10 7
D Da
True False
Da Nang: 2,550,000 VND, 25.6% of the total
```

### 1.4 `clean_city` (exercise)

**Goal:** chain string methods to repair a messy value.

**Scaffold** `originals/stage1/clean_city.py`:

```python
"""Exercise: Clean a city name

People typed city names by hand. Repair one.

    city      raw_city without spaces at the ends, in title case ("Hoi An"),
              and with the common typo "Hanio" changed to "Hanoi"
    code      the first three characters of city, in capitals ("HAN").
              A space counts as a character.
    is_hanoi  True when city is "Hanoi", otherwise False

The check runs your file again with other cities.

Run it:   python exercises/stage1/clean_city.py
Check it: press v in the course window.
"""

raw_city = "  HANIO "

city = None  # TODO
code = None  # TODO
is_hanoi = None  # TODO

print(city, code, is_hanoi)
```

**Solution** `solutions/stage1/clean_city.py`:

```python
raw_city = "  HANIO "

city = raw_city.strip().title().replace("Hanio", "Hanoi")
code = city[:3].upper()
is_hanoi = city == "Hanoi"

print(city, code, is_hanoi)
```

**Check** `checks/stage1/test_clean_city.py`:

```python
from checks.helpers import check, load_with


def results(raw_city):
    values = load_with("stage1", "clean_city", raw_city=raw_city)
    return values["city"], values["code"], values["is_hanoi"]


def test_the_typo():
    check("(city, code, is_hanoi) for '  HANIO '", results("  HANIO "), ("Hanoi", "HAN", True))
    check("(city, code, is_hanoi) for 'hanio '", results("hanio "), ("Hanoi", "HAN", True))


def test_a_clean_name_stays_the_same():
    check("(city, code, is_hanoi) for 'Hanoi'", results("Hanoi"), ("Hanoi", "HAN", True))


def test_another_city():
    check("(city, code, is_hanoi) for 'da nang  '", results("da nang  "), ("Da Nang", "DA ", False))
```

**Pass or fail:** all three variables must be right for three different raw values. **The untouched scaffold fails** because they are `None`.

**Hints:**
1. Clean first, then use the clean name for the other two values.
2. Chain the methods: `raw_city.strip()` returns text, so you can write `.title()` right after it. Do the `.replace()` last, when the capitals are predictable.
3. `city = raw_city.strip().title().replace("Hanio", "Hanoi")` and `code = city[:3].upper()`. For `is_hanoi`, compare `city` with `"Hanoi"` using `==`.

### 1.5 `booking_label` (exercise)

**Goal:** turn text into a number and format values with an f-string.

**Scaffold** `originals/stage1/booking_label.py`:

```python
"""Exercise: Build a line for a report

Values from a CSV file arrive as text, even the numbers.

    amount  amount_text as a whole number
    label   text that looks exactly like this:

            B0001 | Hoi An | 3 nights | 2,550,000 VND | 12.8% of city

The percentage is amount divided by city_total, with one decimal.
The check runs your file again with other values.

Run it:   python exercises/stage1/booking_label.py
Check it: press v in the course window.
"""

booking_id = "B0001"
city = "Hoi An"
nights = 3
amount_text = "2550000"
city_total = 20_000_000

amount = None  # TODO
label = None  # TODO

print(label)
```

**Solution** `solutions/stage1/booking_label.py`:

```python
booking_id = "B0001"
city = "Hoi An"
nights = 3
amount_text = "2550000"
city_total = 20_000_000

amount = int(amount_text)
label = f"{booking_id} | {city} | {nights} nights | {amount:,} VND | {amount / city_total:.1%} of city"

print(label)
```

**Check** `checks/stage1/test_booking_label.py`:

```python
from checks.helpers import check, load_with

FIRST = {"booking_id": "B0001", "city": "Hoi An", "nights": 3, "amount_text": "2550000", "city_total": 20_000_000}
OTHER = {"booking_id": "B0044", "city": "Hue", "nights": 2, "amount_text": "1000000", "city_total": 8_000_000}


def test_amount_is_a_number():
    check("amount", load_with("stage1", "booking_label", **FIRST)["amount"], 2_550_000)


def test_label():
    check("label", load_with("stage1", "booking_label", **FIRST)["label"],
          "B0001 | Hoi An | 3 nights | 2,550,000 VND | 12.8% of city")


def test_label_for_another_booking():
    check("label", load_with("stage1", "booking_label", **OTHER)["label"],
          "B0044 | Hue | 2 nights | 1,000,000 VND | 12.5% of city")
```

**Pass or fail:** `amount` must equal the number and `label` must match character by character, for two sets of inputs. **The untouched scaffold fails** because both are `None`.

**Hints:**
1. Convert `amount_text` first. You cannot divide text or add thousands commas to it.
2. Start with `label = f"{booking_id} | {city} | "` and add one part at a time. Run the file after each part. `:,` adds the commas and `:.1%` makes the percentage.
3. The last two parts are `{amount:,} VND | {amount / city_total:.1%} of city`. `amount` is `int(amount_text)`.

## Stage 2 — Collections and loops

Quiz topics (8): the index of the first and last item; what `items[-3:]` returns; `append` changes the list and returns `None`; reading a missing key with `d["x"]` against `d.get("x")`; the order of `if` / `elif` branches; what indentation decides; where to set a running total to 0; counting with `counts.get(key, 0) + 1`.

### 2.1 `lists_and_dicts` (lesson)

**Goal:** the learner can pick between a list and a dictionary and read and change both.

**Sections:**
1. *Lists.* Values in order: `["B0001", "B0002"]`. `len()`, `ids[0]`, `ids[-1]`, slices `ids[-3:]`, `ids.append("B0003")`.
2. *Dictionaries.* Values with names: `{"city": "Hue", "nights": 2}`. Read with `booking["city"]`, add or change with `booking["status"] = "confirmed"`.
3. *Missing keys.* `booking["note"]` raises `KeyError`. `booking.get("note", "none")` gives a default.
4. *A table is a list of dictionaries.* One dictionary per row, column names as keys. This is what a CSV reader and an API give you, and the shape that Stages 2 to 4 use.
5. *Two names, one list.* `b = a` does not copy. `b = a.copy()` does.
6. *Common mistakes.* `ids = ids.append(x)` sets `ids` to `None`. `ids[len(ids)]` raises `IndexError`.

**Diagram:** a three-row bookings table on the left. On the right the same rows as a list of three dictionaries, with one row and one cell highlighted in both.

**Worked example:**

```python
bookings = [
    {"booking_id": "B0001", "city": "Hoi An", "nights": 3},
    {"booking_id": "B0002", "city": "Sa Pa", "nights": 10},
]
print(len(bookings), bookings[-1]["city"])
bookings[0]["status"] = "confirmed"
print(bookings[0])
print(bookings[1].get("status", "unknown"))
```

Output:

```text
2 Sa Pa
{'booking_id': 'B0001', 'city': 'Hoi An', 'nights': 3, 'status': 'confirmed'}
unknown
```

### 2.2 `recent_ids` (exercise)

**Goal:** use index, slice, `len` and `append` on a list.

**Scaffold** `originals/stage2/recent_ids.py`:

```python
"""Exercise: The newest bookings

booking_ids is in order: the oldest booking first, the newest last.

    1. Add the text in new_id to the end of booking_ids.
    2. After that, set:
       how_many     the number of ids in the list
       oldest       the first id
       newest_three a list of the last three ids

The check runs your file again with a list of another length.

Run it:   python exercises/stage2/recent_ids.py
Check it: press v in the course window.
"""

booking_ids = ["B0001", "B0002", "B0003", "B0004", "B0005"]
new_id = "B0006"

# TODO: add new_id to booking_ids

how_many = None  # TODO
oldest = None  # TODO
newest_three = None  # TODO

print(how_many, oldest, newest_three)
```

**Solution** `solutions/stage2/recent_ids.py`:

```python
booking_ids = ["B0001", "B0002", "B0003", "B0004", "B0005"]
new_id = "B0006"

booking_ids.append(new_id)

how_many = len(booking_ids)
oldest = booking_ids[0]
newest_three = booking_ids[-3:]

print(how_many, oldest, newest_three)
```

**Check** `checks/stage2/test_recent_ids.py`:

```python
from checks.helpers import check, load_with


def run(ids, new_id):
    return load_with("stage2", "recent_ids", booking_ids=ids, new_id=new_id)


def test_new_id_is_added():
    values = run(["B0001", "B0002", "B0003", "B0004", "B0005"], "B0006")
    check("booking_ids", values["booking_ids"], ["B0001", "B0002", "B0003", "B0004", "B0005", "B0006"])
    check("how_many", values["how_many"], 6)


def test_oldest_and_newest():
    values = run(["B0001", "B0002", "B0003", "B0004", "B0005"], "B0006")
    check("oldest", values["oldest"], "B0001")
    check("newest_three", values["newest_three"], ["B0004", "B0005", "B0006"])


def test_a_list_of_another_length():
    values = run(["B0100", "B0101", "B0102"], "B0200")
    got = (values["how_many"], values["oldest"], values["newest_three"])
    check("(how_many, oldest, newest_three) for a list of 3 plus 1", got, (4, "B0100", ["B0101", "B0102", "B0200"]))
```

**Pass or fail:** the list and the three values must be right for two lists of different lengths. **The untouched scaffold fails** because nothing is added and the values are `None`.

**Hints:**
1. Add first, then count. Positions start at 0, and negative positions count from the end.
2. `booking_ids.append(...)` stands on a line by itself, without `booking_ids =` in front. A slice from the third-last item to the end has nothing after the colon.
3. `booking_ids.append(new_id)`, `how_many = len(booking_ids)`, `newest_three = booking_ids[-3:]`. `oldest` is the item at position 0.

### 2.3 `booking_record` (exercise)

**Goal:** read, add and default the values of a dictionary.

**Scaffold** `originals/stage2/booking_record.py`:

```python
"""Exercise: Complete a booking

booking is one row of the bookings table.

    1. Add the key "amount_vnd" to booking: its nights times its price_vnd.
    2. Change its "status" to "confirmed".
    3. Set note to the booking's "note". Not every booking has one: use "none"
       when the key is missing.

The check runs your file again with other bookings.

Run it:   python exercises/stage2/booking_record.py
Check it: press v in the course window.
"""

booking = {"booking_id": "B0001", "nights": 3, "price_vnd": 850_000, "status": "pending"}

# TODO: add "amount_vnd"
# TODO: change "status"
note = None  # TODO

print(booking, note)
```

**Solution** `solutions/stage2/booking_record.py`:

```python
booking = {"booking_id": "B0001", "nights": 3, "price_vnd": 850_000, "status": "pending"}

booking["amount_vnd"] = booking["nights"] * booking["price_vnd"]
booking["status"] = "confirmed"
note = booking.get("note", "none")

print(booking, note)
```

**Check** `checks/stage2/test_booking_record.py`:

```python
from checks.helpers import check, load_with

PLAIN = {"booking_id": "B0001", "nights": 3, "price_vnd": 850_000, "status": "pending"}
WITH_NOTE = {"booking_id": "B0044", "nights": 2, "price_vnd": 500_000, "status": "pending", "note": "late arrival"}


def test_amount_and_status():
    booking = load_with("stage2", "booking_record", booking=PLAIN)["booking"]
    check("booking", booking, {**PLAIN, "amount_vnd": 2_550_000, "status": "confirmed"})


def test_missing_note():
    check("note for a booking without one", load_with("stage2", "booking_record", booking=PLAIN)["note"], "none")


def test_another_booking():
    values = load_with("stage2", "booking_record", booking=WITH_NOTE)
    check("amount_vnd of B0044", values["booking"].get("amount_vnd"), 1_000_000)
    check("note of B0044", values["note"], "late arrival")
```

**Pass or fail:** the dictionary must equal the expected one, and `note` must be right with and without the key. **The untouched scaffold fails** because `amount_vnd` is missing and `note` is `None`.

**Hints:**
1. You add a key and change a key in the same way: `booking["name"] = value`.
2. The amount uses two values that are already in the dictionary: `booking["nights"]` and `booking["price_vnd"]`. For the note, `booking["note"]` would crash when the key is missing. Look for `.get()` in the lesson.
3. `booking["amount_vnd"] = booking["nights"] * booking["price_vnd"]` and `note = booking.get("note", "none")`.

### 2.4 `if_and_for` (lesson)

**Goal:** the learner can make a decision with `if` and repeat work over a list with `for`.

**Sections:**
1. *Decisions.* `if`, `elif`, `else`. Python takes the first branch that is true and skips the rest, so order matters. Comparisons: `== != < <= > >=`, joined with `and`, `or`, `not`.
2. *Indentation is the block.* Four spaces. The lines that belong to the `if` or the `for` are the indented ones.
3. *Loops.* `for booking in bookings:` runs the block once per item.
4. *The running total.* Set `total = 0` before the loop and add inside it. `total += x` is short for `total = total + x`. The same pattern counts per group in a dictionary: `counts[city] = counts.get(city, 0) + 1`.
5. *Count and leave.* `range(3)` gives 0, 1, 2. `continue` skips to the next item. `break` ends the loop.
6. *Common mistakes.* `if status = "confirmed"` (needs `==`). Setting the total to 0 inside the loop. Checking the widest case first, so that later branches never run.

**Diagram:** four bookings pass one by one through an `if status == "confirmed"` gate. Three go through and a `total` box grows 3, 5, 9. The cancelled one is turned away.

**Worked example:**

```python
bookings = [
    {"city": "Hue", "nights": 3, "status": "confirmed"},
    {"city": "Hanoi", "nights": 2, "status": "confirmed"},
    {"city": "Hue", "nights": 7, "status": "cancelled"},
    {"city": "Hue", "nights": 4, "status": "confirmed"},
]
total = 0
counts = {}
for booking in bookings:
    counts[booking["city"]] = counts.get(booking["city"], 0) + 1
    if booking["status"] == "confirmed":
        total = total + booking["nights"]
print(total, counts)
```

Output:

```text
9 {'Hue': 3, 'Hanoi': 1}
```

### 2.5 `stay_label` (exercise)

**Goal:** choose between cases with `if`, `elif` and `else`.

**Scaffold** `originals/stage2/stay_label.py`:

```python
"""Exercise: Short, standard or long?

Set label from nights:

    less than 1   "invalid"
    1 or 2        "short"
    3 to 6        "standard"
    7 or more     "long"

The check runs your file with many values of nights.

Run it:   python exercises/stage2/stay_label.py
Check it: press v in the course window.
"""

nights = 3

label = None  # TODO: replace this line with an if / elif / else block

print(nights, label)
```

**Solution** `solutions/stage2/stay_label.py`:

```python
nights = 3

if nights < 1:
    label = "invalid"
elif nights <= 2:
    label = "short"
elif nights <= 6:
    label = "standard"
else:
    label = "long"

print(nights, label)
```

**Check** `checks/stage2/test_stay_label.py`:

```python
from checks.helpers import check, load_with


def label(nights):
    return load_with("stage2", "stay_label", nights=nights)["label"]


def test_middle_of_each_group():
    for nights, expected in ((1, "short"), (4, "standard"), (10, "long")):
        check(f"label for {nights} nights", label(nights), expected)


def test_edges_of_each_group():
    for nights, expected in ((2, "short"), (3, "standard"), (6, "standard"), (7, "long")):
        check(f"label for {nights} nights", label(nights), expected)


def test_invalid():
    for nights in (0, -2):
        check(f"label for {nights} nights", label(nights), "invalid")
```

**Pass or fail:** the label must be right for nine values, including both edges of every group. **The untouched scaffold fails** because `label` is `None`.

**Hints:**
1. Go from small to large. Then each branch only needs to check its upper edge, because the smaller cases are already gone.
2. The first test is `if nights < 1:`. The next is `elif nights <= 2:`. The last group needs no test at all.
3. After those two, add `elif nights <= 6:` with `label = "standard"`, then `else:` with `label = "long"`. Indent each `label` line by four spaces.

### 2.6 `loop_totals` (exercise)

**Goal:** build a filtered total and a count per group in one loop.

**Scaffold** `originals/stage2/loop_totals.py`:

```python
"""Exercise: Totals with a loop

Go through bookings with one for loop and work out:

    revenue          the sum of amount_vnd, for confirmed bookings only
    count_by_status  how many bookings have each status, for example
                     {"confirmed": 2, "cancelled": 1}

The check runs your file again with other bookings, and with an empty list.

Run it:   python exercises/stage2/loop_totals.py
Check it: press v in the course window.
"""

bookings = [
    {"booking_id": "B0001", "status": "confirmed", "amount_vnd": 2_550_000},
    {"booking_id": "B0002", "status": "cancelled", "amount_vnd": 900_000},
    {"booking_id": "B0003", "status": "confirmed", "amount_vnd": 1_200_000},
    {"booking_id": "B0004", "status": "pending", "amount_vnd": 500_000},
]

revenue = 0
count_by_status = {}

# TODO: write the loop

print(revenue, count_by_status)
```

**Solution** `solutions/stage2/loop_totals.py`:

```python
bookings = [
    {"booking_id": "B0001", "status": "confirmed", "amount_vnd": 2_550_000},
    {"booking_id": "B0002", "status": "cancelled", "amount_vnd": 900_000},
    {"booking_id": "B0003", "status": "confirmed", "amount_vnd": 1_200_000},
    {"booking_id": "B0004", "status": "pending", "amount_vnd": 500_000},
]

revenue = 0
count_by_status = {}

for booking in bookings:
    status = booking["status"]
    count_by_status[status] = count_by_status.get(status, 0) + 1
    if status == "confirmed":
        revenue = revenue + booking["amount_vnd"]

print(revenue, count_by_status)
```

**Check** `checks/stage2/test_loop_totals.py`:

```python
from checks.helpers import check, load, load_with

OTHER = [
    {"booking_id": "B0010", "status": "pending", "amount_vnd": 100},
    {"booking_id": "B0011", "status": "confirmed", "amount_vnd": 20},
    {"booking_id": "B0012", "status": "pending", "amount_vnd": 3},
]


def test_revenue():
    check("revenue", load("stage2", "loop_totals").revenue, 3_750_000)


def test_count_by_status():
    check("count_by_status", load("stage2", "loop_totals").count_by_status, {"confirmed": 2, "cancelled": 1, "pending": 1})


def test_other_bookings():
    values = load_with("stage2", "loop_totals", bookings=OTHER)
    check("revenue for the second list", values["revenue"], 20)
    check("count_by_status for the second list", values["count_by_status"], {"pending": 2, "confirmed": 1})


def test_empty_list():
    values = load_with("stage2", "loop_totals", bookings=[])
    check("results for an empty list", (values["revenue"], values["count_by_status"]), (0, {}))
```

**Pass or fail:** both results must be right for the list in the file, a second list and an empty list. **The untouched scaffold fails** `test_revenue`, `test_count_by_status` and `test_other_bookings`, because the loop is missing. `test_empty_list` passes from the start.

**Hints:**
1. One loop does both jobs. Every booking is counted. Only some are added to `revenue`.
2. Inside the loop, count with `count_by_status.get(status, 0) + 1`. Then use an `if` for the confirmed ones.
3. Start with `for booking in bookings:` and `status = booking["status"]`. Then `count_by_status[status] = count_by_status.get(status, 0) + 1`. Last, `if status == "confirmed":` and add `booking["amount_vnd"]` to `revenue`.

## Stage 3 — Functions and modules

Quiz topics (8): `return` against `print`; what a function without `return` gives back; default argument values; when `x is None` is better than `not x`; reading a list comprehension with a filter; what a `set` removes; what `key=` does in `sorted`; what `if __name__ == "__main__":` protects.

### 3.1 `functions` (lesson)

**Goal:** the learner can write a function that takes values, returns a result and handles a missing value.

**Sections:**
1. *Why functions.* One name for a piece of work. Write it once, call it for every booking, test it alone. From here on, the exercises give you the `def` line and you write the body.
2. *Anatomy.* `def`, the name, the parameters, the indented body, `return`. The docstring under the `def` line says what it does.
3. *`return` is not `print`.* `return` hands a value back to the caller. `print` only shows text. Without `return`, a function gives back `None`.
4. *Default values.* `def stay_cost(price, nights, cleaning_fee=150_000)`. The caller may leave the last one out or pass it by name.
5. *`None` means "no value".* Test for it with `is None`. `if not amount` is also true for `0` and `""`, and 0 is a real amount.
6. *Leaving early.* A `return` inside an `if` ends the function at once. Handle the odd cases first.
7. *Common mistakes.* Returning inside a loop by accident, after the first item. Defining a function and never calling it.

**Diagram:** a box labelled `stay_cost`. Arrows go in for `850_000`, `3` and a dashed one for `cleaning_fee=150_000`. One arrow labelled `return` comes out with `2_700_000`. A side note shows `print` going to the screen, not to the caller.

**Worked example:**

```python
def stay_cost(price, nights, cleaning_fee=150_000):
    """Price of one stay in VND."""
    return price * nights + cleaning_fee


print(stay_cost(850_000, 3))
print(stay_cost(850_000, 3, cleaning_fee=0))


def show_cost(price, nights):
    print(price * nights)


result = show_cost(500_000, 2)
print(result)
```

Output:

```text
2700000
2550000
1000000
None
```

### 3.2 `stay_cost` (exercise)

**Goal:** write a function with a default argument and a condition.

**Scaffold** `originals/stage3/stay_cost.py`:

```python
"""Exercise: Price a stay

Finish stay_cost. It returns the cost of a stay in VND, as a whole number:

    - nights times price_per_night
    - 10% off that part when the stay is 7 nights or longer
    - plus cleaning_fee, which never gets the discount

To take 10% off and stay with whole numbers: amount * 90 // 100

Run it:   python exercises/stage3/stay_cost.py
Check it: press v in the course window.
"""


def stay_cost(price_per_night, nights, cleaning_fee=150_000):
    """Return the cost of a stay in VND."""
    # TODO


if __name__ == "__main__":
    print(stay_cost(850_000, 3))  # should show 2700000
    print(stay_cost(500_000, 7))  # should show 3300000
```

The last block runs only when you start this file yourself. Lesson 3.7 explains it.

**Solution** `solutions/stage3/stay_cost.py`:

```python
def stay_cost(price_per_night, nights, cleaning_fee=150_000):
    """Return the cost of a stay in VND."""
    amount = price_per_night * nights
    if nights >= 7:
        amount = amount * 90 // 100
    return amount + cleaning_fee
```

**Check** `checks/stage3/test_stay_cost.py`:

```python
from checks.helpers import check, load


def test_short_stay():
    check("stay_cost(850000, 3)", load("stage3", "stay_cost").stay_cost(850_000, 3), 2_700_000)


def test_discount_starts_at_seven_nights():
    stay_cost = load("stage3", "stay_cost").stay_cost
    check("stay_cost(500000, 6)", stay_cost(500_000, 6), 3_150_000)
    check("stay_cost(500000, 7)", stay_cost(500_000, 7), 3_300_000)


def test_other_cleaning_fee():
    stay_cost = load("stage3", "stay_cost").stay_cost
    check("stay_cost(500000, 10, cleaning_fee=0)", stay_cost(500_000, 10, cleaning_fee=0), 4_500_000)
```

**Pass or fail:** four calls must return the exact number, including both sides of the 7-night edge. **The untouched scaffold fails** because the function returns `None`.

**Hints:**
1. Work in steps inside the function: first the nights, then the discount, then the fee. Finish with `return`.
2. Store the first part in a variable. An `if nights >= 7:` changes that variable. Everything after the `if` runs for both kinds of stay.
3. `amount = price_per_night * nights`, then `if nights >= 7:` with `amount = amount * 90 // 100` indented below it, then `return amount + cleaning_fee`.

### 3.3 `parse_amount` (exercise)

**Goal:** write a cleaning function that tells "no value" apart from zero.

**Scaffold** `originals/stage3/parse_amount.py`:

```python
"""Exercise: Text to amount

A sheet holds amounts as text. Finish parse_amount so that it returns:

    "1,250,000 VND"  ->  1250000
    " 900000 "       ->  900000
    "0"              ->  0
    ""  or  "   "    ->  None
    None             ->  None

Run it:   python exercises/stage3/parse_amount.py
Check it: press v in the course window.
"""


def parse_amount(text):
    """Return the amount as a whole number, or None when there is no value."""
    # TODO


if __name__ == "__main__":
    for value in ["1,250,000 VND", " 900000 ", "0", "", None]:
        print(repr(value), "->", parse_amount(value))
```

**Solution** `solutions/stage3/parse_amount.py`:

```python
def parse_amount(text):
    """Return the amount as a whole number, or None when there is no value."""
    if text is None:
        return None
    text = text.replace("VND", "").replace(",", "").strip()
    if text == "":
        return None
    return int(text)
```

**Check** `checks/stage3/test_parse_amount.py`:

```python
import pytest

from checks.helpers import check, load


def test_commas_and_currency():
    parse_amount = load("stage3", "parse_amount").parse_amount
    check("parse_amount('1,250,000 VND')", parse_amount("1,250,000 VND"), 1_250_000)
    check("parse_amount(' 900000 ')", parse_amount(" 900000 "), 900_000)


def test_zero_is_a_value():
    check("parse_amount('0')", load("stage3", "parse_amount").parse_amount("0"), 0)


def test_missing_values_and_real_ones():
    parse_amount = load("stage3", "parse_amount").parse_amount
    for value in ("", "   ", None):
        if parse_amount(value) is not None:
            pytest.fail(f"parse_amount({value!r}) should be None, got {parse_amount(value)!r}")
    check("parse_amount('75 VND')", parse_amount("75 VND"), 75)
```

**Pass or fail:** four texts must become the exact number and three empty values must become `None`. **The untouched scaffold fails** all three tests: a function without a body gives `None` for everything, and each test asks for at least one real number.

**Hints:**
1. Handle "no value" first. `None` is not text, so any text method on it crashes. Test for it before anything else.
2. Remove `"VND"` and the commas with `.replace(..., "")`, then `.strip()`. If nothing is left, return `None`. Compare with `""`, and do not write `if not amount`, which would also catch 0.
3. Order: `if text is None: return None`. Then `text = text.replace("VND", "").replace(",", "").strip()`. Then return `None` if `text == ""`. Then `return int(text)`.

### 3.4 `comprehensions_and_sorting` (lesson)

**Goal:** the learner can filter, transform and sort rows in one readable line.

**Sections:**
1. *From loop to comprehension.* Show a four-line loop that builds a list, then `[b["booking_id"] for b in bookings if b["nights"] > 3]`, on a few rows that have `nights`. Read it as: this value, for each row, if the condition holds. It matches SQL's `SELECT ... FROM ... WHERE ...`.
2. *Dictionary comprehension.* `{b["booking_id"]: b["amount_vnd"] for b in bookings}` for lookups by id.
3. *Sets.* `{b["city"] for b in bookings}` keeps each value once, in no fixed order. Use `sorted(...)` to get a list in order.
4. *Sorting rows.* `sorted(rows, key=lambda b: b["amount_vnd"], reverse=True)`. `key` is a small function that says what to sort by. `sorted` returns a new list. `rows.sort()` changes the list and returns `None`.
5. *Ties.* Sort by a tuple: `key=lambda b: (-b["amount_vnd"], b["city"])`. The minus sign makes numbers go from high to low.
6. *When not to.* If it needs more than one condition and one value, write the loop.

**Diagram:** a comprehension with its three parts underlined and joined to SQL words: the value to `SELECT`, `for b in bookings` to `FROM`, `if ...` to `WHERE`.

**Worked example:**

```python
bookings = [
    {"booking_id": "B1", "city": "Hue", "amount_vnd": 900},
    {"booking_id": "B2", "city": "Hanoi", "amount_vnd": 1500},
    {"booking_id": "B3", "city": "Hue", "amount_vnd": 1500},
]
print([b["booking_id"] for b in bookings if b["amount_vnd"] > 1000])
print({b["booking_id"]: b["amount_vnd"] for b in bookings})
print(sorted({b["city"] for b in bookings}))
print([b["booking_id"] for b in sorted(bookings, key=lambda b: (-b["amount_vnd"], b["city"]))])
```

Output:

```text
['B2', 'B3']
{'B1': 900, 'B2': 1500, 'B3': 1500}
['Hanoi', 'Hue']
['B2', 'B3', 'B1']
```

### 3.5 `pick_rows` (exercise)

**Goal:** write list, dictionary and set comprehensions.

**Scaffold** `originals/stage3/pick_rows.py`:

```python
"""Exercise: Three comprehensions

Each function gets a list of bookings such as:

    {"booking_id": "B0001", "city": "Hue", "status": "confirmed", "amount_vnd": 900000}

Write each body as one return line with a comprehension.

Run it:   python exercises/stage3/pick_rows.py
Check it: press v in the course window.
"""


def confirmed_ids(bookings):
    """Return a list of the booking_id of each confirmed booking, in the same order."""
    # TODO


def amount_by_id(bookings):
    """Return a dictionary: booking_id -> amount_vnd."""
    # TODO


def cities(bookings):
    """Return a list of the cities, each one once, in alphabetical order."""
    # TODO


if __name__ == "__main__":
    rows = [
        {"booking_id": "B0001", "city": "Hue", "status": "confirmed", "amount_vnd": 900_000},
        {"booking_id": "B0002", "city": "Hanoi", "status": "cancelled", "amount_vnd": 650_000},
        {"booking_id": "B0003", "city": "Hue", "status": "confirmed", "amount_vnd": 500_000},
    ]
    print(confirmed_ids(rows))
    print(amount_by_id(rows))
    print(cities(rows))
```

**Solution** `solutions/stage3/pick_rows.py`:

```python
def confirmed_ids(bookings):
    """Return a list of the booking_id of each confirmed booking, in the same order."""
    return [b["booking_id"] for b in bookings if b["status"] == "confirmed"]


def amount_by_id(bookings):
    """Return a dictionary: booking_id -> amount_vnd."""
    return {b["booking_id"]: b["amount_vnd"] for b in bookings}


def cities(bookings):
    """Return a list of the cities, each one once, in alphabetical order."""
    return sorted({b["city"] for b in bookings})
```

**Check** `checks/stage3/test_pick_rows.py`:

```python
from checks.helpers import check, load

ROWS = [
    {"booking_id": "B9", "city": "Sa Pa", "status": "confirmed", "amount_vnd": 70},
    {"booking_id": "B2", "city": "Hanoi", "status": "pending", "amount_vnd": 50},
    {"booking_id": "B5", "city": "Sa Pa", "status": "cancelled", "amount_vnd": 20},
    {"booking_id": "B1", "city": "Da Nang", "status": "confirmed", "amount_vnd": 90},
]


def test_confirmed_ids():
    check("confirmed_ids(rows)", load("stage3", "pick_rows").confirmed_ids(ROWS), ["B9", "B1"])


def test_amount_by_id():
    check("amount_by_id(rows)", load("stage3", "pick_rows").amount_by_id(ROWS), {"B9": 70, "B2": 50, "B5": 20, "B1": 90})


def test_cities():
    check("cities(rows)", load("stage3", "pick_rows").cities(ROWS), ["Da Nang", "Hanoi", "Sa Pa"])


def test_no_rows():
    module = load("stage3", "pick_rows")
    check("results for an empty list", (module.confirmed_ids([]), module.amount_by_id([]), module.cities([])), ([], {}, []))
```

**Pass or fail:** the three functions must return the exact list or dictionary for four rows and for none. A loop also passes. **The untouched scaffold fails** because every function returns `None`.

**Hints:**
1. All three start with `return` and loop over `bookings`. The brackets decide what you build: `[ ]` a list, `{key: value}` a dictionary, `{value}` a set.
2. Only the first function needs an `if`. For the cities, build a set first, then pass it to a function that returns an ordered list.
3. `return [b["booking_id"] for b in bookings if b["status"] == "confirmed"]`. The second is `{b["booking_id"]: ... for b in bookings}`. The third is `sorted({b["city"] for b in bookings})`.

### 3.6 `top_listings` (exercise)

**Goal:** sort rows by two rules without changing the caller's list.

**Scaffold** `originals/stage3/top_listings.py`:

```python
"""Exercise: The most expensive listings

Finish top_listings. It gets a list of listings such as:

    {"name": "Lotus House 1", "price_vnd": 1220000}

and returns the names of the n most expensive ones, the highest price first.
When two prices are equal, the name that comes first in the alphabet goes first.
Do not change the order of the list you were given: the caller still needs it.

Run it:   python exercises/stage3/top_listings.py
Check it: press v in the course window.
"""


def top_listings(listings, n=3):
    """Return the names of the n most expensive listings."""
    # TODO


if __name__ == "__main__":
    rows = [
        {"name": "River Room 4", "price_vnd": 510_000},
        {"name": "Lotus House 1", "price_vnd": 1_220_000},
        {"name": "Bamboo House 2", "price_vnd": 1_650_000},
        {"name": "Hue House 9", "price_vnd": 1_220_000},
    ]
    print(top_listings(rows))
```

**Solution** `solutions/stage3/top_listings.py`:

```python
def top_listings(listings, n=3):
    """Return the names of the n most expensive listings."""
    ranked = sorted(listings, key=lambda row: (-row["price_vnd"], row["name"]))
    return [row["name"] for row in ranked[:n]]
```

**Check** `checks/stage3/test_top_listings.py`:

```python
from checks.helpers import check, load


def rows():
    return [{"name": name, "price_vnd": price} for name, price in (("D", 5), ("C", 9), ("A", 7), ("B", 9), ("E", 1))]


def test_highest_price_first():
    check("top_listings(rows, 1) for one clear winner", load("stage3", "top_listings").top_listings(rows()[2:3] + rows()[4:], 1), ["A"])


def test_ties_go_by_name():
    check("top_listings(rows, 3)", load("stage3", "top_listings").top_listings(rows(), 3), ["B", "C", "A"])


def test_default_is_three_and_short_lists_work():
    top_listings = load("stage3", "top_listings").top_listings
    check("top_listings(rows) without n", top_listings(rows()), ["B", "C", "A"])
    check("top_listings with n=10 and 5 rows", top_listings(rows(), 10), ["B", "C", "A", "D", "E"])


def test_the_given_list_keeps_its_order():
    given = rows()
    result = load("stage3", "top_listings").top_listings(given, 2)
    check("top_listings(rows, 2)", result, ["B", "C"])
    check("the names in your input list after the call", [row["name"] for row in given], ["D", "C", "A", "B", "E"])
```

**Pass or fail:** the names must come back in the right order, ties by name, for several `n`, and the input list must keep its order. **The untouched scaffold fails** because the function returns `None`.

**Hints:**
1. Three steps: sort, take the first `n`, keep only the names. One of `sorted(rows)` and `rows.sort()` changes the original list.
2. Sort by a tuple with two parts: the price from high to low, then the name from A to Z. A minus sign flips the order of a number.
3. `ranked = sorted(listings, key=lambda row: (-row["price_vnd"], row["name"]))`. Then return a comprehension over `ranked[:n]` that picks `row["name"]`.

### 3.7 `modules_and_main` (lesson)

**Goal:** the learner can import code from another file and write a file that works both as a script and as a module.

**Sections:**
1. *A module is a file.* `import price_tools` runs `price_tools.py` once and gives you its functions as `price_tools.to_usd(...)`. `from price_tools import to_usd` gives you the name directly.
2. *Where Python looks.* First the folder of the script you started, then the standard library, then the installed packages.
3. *Three sources.* Your own files, the standard library (`datetime`, `pathlib`, `json`, `csv`), and installed packages (`pandas`).
4. *Import runs the file.* A `print` at the top level of a module shows up in every script that imports it.
5. *The main guard.* `if __name__ == "__main__":` is true only for the file you started. Put the code that does things there and keep functions outside.
6. *Common mistakes.* Naming a file like a library (`json.py`). `from price_tools import *`, which hides where names come from.

**Diagram:** `price_report.py` and `price_tools.py` side by side. Two cases below: started with `python price_report.py`, the main block runs; imported by a test, only the functions load and the main block stays grey.

**Worked example:** two files and two runs. `greet.py` has `def hello(name): return f"Hello, {name}"`, then a guarded `print(hello("An"))`. `python greet.py` prints `Hello, An`. A second file with `from greet import hello` and `print(hello("Linh"))` prints only `Hello, Linh`.

### 3.8 `price_report` (exercise)

**Goal:** import functions from another file and guard the script part.

**Given file** `exercises/stage3/price_tools.py` (also committed as a plain helper, not reset by `x`):

```python
"""Helpers for the price_report exercise. Read this file, but do not change it."""


def to_usd(amount_vnd, rate=25_400):
    """Convert VND to USD, rounded to cents."""
    return round(amount_vnd / rate, 2)


def format_vnd(amount_vnd):
    """Write an amount as text: 2550000 becomes '2,550,000 VND'."""
    return f"{amount_vnd:,} VND"
```

**Scaffold** `originals/stage3/price_report.py`:

```python
"""Exercise: Use another file

price_tools.py, in this folder, has two functions. Open it and read them.

    1. Import to_usd and format_vnd from price_tools.
    2. Finish price_line. price_line("B0001", 2550000) returns this text, using
       both functions:
           B0001: 2,550,000 VND (100.39 USD)
    3. Move the last line of this file into an  if __name__ == "__main__":  block.
       Then a script that imports price_line does not print anything.

Run it:   python exercises/stage3/price_report.py
Check it: press v in the course window.
"""

# TODO: the import


def price_line(booking_id, amount_vnd):
    """Return one line of the price report."""
    # TODO


print(price_line("B0001", 2_550_000))
```

**Solution** `solutions/stage3/price_report.py`:

```python
from price_tools import format_vnd, to_usd


def price_line(booking_id, amount_vnd):
    """Return one line of the price report."""
    return f"{booking_id}: {format_vnd(amount_vnd)} ({to_usd(amount_vnd)} USD)"


if __name__ == "__main__":
    print(price_line("B0001", 2_550_000))
```

**Check** `checks/stage3/test_price_report.py`:

```python
import io
from contextlib import redirect_stdout

import pytest

from checks.helpers import check, load, run_script


def test_price_line():
    price_line = load("stage3", "price_report").price_line
    check("price_line('B0001', 2550000)", price_line("B0001", 2_550_000), "B0001: 2,550,000 VND (100.39 USD)")
    check("price_line('B0044', 1000000)", price_line("B0044", 1_000_000), "B0044: 1,000,000 VND (39.37 USD)")


def test_uses_the_imported_functions():
    module = load("stage3", "price_report")
    for name in ("to_usd", "format_vnd"):
        if getattr(getattr(module, name, None), "__module__", "") != "price_tools":
            pytest.fail(f"write `from price_tools import format_vnd, to_usd` at the top ({name} is missing)")


def test_import_prints_nothing():
    with redirect_stdout(io.StringIO()) as out:
        load("stage3", "price_report")
    check("the text printed when the file is imported", out.getvalue(), "")


def test_running_it_prints_the_line():
    check("the text printed by the script", run_script("stage3", "price_report").stdout.strip(), "B0001: 2,550,000 VND (100.39 USD)")
```

**Pass or fail:** the text must match for two bookings, both functions must come from `price_tools`, importing the file must print nothing, and running it must print the line. **The untouched scaffold fails** all four.

**Hints:**
1. The import goes at the top of the file, under the text. You use the file name without `.py`.
2. Call both functions inside one f-string: `{format_vnd(amount_vnd)}` and `{to_usd(amount_vnd)}`. For step 3, remember that a guarded block needs four spaces of indentation.
3. `from price_tools import format_vnd, to_usd`, then `return f"{booking_id}: {format_vnd(amount_vnd)} ({to_usd(amount_vnd)} USD)"`. At the end: `if __name__ == "__main__":` with the `print` line indented below it.

## Stage 4 — Files and errors

Quiz topics (8): what `with open(...)` guarantees; mode `"w"` on a file that exists; why `encoding="utf-8"`; the type of every value from `csv.DictReader`; what `json.load` returns for an object and for a list; which `except` to write; why a bare `except:` is dangerous; what `raise ValueError(...)` does to the caller.

### 4.1 `files_csv_json` (lesson)

**Goal:** the learner can read and write text, CSV and JSON files with the standard library.

**Sections:**
1. *Paths.* `Path("data/bookings.csv")` from `pathlib`. A relative path starts at the folder where you run the command. `.exists()`, `.name`, and `/` to join parts.
2. *Open and close.* `with open(path, encoding="utf-8") as f:` closes the file even when an error happens. Always give the encoding: names such as Nguyễn break on some systems without it.
3. *Read by line.* `for line in f:` reads one line at a time, so big files are fine. Each line ends in `\n`; use `.strip()`.
4. *Write.* Mode `"w"` replaces the file, `"a"` adds to the end. `f.write()` does not add a newline.
5. *CSV.* `csv.DictReader(f)` gives one dictionary per row. Every value is text. `csv.DictWriter` writes rows. Open CSV files with `newline=""`.
6. *JSON.* `json.load(f)` turns objects into dictionaries and arrays into lists, at any depth: `review["guest"]["country"]`. `json.dump(data, f, ensure_ascii=False, indent=2)` writes them.
7. *Common mistakes.* Opening with `"w"` to read, which empties the file. Splitting CSV lines on commas: `"6,500,000"` is one value.

**Diagram:** the same booking in three forms: a CSV line, a JSON object, and the Python dictionary each one becomes. CSV gives the text `'3'`, JSON gives the number `3`.

**Worked example:** run from the course folder.

```python
import csv
import json

with open("data/bookings.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
print(len(rows), rows[0]["booking_id"], repr(rows[0]["nights"]))

with open("data/reviews.json", encoding="utf-8") as f:
    reviews = json.load(f)
print(len(reviews), reviews[0]["guest"]["country"], repr(reviews[0]["rating"]))
```

Output:

```text
600 B0001 '3'
90 Australia 5
```

### 4.2 `read_log` (exercise)

**Goal:** read a text file line by line, count, and write a new file.

**Scaffold** `originals/stage4/read_log.py`:

```python
"""Exercise: Read the app's log

data/app.log has one line per event:

    2026-01-05 08:06:17 INFO booking saved booking=B0020

The third word is the level: INFO, WARNING or ERROR.

    count_levels(path)            returns the number of lines per level,
                                  for example {"INFO": 2, "ERROR": 1}
    save_errors(path, out_path)   writes the ERROR lines to a new file, one per
                                  line, unchanged, and returns how many it wrote

Skip empty lines.

Run it:   python exercises/stage4/read_log.py
Check it: press v in the course window.
"""


def count_levels(path):
    """Return a dictionary: level -> number of lines."""
    # TODO


def save_errors(path, out_path):
    """Copy the ERROR lines to out_path and return how many there are."""
    # TODO


if __name__ == "__main__":
    print(count_levels("data/app.log"))
```

**Solution** `solutions/stage4/read_log.py`:

```python
def count_levels(path):
    """Return a dictionary: level -> number of lines."""
    counts = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip() == "":
                continue
            level = line.split()[2]
            counts[level] = counts.get(level, 0) + 1
    return counts


def save_errors(path, out_path):
    """Copy the ERROR lines to out_path and return how many there are."""
    with open(path, encoding="utf-8") as f:
        errors = [line.strip() for line in f if line.strip() and line.split()[2] == "ERROR"]
    with open(out_path, "w", encoding="utf-8") as f:
        for line in errors:
            f.write(line + "\n")
    return len(errors)
```

**Check** `checks/stage4/test_read_log.py`:

```python
import pytest

from checks.helpers import DATA, check, load

SMALL = """2026-01-05 08:00:00 INFO booking saved booking=B0001

2026-01-05 08:01:00 ERROR payment timeout booking=B0002
2026-01-05 08:02:00 INFO no ERROR here booking=B0003
2026-01-05 08:03:00 ERROR Nguyễn Hà was charged twice booking=B0004
"""


@pytest.fixture
def small(tmp_path):
    path = tmp_path / "small.log"
    path.write_text(SMALL, encoding="utf-8")
    return path


def test_counts_in_the_app_log():
    check("count_levels('data/app.log')", load("stage4", "read_log").count_levels(DATA / "app.log"), {"INFO": 171, "WARNING": 21, "ERROR": 8})


def test_counts_with_an_empty_line(small):
    check("count_levels for a file with an empty line", load("stage4", "read_log").count_levels(small), {"INFO": 2, "ERROR": 2})


def test_save_errors(small, tmp_path):
    out = tmp_path / "errors.log"
    check("save_errors(...)", load("stage4", "read_log").save_errors(small, out), 2)
    if not out.exists():
        pytest.fail("save_errors did not write out_path")
    lines = SMALL.splitlines()
    check("the lines in the new file", out.read_text(encoding="utf-8").splitlines(), [lines[2], lines[4]])
```

**Pass or fail:** the counts must be right for the real log and a small one with an empty line, and the new file must hold exactly the ERROR lines. One INFO line contains the word ERROR in its text, so searching the whole line fails. **The untouched scaffold fails** because both functions return `None`.

**Hints:**
1. `line.split()` cuts a line into words. The level is the word at position 2. Check for an empty line before you ask for that word.
2. Use the counting pattern from Stage 2 for `count_levels`. In `save_errors`, open the second file with mode `"w"`, and add `"\n"` to each line that you write.
3. In both loops: `if line.strip() == "": continue`, then `level = line.split()[2]`. Compare `level == "ERROR"`, not `"ERROR" in line`.

### 4.3 `csv_rows` (exercise)

**Goal:** read a CSV into dictionaries with the right types.

**Scaffold** `originals/stage4/csv_rows.py`:

```python
"""Exercise: CSV to typed rows

Everything in a CSV file is text. Finish read_bookings(path): it returns a list with
one dictionary per booking, with only these keys:

    booking_id   text
    check_in     text
    nights       whole number
    amount_vnd   whole number

The first row of data/bookings.csv becomes:

    {"booking_id": "B0001", "check_in": "2026-01-18", "nights": 3, "amount_vnd": 4950000}

Run it:   python exercises/stage4/csv_rows.py
Check it: press v in the course window.
"""

import csv


def read_bookings(path):
    """Return the bookings in a CSV file as a list of dictionaries."""
    # TODO


if __name__ == "__main__":
    rows = read_bookings("data/bookings.csv")
    print(rows[0] if rows else rows)
```

**Solution** `solutions/stage4/csv_rows.py`:

```python
import csv


def read_bookings(path):
    """Return the bookings in a CSV file as a list of dictionaries."""
    with open(path, newline="", encoding="utf-8") as f:
        return [
            {
                "booking_id": row["booking_id"],
                "check_in": row["check_in"],
                "nights": int(row["nights"]),
                "amount_vnd": int(row["amount_vnd"]),
            }
            for row in csv.DictReader(f)
        ]
```

**Check** `checks/stage4/test_csv_rows.py`:

```python
from checks.helpers import DATA, check, load

FIRST = {"booking_id": "B0001", "check_in": "2026-01-18", "nights": 3, "amount_vnd": 4_950_000}


def rows(path=DATA / "bookings.csv"):
    return load("stage4", "csv_rows").read_bookings(path)


def test_first_row():
    result = rows()
    check("the first row", result[0] if result else None, FIRST)


def test_all_rows():
    result = rows()
    check("the number of rows", None if result is None else len(result), 600)
    check("the sum of nights", sum(row["nights"] for row in result), 1785)


def test_columns_in_another_order(tmp_path):
    path = tmp_path / "other.csv"
    path.write_text('amount_vnd,note,nights,check_in,booking_id\n500,"late, please call",2,2026-02-01,B9\n', encoding="utf-8")
    check("the rows of a file with other column order", rows(path), [{"booking_id": "B9", "check_in": "2026-02-01", "nights": 2, "amount_vnd": 500}])
```

**Pass or fail:** the first row, the row count and the sum of nights must be right, and a second file with other column order and a quoted comma must also work. **The untouched scaffold fails** because the function returns `None`.

**Hints:**
1. `csv.DictReader` already gives you one dictionary per row, with the column names as keys. You build a new, smaller one from each.
2. Open the file with `newline=""` and `encoding="utf-8"`. Two of the four values need `int()`.
3. Inside `with open(...) as f:`, loop `for row in csv.DictReader(f):` and append `{"booking_id": row["booking_id"], "check_in": row["check_in"], "nights": int(row["nights"]), "amount_vnd": int(row["amount_vnd"])}` to a list. Return the list after the loop.

### 4.4 `review_rows` (exercise)

**Goal:** flatten nested JSON into a CSV table.

**Scaffold** `originals/stage4/review_rows.py`:

```python
"""Exercise: Nested JSON to a flat table

data/reviews.json is a list of reviews such as:

    {"review_id": 1, "booking_id": "B0518", "rating": 5,
     "guest": {"name": "Emma Clark", "country": "Australia"},
     "tags": ["slow wifi", "friendly host"]}

    flatten(review)               returns one flat dictionary with the keys
                                  review_id, booking_id, rating, guest_name,
                                  country, tag_count
    save_reviews(json_path, csv_path)
                                  reads the JSON file, writes one CSV row per
                                  review with those six columns and a header, and
                                  returns the number of reviews

Run it:   python exercises/stage4/review_rows.py
          (it writes reviews.csv in the workspace/ folder)
Check it: press v in the course window.
"""

import csv
import json
from pathlib import Path

COLUMNS = ["review_id", "booking_id", "rating", "guest_name", "country", "tag_count"]


def flatten(review):
    """Return one review as a flat dictionary with the keys in COLUMNS."""
    # TODO


def save_reviews(json_path, csv_path):
    """Write the reviews in json_path to csv_path and return how many there are."""
    # TODO


if __name__ == "__main__":
    Path("workspace").mkdir(exist_ok=True)
    print(save_reviews("data/reviews.json", "workspace/reviews.csv"))
```

**Solution** `solutions/stage4/review_rows.py`:

```python
import csv
import json

COLUMNS = ["review_id", "booking_id", "rating", "guest_name", "country", "tag_count"]


def flatten(review):
    """Return one review as a flat dictionary with the keys in COLUMNS."""
    return {
        "review_id": review["review_id"],
        "booking_id": review["booking_id"],
        "rating": review["rating"],
        "guest_name": review["guest"]["name"],
        "country": review["guest"]["country"],
        "tag_count": len(review["tags"]),
    }


def save_reviews(json_path, csv_path):
    """Write the reviews in json_path to csv_path and return how many there are."""
    with open(json_path, encoding="utf-8") as f:
        reviews = json.load(f)
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows([flatten(review) for review in reviews])
    return len(reviews)
```

**Check** `checks/stage4/test_review_rows.py`:

```python
import csv
import json

import pytest

from checks.helpers import DATA, check, load

REVIEW = {"review_id": 7, "booking_id": "B0044", "rating": 4, "guest": {"name": "Trần Minh", "country": "Vietnam"}, "tags": ["quiet", "clean"]}
FLAT = {"review_id": 7, "booking_id": "B0044", "rating": 4, "guest_name": "Trần Minh", "country": "Vietnam", "tag_count": 2}


def read(path):
    if not path.exists():
        pytest.fail("save_reviews did not write csv_path")
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_flatten():
    check("flatten(review)", load("stage4", "review_rows").flatten(REVIEW), FLAT)


def test_save_one_review(tmp_path):
    (tmp_path / "in.json").write_text(json.dumps([REVIEW]), encoding="utf-8")
    result = load("stage4", "review_rows").save_reviews(tmp_path / "in.json", tmp_path / "out.csv")
    check("save_reviews(...)", result, 1)
    check("the CSV rows", read(tmp_path / "out.csv"), [{key: str(value) for key, value in FLAT.items()}])


def test_save_all_reviews(tmp_path):
    check("save_reviews('data/reviews.json', ...)", load("stage4", "review_rows").save_reviews(DATA / "reviews.json", tmp_path / "all.csv"), 90)
    rows = read(tmp_path / "all.csv")
    check("the number of CSV rows", len(rows), 90)
    check("the columns", list(rows[0]), list(FLAT))
```

**Pass or fail:** the flat dictionary must match, and the CSV files written from one review and from all 90 must read back correctly, accents included. **The untouched scaffold fails** because both functions return `None`.

**Hints:**
1. Write `flatten` first and test it alone. `guest` is a dictionary inside a dictionary. `tags` is a list, and you only need its length.
2. `review["guest"]["name"]` goes two levels deep. In `save_reviews`, `json.load(f)` gives the list. `csv.DictWriter(f, fieldnames=COLUMNS)` writes dictionaries.
3. In `save_reviews`: load the list, open `csv_path` with `"w"`, `newline=""` and `encoding="utf-8"`, then call `writer.writeheader()` and `writer.writerows([flatten(r) for r in reviews])`. Return `len(reviews)`.

### 4.5 `errors` (lesson)

**Goal:** the learner can catch one expected error, and raise a clear one when the input is wrong.

**Sections:**
1. *An error stops the script.* That is useful. A script that stops is better than one that loads wrong numbers.
2. *Catch what you expect.* `try:` around one line, `except ValueError:` for one kind of error. Show `int("")` and what happens next.
3. *Do not hide the rest.* A bare `except:` or `except Exception: pass` also hides typos and missing columns. Show a `KeyError` from a misspelled column that disappears.
4. *Keep the bad rows.* Put them in a list, count them, show the count. Silent loss is the worst bug in data work.
5. *Raise your own.* `raise ValueError(f"missing columns: {names}")` stops the caller with a sentence that says what to fix.
6. *Common errors.* A small table: `ValueError`, `KeyError`, `TypeError`, `FileNotFoundError`, `IndexError`, each with one line that causes it.

**Diagram:** five rows enter a `try int(...)` box. Three come out as good rows. The one with `""` drops into a `bad rows (1)` tray with its reason. A second row with a missing key goes past the tray and stops the script.

**Worked example:**

```python
rows = [{"id": "B1", "nights": "3"}, {"id": "B2", "nights": ""}, {"id": "B3", "nights": "2"}]
good, bad = [], []
for row in rows:
    try:
        nights = int(row["nights"])
    except ValueError as error:
        bad.append(row["id"])
        print(row["id"], error)
    else:
        good.append(nights)
print(good, bad)
```

Output:

```text
B2 invalid literal for int() with base 10: ''
[3, 2] ['B2']
```

### 4.6 `skip_bad_rows` (exercise)

**Goal:** catch one kind of error per row and keep the rejects.

**Scaffold** `originals/stage4/skip_bad_rows.py`:

```python
"""Exercise: Keep the good rows, collect the bad ones

Finish split_rows(rows). Each row looks like {"booking_id": "B0001", "nights": "3"}.
Return two lists:

    good   the rows whose nights is a whole number, with nights as a number:
           {"booking_id": "B0001", "nights": 3}
    bad    the other rows, unchanged

A row that has no "nights" key at all is a bug in the file, not a bad value. Do not
hide it: the KeyError must stop the function.

Run it:   python exercises/stage4/skip_bad_rows.py
Check it: press v in the course window.
"""


def split_rows(rows):
    """Return (good, bad)."""
    good = []
    bad = []
    # TODO
    return good, bad


if __name__ == "__main__":
    good, bad = split_rows([
        {"booking_id": "B0001", "nights": "3"},
        {"booking_id": "B0002", "nights": ""},
        {"booking_id": "B0003", "nights": "two"},
    ])
    print("good:", good)
    print("bad: ", bad)
```

**Solution** `solutions/stage4/skip_bad_rows.py`:

```python
def split_rows(rows):
    """Return (good, bad)."""
    good = []
    bad = []
    for row in rows:
        try:
            nights = int(row["nights"])
        except ValueError:
            bad.append(row)
        else:
            good.append({**row, "nights": nights})
    return good, bad
```

**Check** `checks/stage4/test_skip_bad_rows.py`:

```python
import csv

import pytest

from checks.helpers import DATA, check, load

ROWS = [
    {"booking_id": "B1", "nights": "3"},
    {"booking_id": "B2", "nights": ""},
    {"booking_id": "B3", "nights": "two"},
    {"booking_id": "B4", "nights": "10"},
]


def split(rows):
    return load("stage4", "skip_bad_rows").split_rows(rows)


def test_good_rows():
    check("good", split([dict(r) for r in ROWS])[0], [{"booking_id": "B1", "nights": 3}, {"booking_id": "B4", "nights": 10}])


def test_bad_rows():
    check("bad", split([dict(r) for r in ROWS])[1], [ROWS[1], ROWS[2]])


def test_missing_key_is_not_hidden():
    try:
        split([{"booking_id": "B5"}])
    except KeyError:
        return
    pytest.fail("a row without the key 'nights' must raise KeyError: catch only ValueError")


def test_raw_bookings_file():
    with open(DATA / "bookings_raw.csv", newline="", encoding="utf-8") as f:
        good, bad = split(list(csv.DictReader(f)))
    check("(good, bad) row counts for data/bookings_raw.csv", (len(good), len(bad)), (605, 15))
```

**Pass or fail:** both lists must be exact, a missing key must raise `KeyError`, and the raw bookings file must give the right counts. **The untouched scaffold fails** because both lists are empty and nothing raises.

**Hints:**
1. `int()` already knows which values are not whole numbers: it raises an error for them. Try it on `""` and `"two"` in the `python` prompt and note the name of the error.
2. Put only the conversion inside `try`. In the `except` for that one error, append the row to `bad`. In `else`, append a row with the number to `good`.
3. `try:` `nights = int(row["nights"])`, `except ValueError:` `bad.append(row)`, `else:` `good.append({**row, "nights": nights})`. `{**row, "nights": nights}` is a copy of the row with one value replaced.

### 4.7 `check_columns` (exercise)

**Goal:** stop early with a clear error when a file is not what you expect.

**Scaffold** `originals/stage4/check_columns.py`:

```python
"""Exercise: Refuse a bad file

A file with a missing column should stop the job at once, with a message that says
what is wrong. Finish read_checked(path, required):

    - If one or more required columns are missing, raise a ValueError. Its text is
      "missing columns: " and then the missing names, in the order of required,
      joined with ", ":
          missing columns: nights, status
    - If the file has a header but no rows, raise ValueError("no rows").
    - Otherwise return the rows as a list of dictionaries.

csv.DictReader(f).fieldnames is the list of column names.

Run it:   python exercises/stage4/check_columns.py
Check it: press v in the course window.
"""

import csv


def read_checked(path, required):
    """Return the rows of a CSV file, or raise ValueError when it is not usable."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        # TODO: check the columns
        rows = list(reader)
    # TODO: check that there are rows
    return rows


if __name__ == "__main__":
    print(len(read_checked("data/bookings.csv", ["booking_id", "nights"])))
    read_checked("data/listings.csv", ["city", "nights", "status"])  # should stop with your error
```

**Solution** `solutions/stage4/check_columns.py`:

```python
import csv


def read_checked(path, required):
    """Return the rows of a CSV file, or raise ValueError when it is not usable."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [name for name in required if name not in reader.fieldnames]
        if missing:
            raise ValueError(f"missing columns: {', '.join(missing)}")
        rows = list(reader)
    if not rows:
        raise ValueError("no rows")
    return rows
```

**Check** `checks/stage4/test_check_columns.py`:

```python
import pytest

from checks.helpers import DATA, check, load


def error_text(path, required):
    try:
        load("stage4", "check_columns").read_checked(path, required)
    except ValueError as error:
        return str(error)
    pytest.fail(f"read_checked should raise ValueError for required={required}")


def test_missing_columns():
    check("the error text", error_text(DATA / "listings.csv", ["status", "city", "nights", "guests", "amount_vnd"]),
          "missing columns: status, nights, guests, amount_vnd")


def test_no_rows(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("booking_id,nights\n", encoding="utf-8")
    check("the error text", error_text(path, ["booking_id"]), "no rows")


def test_good_file():
    rows = load("stage4", "check_columns").read_checked(DATA / "listings.csv", ["city"])
    check("the number of rows for a good file", len(rows), 24)
```

**Pass or fail:** the two error texts must match exactly and a good file must still return its rows. **The untouched scaffold fails** `test_missing_columns` and `test_no_rows`, because it never raises. `test_good_file` passes from the start and catches a check that is too strict.

**Hints:**
1. Collect the missing names in a list first. Raise only if that list is not empty.
2. A comprehension finds them: each name in `required` that is `not in reader.fieldnames`. `", ".join(names)` turns a list into text.
3. `missing = [name for name in required if name not in reader.fieldnames]`, then `if missing:` and `raise ValueError(f"missing columns: {', '.join(missing)}")`. After the `with` block: `if not rows: raise ValueError("no rows")`.

## Stage 5 — pandas

Quiz topics (8): what a DataFrame and a Series are; what `parse_dates` changes; why conditions use `&` with parentheses; why a chained assignment changes nothing in pandas 3; when `.loc` is needed; what `how="left"` keeps; what `validate="many_to_one"` protects from; what `errors="coerce"` does with a bad value.

### 5.1 `dataframes` (lesson)

**Goal:** the learner can load a CSV into a DataFrame, look at it, filter it and change values safely.

**Sections:**
1. *A table in one variable.* A DataFrame is a table. Each column is a Series with one type. `import pandas as pd` is the usual short name.
2. *Load and look.* `pd.read_csv(path, parse_dates=["check_in"])`, then `.shape`, `.head()`, `.dtypes`. In pandas 3 text columns show the type `str`, and a date column shows `datetime64[us]`.
3. *Whole columns at once.* `df["amount_vnd"] / df["nights"]` works on every row without a loop. `df["new"] = ...` adds a column.
4. *Filter and sort.* `df[(df["status"] == "confirmed") & (df["nights"] >= 3)]`. Use `&` and `|`, with parentheses around each condition. `df.sort_values(["amount_vnd", "booking_id"], ascending=[False, True])`.
5. *Change some rows with `.loc`.* `df.loc[condition, "column"] = value`. Two steps, `df[condition]["column"] = value`, change a temporary copy. pandas 3 shows a `ChainedAssignmentError` warning and leaves `df` as it was.
6. *The index.* The numbers on the left are labels, not positions. After a filter they have gaps. `.reset_index(drop=True)` numbers the rows again.
7. *Common mistakes.* `and` in place of `&` (`ValueError: The truth value of a Series is ambiguous`). Changing the DataFrame that a caller passed in: start with `df = df.copy()`.

**Diagram:** a five-row DataFrame. A column of True and False values stands next to it. The rows marked True move into a smaller DataFrame and keep their old index numbers.

**Worked example:** run from the course folder.

```python
import pandas as pd

bookings = pd.read_csv("data/bookings.csv", parse_dates=["check_in"])
print(bookings.shape)
long_stays = bookings[(bookings["status"] == "confirmed") & (bookings["nights"] >= 10)]
print(len(long_stays))
print(long_stays[["booking_id", "nights", "amount_vnd"]].head(3))
```

Output:

```text
(600, 8)
12
   booking_id  nights  amount_vnd
1       B0002      10    17700000
5       B0006      10     9900000
13      B0014      10     8200000
```

### 5.2 `load_frame` (exercise)

**Goal:** load a CSV with real dates and add calculated columns.

**Scaffold** `originals/stage5/load_frame.py`:

```python
"""Exercise: Load the bookings

Finish load_bookings(path). It reads a bookings CSV into a DataFrame and:

    1. turns check_in into real dates (not text)
    2. adds price_per_night: amount_vnd divided by nights
    3. adds check_out: check_in plus the number of nights

    pd.to_timedelta(df["nights"], unit="D")  turns a column of numbers into days.

Run it:   python exercises/stage5/load_frame.py
Check it: press v in the course window.
"""

import pandas as pd


def load_bookings(path):
    """Return the bookings as a DataFrame with price_per_night and check_out."""
    # TODO


if __name__ == "__main__":
    print(load_bookings("data/bookings.csv"))
```

**Solution** `solutions/stage5/load_frame.py`:

```python
import pandas as pd


def load_bookings(path):
    """Return the bookings as a DataFrame with price_per_night and check_out."""
    df = pd.read_csv(path, parse_dates=["check_in"])
    df["price_per_night"] = df["amount_vnd"] / df["nights"]
    df["check_out"] = df["check_in"] + pd.to_timedelta(df["nights"], unit="D")
    return df
```

**Check** `checks/stage5/test_load_frame.py`:

```python
import pandas as pd
import pytest

from checks.helpers import DATA, check, load


def frame(path=DATA / "bookings.csv"):
    df = load("stage5", "load_frame").load_bookings(path)
    if not isinstance(df, pd.DataFrame):
        pytest.fail(f"load_bookings should return a DataFrame, got {type(df).__name__}")
    return df


def column(df, name):
    if name not in df.columns:
        pytest.fail(f"the column {name} is missing")
    return df[name]


def test_all_rows():
    check("the number of rows", len(frame()), 600)


def test_check_in_is_a_date():
    if not pd.api.types.is_datetime64_any_dtype(column(frame(), "check_in")):
        pytest.fail("check_in is still text: use parse_dates in read_csv")


def test_price_per_night():
    check("price_per_night of the first row", float(column(frame(), "price_per_night").iloc[0]), 1_650_000.0)


def test_check_out():
    if not pd.api.types.is_datetime64_any_dtype(column(frame(), "check_out")):
        pytest.fail("check_out is not a date column: add pd.to_timedelta(...) to check_in")
    check("check_out of the first row", str(column(frame(), "check_out").iloc[0])[:10], "2026-01-21")


def test_stay_over_the_end_of_a_month(tmp_path):
    path = tmp_path / "one.csv"
    path.write_text("booking_id,check_in,nights,amount_vnd\nB1,2026-02-27,3,950\n", encoding="utf-8")
    df = frame(path)
    check("check_out for 3 nights from 2026-02-27", str(column(df, "check_out").iloc[0])[:10], "2026-03-02")
    check("price_per_night for 950 over 3 nights", float(column(df, "price_per_night").iloc[0]), 950 / 3)
```

**Pass or fail:** the frame must have 600 rows, a real date column, and two right new columns, also for a second file. **The untouched scaffold fails** because the function returns `None`.

**Hints:**
1. One line reads the file. One line per new column follows. Do not write a loop.
2. `pd.read_csv` has an argument called `parse_dates` that takes a list of column names. Dates plus a timedelta column give dates.
3. `df = pd.read_csv(path, parse_dates=["check_in"])`, then `df["price_per_night"] = df["amount_vnd"] / df["nights"]`, then `df["check_out"] = df["check_in"] + pd.to_timedelta(df["nights"], unit="D")`. Return `df`.

### 5.3 `top_stays` (exercise)

**Goal:** filter on two conditions, sort by two columns and pick columns.

**Scaffold** `originals/stage5/top_stays.py`:

```python
"""Exercise: The biggest stays

Finish top_stays(bookings, n). It returns a DataFrame with the n confirmed bookings
of 3 nights or more that have the highest amount_vnd:

    - highest amount first; for equal amounts, booking_id from A to Z
    - only the columns booking_id, nights and amount_vnd, in that order
    - the index numbered 0, 1, 2, ...

Run it:   python exercises/stage5/top_stays.py
Check it: press v in the course window.
"""

import pandas as pd


def top_stays(bookings, n=5):
    """Return the n biggest confirmed stays of 3 nights or more."""
    # TODO


if __name__ == "__main__":
    print(top_stays(pd.read_csv("data/bookings.csv")))
```

**Solution** `solutions/stage5/top_stays.py`:

```python
def top_stays(bookings, n=5):
    """Return the n biggest confirmed stays of 3 nights or more."""
    keep = (bookings["status"] == "confirmed") & (bookings["nights"] >= 3)
    ranked = bookings[keep].sort_values(["amount_vnd", "booking_id"], ascending=[False, True])
    return ranked[["booking_id", "nights", "amount_vnd"]].head(n).reset_index(drop=True)
```

**Check** `checks/stage5/test_top_stays.py`:

```python
import pandas as pd
import pytest

from checks.helpers import DATA, check, load

SMALL = pd.DataFrame({
    "booking_id": ["B5", "B4", "B3", "B2", "B1"],
    "status": ["confirmed", "confirmed", "cancelled", "confirmed", "confirmed"],
    "nights": [3, 5, 9, 2, 4],
    "amount_vnd": [700, 900, 5000, 4000, 700],
})


def result(bookings, *args):
    df = load("stage5", "top_stays").top_stays(bookings, *args)
    if not isinstance(df, pd.DataFrame):
        pytest.fail(f"top_stays should return a DataFrame, got {type(df).__name__}")
    return df


def test_filter_and_order():
    check("the booking ids for a small table", result(SMALL, 5)["booking_id"].tolist(), ["B4", "B1", "B5"])


def test_columns_and_index():
    df = result(SMALL, 2)
    check("the columns", df.columns.tolist(), ["booking_id", "nights", "amount_vnd"])
    check("the index", df.index.tolist(), [0, 1])


def test_real_bookings():
    df = result(pd.read_csv(DATA / "bookings.csv"), 3)
    check("the top 3 of data/bookings.csv", df.values.tolist(), [["B0211", 10, 18_200_000], ["B0002", 10, 17_700_000], ["B0102", 10, 16_500_000]])
    check("the number of rows without n", len(result(pd.read_csv(DATA / "bookings.csv"))), 5)
```

**Pass or fail:** ids, column order and index must match for a small table with a tie, a cancelled row and a short stay, and for the real file. **The untouched scaffold fails** because the function returns `None`.

**Hints:**
1. Four steps in this order: filter, sort, pick the columns, take the first `n`. Print the result after each step.
2. Put parentheses around each condition and join them with `&`. `sort_values` takes a list of columns and a list for `ascending`. Two pairs of brackets pick several columns: `df[["a", "b"]]`.
3. `ranked = bookings[(bookings["status"] == "confirmed") & (bookings["nights"] >= 3)].sort_values(["amount_vnd", "booking_id"], ascending=[False, True])`. Then `ranked[["booking_id", "nights", "amount_vnd"]].head(n).reset_index(drop=True)`.

### 5.4 `change_with_loc` (exercise)

**Goal:** see that a chained assignment does nothing, and replace it with `.loc`.

**Scaffold** `originals/stage5/change_with_loc.py`:

```python
"""Exercise: The change that does nothing

zero_cancelled should set amount_vnd to 0 for each cancelled booking. Run this file:
pandas prints a ChainedAssignmentError warning, and the amounts do not change.

    1. Fix the marked line with .loc.
    2. The caller's table must not change: work on a copy of it.

Run it:   python exercises/stage5/change_with_loc.py
Check it: press v in the course window.
"""

import pandas as pd


def zero_cancelled(bookings):
    """Return a copy of bookings where cancelled rows have amount_vnd 0."""
    result = bookings
    result[result["status"] == "cancelled"]["amount_vnd"] = 0  # TODO: this changes nothing
    return result


if __name__ == "__main__":
    table = pd.DataFrame({"status": ["confirmed", "cancelled"], "amount_vnd": [900, 500]})
    print(zero_cancelled(table))
    print("the caller's table:")
    print(table)
```

**Solution** `solutions/stage5/change_with_loc.py`:

```python
def zero_cancelled(bookings):
    """Return a copy of bookings where cancelled rows have amount_vnd 0."""
    result = bookings.copy()
    result.loc[result["status"] == "cancelled", "amount_vnd"] = 0
    return result
```

**Check** `checks/stage5/test_change_with_loc.py`:

```python
import pandas as pd

from checks.helpers import DATA, check, load


def small():
    return pd.DataFrame({"status": ["confirmed", "cancelled", "pending", "cancelled"], "amount_vnd": [900, 500, 300, 100]})


def test_cancelled_rows_become_zero():
    result = load("stage5", "change_with_loc").zero_cancelled(small())
    check("amount_vnd after the call", result["amount_vnd"].tolist(), [900, 0, 300, 0])


def test_the_callers_table_is_unchanged():
    table = small()
    result = load("stage5", "change_with_loc").zero_cancelled(table)
    check("the sum in the returned table", int(result["amount_vnd"].sum()), 1200)
    check("amount_vnd in the caller's table", table["amount_vnd"].tolist(), [900, 500, 300, 100])


def test_real_bookings():
    result = load("stage5", "change_with_loc").zero_cancelled(pd.read_csv(DATA / "bookings.csv"))
    check("the new total of data/bookings.csv", int(result["amount_vnd"].sum()), 1_619_590_000)
```

**Pass or fail:** the returned table must have zeros in the cancelled rows only, and the table passed in must keep its values. **The untouched scaffold fails** all three, because the chained assignment changes nothing.

**Hints:**
1. The marked line does two steps: pick rows, then set a column on what came out. The second step works on a temporary table. You need one step that names the rows and the column together.
2. The form is `table.loc[rows, "column"] = value`. The rows part is the same condition as before. For the second task, look at the first line of the function.
3. `result = bookings.copy()`, then `result.loc[result["status"] == "cancelled", "amount_vnd"] = 0`.

### 5.5 `joins_and_groups` (lesson)

**Goal:** the learner can join two DataFrames and summarise the result per group.

**Sections:**
1. *From SQL to pandas.* A table of pairs: `WHERE` and a filter, `JOIN` and `.merge()`, `GROUP BY` and `.groupby()`, `ORDER BY` and `.sort_values()`.
2. *`merge`.* `bookings.merge(listings, on="listing_id", how="left")` keeps every booking. The default, `how="inner"`, drops bookings without a match.
3. *Guard the join.* If a listing appears twice, its bookings appear twice and revenue grows. `validate="many_to_one"` raises a `MergeError` when that happens. Compare the row count before and after.
4. *`groupby` and `agg`.* `df.groupby("city", as_index=False).agg(stays=("booking_id", "count"), revenue_vnd=("amount_vnd", "sum"))`. Name of the new column on the left, column and function on the right.
5. *Common mistakes.* Without `as_index=False` the group becomes the index, not a column. Filtering after the sum instead of before.

**Diagram:** three bookings and two listings joined on `listing_id`. Arrows go from the joined rows into two group boxes, Hue and Hanoi, and out as two result rows.

**Worked example:**

```python
import pandas as pd

bookings = pd.DataFrame({"booking_id": ["B1", "B2", "B3"], "listing_id": ["L1", "L2", "L1"], "amount_vnd": [900, 400, 600]})
listings = pd.DataFrame({"listing_id": ["L1", "L2"], "city": ["Hue", "Hanoi"]})
joined = bookings.merge(listings, on="listing_id", how="left", validate="many_to_one")
print(joined.groupby("city", as_index=False).agg(stays=("booking_id", "count"), revenue_vnd=("amount_vnd", "sum")))
```

Output:

```text
    city  stays  revenue_vnd
0  Hanoi      1          400
1    Hue      2         1500
```

### 5.6 `revenue_by_city` (exercise)

**Goal:** join, filter, group and sort in one function.

**Scaffold** `originals/stage5/revenue_by_city.py`:

```python
"""Exercise: Revenue per city

bookings has listing_id but no city. listings has listing_id and city.

Finish revenue_by_city(bookings, listings). It counts only confirmed bookings and
returns a DataFrame with one row per city and these columns:

    city, stays, revenue_vnd

Highest revenue first, with the index numbered 0, 1, 2, ...

If a listing_id appears twice in listings, every one of its bookings would count
twice. Pass validate="many_to_one" to merge, so pandas raises an error instead.

Run it:   python exercises/stage5/revenue_by_city.py
Check it: press v in the course window.
"""

import pandas as pd


def revenue_by_city(bookings, listings):
    """Return stays and revenue per city, for confirmed bookings."""
    # TODO


if __name__ == "__main__":
    print(revenue_by_city(pd.read_csv("data/bookings.csv"), pd.read_csv("data/listings.csv")))
```

**Solution** `solutions/stage5/revenue_by_city.py`:

```python
def revenue_by_city(bookings, listings):
    """Return stays and revenue per city, for confirmed bookings."""
    confirmed = bookings[bookings["status"] == "confirmed"]
    joined = confirmed.merge(listings, on="listing_id", how="left", validate="many_to_one")
    totals = joined.groupby("city", as_index=False).agg(stays=("booking_id", "count"), revenue_vnd=("amount_vnd", "sum"))
    return totals.sort_values("revenue_vnd", ascending=False).reset_index(drop=True)
```

**Check** `checks/stage5/test_revenue_by_city.py`:

```python
import pandas as pd
import pytest

from checks.helpers import DATA, check, load

BOOKINGS = pd.DataFrame({
    "booking_id": ["B1", "B2", "B3", "B4"], "listing_id": ["L1", "L2", "L1", "L2"],
    "status": ["confirmed", "confirmed", "confirmed", "cancelled"], "amount_vnd": [100, 700, 200, 9000],
})
LISTINGS = pd.DataFrame({"listing_id": ["L1", "L2"], "city": ["Hue", "Hanoi"]})


def result(bookings, listings):
    df = load("stage5", "revenue_by_city").revenue_by_city(bookings, listings)
    if not isinstance(df, pd.DataFrame):
        pytest.fail(f"revenue_by_city should return a DataFrame, got {type(df).__name__}")
    return df


def test_columns_and_index():
    df = result(BOOKINGS, LISTINGS)
    check("the columns", df.columns.tolist(), ["city", "stays", "revenue_vnd"])
    check("the index", df.index.tolist(), [0, 1])


def test_small_tables():
    check("the rows for a small table", result(BOOKINGS, LISTINGS).values.tolist(), [["Hanoi", 1, 700], ["Hue", 2, 300]])


def test_real_tables():
    df = result(pd.read_csv(DATA / "bookings.csv"), pd.read_csv(DATA / "listings.csv"))
    check("the first two rows for the course data", df.head(2).values.tolist(), [["Da Nang", 114, 367_880_000], ["Hoi An", 82, 324_400_000]])
    check("the total revenue", int(df["revenue_vnd"].sum()), 1_427_240_000)


def test_duplicate_listing_is_refused():
    twice = pd.concat([LISTINGS, LISTINGS.head(1)])
    try:
        load("stage5", "revenue_by_city").revenue_by_city(BOOKINGS, twice)
    except pd.errors.MergeError:
        return
    pytest.fail('a listing that appears twice must raise MergeError: add validate="many_to_one" to merge')
```

**Pass or fail:** columns, order and values must match for a small case and for the real files, and a repeated listing must raise `MergeError`. **The untouched scaffold fails** because the function returns `None` and raises nothing.

**Hints:**
1. Write it as four steps with one variable each: filter, merge, group, sort. It is the same order as the SQL you would write.
2. `merge` needs `on="listing_id"` and the `validate` argument. `agg` takes `new_name=("column", "function")` pairs.
3. `joined = confirmed.merge(listings, on="listing_id", how="left", validate="many_to_one")`. Then `joined.groupby("city", as_index=False).agg(stays=("booking_id", "count"), revenue_vnd=("amount_vnd", "sum"))`. Then sort and `reset_index(drop=True)`.

### 5.7 `cleaning` (lesson)

**Goal:** the learner can find and repair the five usual problems in a raw file, and say how many rows each step removed.

**Sections:**
1. *Look first.* `df.dtypes`, `df["status"].value_counts()`, `df.isna().sum()`, `df.duplicated().sum()`. One bad value turns a whole number column into text.
2. *Repeated rows.* `drop_duplicates()` removes rows that are equal in every column.
3. *Messy text.* `.str` runs a string method on every row: `df["status"].str.strip().str.lower()`.
4. *Numbers stored as text.* `pd.to_numeric(df["amount_vnd"].str.replace(",", ""))`. With `errors="coerce"`, a value that is not a number becomes a missing value.
5. *Dates.* `pd.to_datetime(df["check_in"], format="%Y-%m-%d", errors="coerce")`. A bad date becomes `NaT`, the missing value for dates.
6. *Missing values.* `dropna(subset=["nights", "check_in"])` removes the rows, `fillna(value)` fills them. Which one is right is a business question. A column with missing numbers is `float64`; use `.astype("int64")` after you remove them.
7. *Count what you drop.* Print the row count after each step. `errors="coerce"` without a count hides problems.

**Diagram:** a funnel for `bookings_raw.csv`: 620 rows, minus 20 repeated rows, minus 15 without nights, minus 8 without a date, 577 clean rows.

**Worked example:** run from the course folder.

```python
import pandas as pd

raw = pd.read_csv("data/bookings_raw.csv")
print(len(raw), raw.duplicated().sum(), raw["nights"].isna().sum())
print(raw["amount_vnd"].head(3).tolist())
print(sorted(raw["status"].unique()))
print(pd.to_datetime(pd.Series(["2026-05-23", "not given"]), format="%Y-%m-%d", errors="coerce").tolist())
```

Output:

```text
620 20 15
['6500000', '830000', '3300000']
[' Confirmed', 'CANCELLED', 'CONFIRMED', 'PENDING', 'cancelled', 'confirmed', 'confirmed ', 'pending']
[Timestamp('2026-05-23 00:00:00'), NaT]
```

### 5.8 `clean_bookings` (exercise)

**Goal:** turn a raw table into a clean one with a fixed set of steps.

**Scaffold** `originals/stage5/clean_bookings.py`:

```python
"""Exercise: Clean the raw bookings

data/bookings_raw.csv has repeated rows, messy statuses, amounts with commas, empty
nights and dates that are not dates. Finish clean_bookings(raw). In the result:

    1. rows that are equal in every column appear once
    2. status has no spaces at the ends and is in lowercase
    3. amount_vnd is a whole number ("6,500,000" becomes 6500000)
    4. check_in is a real date
    5. rows without nights, or without a usable check_in, are gone
    6. nights is a whole number type (int64), not a decimal

Do not change the raw table.

Run it:   python exercises/stage5/clean_bookings.py
Check it: press v in the course window.
"""

import pandas as pd


def clean_bookings(raw):
    """Return a clean copy of the raw bookings."""
    # TODO


if __name__ == "__main__":
    clean = clean_bookings(pd.read_csv("data/bookings_raw.csv"))
    print(clean)
    print(clean.dtypes)
```

**Solution** `solutions/stage5/clean_bookings.py`:

```python
import pandas as pd


def clean_bookings(raw):
    """Return a clean copy of the raw bookings."""
    df = raw.drop_duplicates().copy()
    df["status"] = df["status"].str.strip().str.lower()
    df["amount_vnd"] = pd.to_numeric(df["amount_vnd"].str.replace(",", ""))
    df["check_in"] = pd.to_datetime(df["check_in"], format="%Y-%m-%d", errors="coerce")
    df = df.dropna(subset=["nights", "check_in"])
    df["nights"] = df["nights"].astype("int64")
    return df
```

**Check** `checks/stage5/test_clean_bookings.py`:

```python
import pandas as pd
import pytest

from checks.helpers import DATA, check, load


def clean():
    df = load("stage5", "clean_bookings").clean_bookings(pd.read_csv(DATA / "bookings_raw.csv"))
    if not isinstance(df, pd.DataFrame):
        pytest.fail(f"clean_bookings should return a DataFrame, got {type(df).__name__}")
    return df


def test_row_count():
    check("the number of clean rows", len(clean()), 577)


def test_status():
    check("the different statuses", sorted(clean()["status"].unique()), ["cancelled", "confirmed", "pending"])


def test_amount_is_a_number():
    amounts = clean()["amount_vnd"]
    if not pd.api.types.is_numeric_dtype(amounts):
        pytest.fail(f"amount_vnd has type {amounts.dtype}: remove the commas, then use pd.to_numeric")
    if not pd.api.types.is_integer_dtype(amounts):
        pytest.fail(f"amount_vnd has type {amounts.dtype}, not a whole number type: remove the commas before pd.to_numeric")
    check("the sum of amount_vnd", int(amounts.sum()), 1_845_210_000)


def test_dates_and_nights():
    df = clean()
    if not pd.api.types.is_datetime64_any_dtype(df["check_in"]):
        pytest.fail("check_in is not a date column: use pd.to_datetime")
    check("the type of nights", str(df["nights"].dtype), "int64")


def test_raw_table_is_unchanged():
    raw = pd.read_csv(DATA / "bookings_raw.csv")
    before = raw.copy()
    result = load("stage5", "clean_bookings").clean_bookings(raw)
    check("the clean table is a new DataFrame", isinstance(result, pd.DataFrame) and result is not raw, True)
    check("the raw table is the same as before", raw.equals(before), True)
```

**Pass or fail:** the row count, the statuses, the sum of the amounts and the column types must be right, and the raw table must not change. **The untouched scaffold fails** because the function returns `None`.

**Hints:**
1. Follow the numbered list from top to bottom, one line per step. Print `len(df)` after steps 1 and 5: you should see 600 and then 577.
2. The tools are all in the lesson: `drop_duplicates`, `.str.strip().str.lower()`, `.str.replace(",", "")` inside `pd.to_numeric`, `pd.to_datetime` with `errors="coerce"`, `dropna(subset=[...])`, `astype("int64")`.
3. Start with `df = raw.drop_duplicates().copy()`. The two harder lines are `df["check_in"] = pd.to_datetime(df["check_in"], format="%Y-%m-%d", errors="coerce")` and `df = df.dropna(subset=["nights", "check_in"])`. Change the type of `nights` after that.

## Stage 6 — DuckDB from Python

Quiz topics (8): what DuckDB needs to run (no server); how DuckDB can read a DataFrame by its variable name; why values go in `params` and not in an f-string; `.fetchall()` against `.df()`; an in-memory connection against a file; what `CREATE OR REPLACE TABLE` does on the second run; what `with duckdb.connect(...)` closes; why Parquet and not CSV.

### 6.1 `duckdb_in_python` (lesson)

**Goal:** the learner can run SQL on files and DataFrames from Python and pass values safely.

**Sections:**
1. *A database inside your script.* DuckDB is a library. No server and no password. `import duckdb`, then `duckdb.sql("SELECT ...")`.
2. *Query a file.* `FROM 'data/bookings.csv'` works. DuckDB finds the column types by itself.
3. *Query a DataFrame.* Use the name of the Python variable as the table name: `FROM bookings`.
4. *Get the result.* `.fetchall()` gives a list of tuples, `.df()` a DataFrame, `print(...)` a small table. In DuckDB 2.0 the result of `duckdb.sql` has no `.fetchone()`: use `.fetchall()[0]`.
5. *Pass values with parameters.* `duckdb.sql("... WHERE city = $city", params={"city": city})`. An f-string breaks on `O'Hara`, and lets a stranger's text change your query. This is called SQL injection.
6. *Types on the way back.* `SUM` of whole numbers comes back as `float64` in `.df()`. Write `SUM(amount_vnd)::BIGINT` to keep whole numbers.
7. *SQL or pandas?* SQL for joins and totals. pandas for steps that need Python. Mixing them is normal.
8. *Common mistakes.* A list of them at the end of the page.

**Diagram:** one Python script in the middle with DuckDB inside it. Arrows go in from a CSV file, a Parquet file and a DataFrame. Arrows go out to a list of tuples, a DataFrame and a file.

**Worked example:** run from the course folder.

```python
import duckdb

sql = """
    SELECT city, COUNT(*) AS listings
    FROM 'data/listings.csv'
    WHERE price_vnd > $price
    GROUP BY city
    ORDER BY listings DESC, city
"""
result = duckdb.sql(sql, params={"price": 1_000_000})
print(result.fetchall())
print(result.df())
```

Output:

```text
[('Da Nang', 2), ('Hanoi', 2), ('Hoi An', 2), ('Sa Pa', 2), ('Hue', 1)]
      city  listings
0  Da Nang         2
1    Hanoi         2
2   Hoi An         2
3    Sa Pa         2
4      Hue         1
```

### 6.2 `query_csv` (exercise)

**Goal:** run a join on two CSV files with a parameter.

**Scaffold** `originals/stage6/query_csv.py`:

```python
"""Exercise: SQL on CSV files

Finish the SQL text. city_revenue(city) returns the total amount_vnd of the confirmed
bookings in one city, as a whole number. A city without bookings gives 0.

    - data/bookings.csv has listing_id, status and amount_vnd
    - data/listings.csv has listing_id and city
    - write the city as $city in the SQL. Do not use an f-string.
    - COALESCE(SUM(...), 0) gives 0 when there are no rows

Run it:   python exercises/stage6/query_csv.py
Check it: press v in the course window.
"""

import duckdb

SQL = """
    SELECT 0
"""  # TODO: write the query


def city_revenue(city):
    """Return the confirmed revenue of one city in VND."""
    rows = duckdb.sql(SQL, params={"city": city}).fetchall()
    return int(rows[0][0])


if __name__ == "__main__":
    print(city_revenue("Hanoi"))
```

**Solution** `solutions/stage6/query_csv.py`:

```python
import duckdb

SQL = """
    SELECT COALESCE(SUM(b.amount_vnd), 0)
    FROM 'data/bookings.csv' AS b
    JOIN 'data/listings.csv' AS l ON l.listing_id = b.listing_id
    WHERE b.status = 'confirmed' AND l.city = $city
"""


def city_revenue(city):
    """Return the confirmed revenue of one city in VND."""
    rows = duckdb.sql(SQL, params={"city": city}).fetchall()
    return int(rows[0][0])
```

**Check** `checks/stage6/test_query_csv.py`:

```python
from checks.helpers import check, load


def test_hanoi():
    check("city_revenue('Hanoi')", load("stage6", "query_csv").city_revenue("Hanoi"), 274_400_000)


def test_sa_pa():
    check("city_revenue('Sa Pa')", load("stage6", "query_csv").city_revenue("Sa Pa"), 221_680_000)


def test_a_name_with_a_quote():
    check('city_revenue("O\'Hara")', load("stage6", "query_csv").city_revenue("O'Hara"), 0)
```

The checks run from the course folder, so the relative paths work.

**Pass or fail:** the revenue must be right for two cities, and a name that contains a quote must give 0 without an error. **The untouched scaffold fails** at the parameter: the query has no `$city`, so DuckDB raises an error.

**Hints:**
1. Write the query with a fixed city first, as you would in any SQL tool. When it works, put `$city` in its place, without quotes around it.
2. Join the two files on `listing_id`. You need two conditions in `WHERE`: the status and the city.
3. `FROM 'data/bookings.csv' AS b JOIN 'data/listings.csv' AS l ON l.listing_id = b.listing_id WHERE b.status = 'confirmed' AND l.city = $city`, with `SELECT COALESCE(SUM(b.amount_vnd), 0)` above it.

### 6.3 `query_frame` (exercise)

**Goal:** run SQL on a DataFrame and return a DataFrame.

**Scaffold** `originals/stage6/query_frame.py`:

```python
"""Exercise: SQL on a DataFrame

bookings is a pandas DataFrame. Inside the function, DuckDB can read it by its name:
FROM bookings.

Finish monthly_revenue(bookings). It returns a DataFrame with one row per month, from
the first month to the last, for confirmed bookings only:

    month         text such as "2026-01"      strftime(check_in, '%Y-%m')
    stays         the number of bookings
    revenue_vnd   the sum of amount_vnd as a whole number: SUM(amount_vnd)::BIGINT

Run it:   python exercises/stage6/query_frame.py
Check it: press v in the course window.
"""

import duckdb
import pandas as pd


def monthly_revenue(bookings):
    """Return stays and revenue per month as a DataFrame."""
    # TODO


if __name__ == "__main__":
    print(monthly_revenue(pd.read_csv("data/bookings.csv", parse_dates=["check_in"])))
```

**Solution** `solutions/stage6/query_frame.py`:

```python
import duckdb


def monthly_revenue(bookings):
    """Return stays and revenue per month as a DataFrame."""
    return duckdb.sql("""
        SELECT strftime(check_in, '%Y-%m') AS month, COUNT(*) AS stays, SUM(amount_vnd)::BIGINT AS revenue_vnd
        FROM bookings
        WHERE status = 'confirmed'
        GROUP BY month
        ORDER BY month
    """).df()
```

**Check** `checks/stage6/test_query_frame.py`:

```python
import pandas as pd
import pytest

from checks.helpers import DATA, check, load


def result(bookings):
    df = load("stage6", "query_frame").monthly_revenue(bookings)
    if not isinstance(df, pd.DataFrame):
        pytest.fail(f"monthly_revenue should return a DataFrame, got {type(df).__name__}: end with .df()")
    return df


def test_small_table():
    small = pd.DataFrame({
        "check_in": pd.to_datetime(["2026-02-10", "2026-01-31", "2026-02-01", "2026-02-02"]),
        "status": ["confirmed", "confirmed", "confirmed", "pending"], "amount_vnd": [5, 7, 10, 900],
    })
    check("the rows for a small table", result(small).values.tolist(), [["2026-01", 1, 7], ["2026-02", 2, 15]])


def test_real_bookings():
    df = result(pd.read_csv(DATA / "bookings.csv", parse_dates=["check_in"]))
    check("the columns", df.columns.tolist(), ["month", "stays", "revenue_vnd"])
    check("the months", df["month"].tolist(), ["2026-01", "2026-02", "2026-03", "2026-04", "2026-05", "2026-06"])
    check("the first row", df.values.tolist()[0], ["2026-01", 72, 222_020_000])


def test_revenue_is_a_whole_number_type():
    df = result(pd.read_csv(DATA / "bookings.csv", parse_dates=["check_in"]))
    check("the type of revenue_vnd", str(df["revenue_vnd"].dtype), "int64")
```

**Pass or fail:** rows, order, columns and the number type must match for a small table and for the real one. **The untouched scaffold fails** because the function returns `None`.

**Hints:**
1. The function is one `duckdb.sql(...)` call with a longer SQL text, and something at the end that turns the result into a DataFrame.
2. Use triple quotes for SQL over several lines. Group and order by the month. The table name is the name of the function's parameter.
3. `return duckdb.sql("""SELECT strftime(check_in, '%Y-%m') AS month, COUNT(*) AS stays, SUM(amount_vnd)::BIGINT AS revenue_vnd FROM bookings WHERE status = 'confirmed' GROUP BY month ORDER BY month""").df()`.

### 6.4 `database_files` (lesson)

**Goal:** the learner can store tables in a database file, load them again without duplicates, and export Parquet.

**Sections:**
1. *Memory or file.* `duckdb.sql(...)` works in memory: everything is gone when the script ends. `duckdb.connect("workspace/homestay.duckdb")` keeps the tables in a file.
2. *Close the connection.* `with duckdb.connect(path) as con:` closes it for you. While one program has the file open for writing, a second one gets `Could not set lock on file`.
3. *Run statements.* `con.execute(sql, params)` for statements that change data. Finish every query with `.fetchall()` or `.df()`. Stopping half way with `.fetchone()` leaves the connection busy, and the next `con.sql` raises `ResourceInUseException`.
4. *Scripts run twice.* `INSERT` alone adds the same rows again on the second run. `CREATE OR REPLACE TABLE ... AS SELECT` always ends in the same state. The word for this is idempotent.
5. *Parquet.* A file format that stores columns with their types, compressed. `COPY (SELECT ...) TO 'file.parquet' (FORMAT parquet)`. Read it back with `FROM 'file.parquet'`. pandas, Spark and cloud warehouses read it too.
6. *Common mistakes.* Committing the `.duckdb` file to git. Keeping a DuckDB window open on the file while the script runs.

**Diagram:** the same load script run twice. With `INSERT` the table grows from 600 to 1,200 rows. With `CREATE OR REPLACE` it stays at 600.

**Worked example:**

```python
import duckdb

with duckdb.connect() as con:
    for _ in range(2):
        con.execute("CREATE OR REPLACE TABLE listings AS SELECT * FROM 'data/listings.csv'")
    print(con.sql("SELECT COUNT(*) FROM listings").fetchall())
    con.execute("INSERT INTO listings SELECT * FROM 'data/listings.csv'")
    print(con.sql("SELECT COUNT(*) FROM listings").fetchall())
```

Output:

```text
[(24,)]
[(48,)]
```

### 6.5 `load_table` (exercise)

**Goal:** load a CSV into a database file so that running it twice is safe.

**Scaffold** `originals/stage6/load_table.py`:

```python
"""Exercise: Load a table you can load again

Finish load_bookings(csv_path, db_path). It:

    1. opens the database file db_path and closes it again at the end
    2. creates the table bookings from the CSV file, with all its columns.
       If the table is already there, it is replaced.
    3. returns the number of rows in the table

Running it twice must give the same table, not twice the rows.
FROM read_csv($path) reads the file whose name is in the parameter path.

Run it:   python exercises/stage6/load_table.py
          (it writes homestay.duckdb in the workspace/ folder)
Check it: press v in the course window.
"""

from pathlib import Path

import duckdb


def load_bookings(csv_path, db_path):
    """Load the CSV file into the table bookings and return its row count."""
    # TODO


if __name__ == "__main__":
    Path("workspace").mkdir(exist_ok=True)
    print(load_bookings("data/bookings.csv", "workspace/homestay.duckdb"))
```

**Solution** `solutions/stage6/load_table.py`:

```python
import duckdb


def load_bookings(csv_path, db_path):
    """Load the CSV file into the table bookings and return its row count."""
    with duckdb.connect(db_path) as con:
        con.execute("CREATE OR REPLACE TABLE bookings AS SELECT * FROM read_csv($path)", {"path": str(csv_path)})
        return con.execute("SELECT COUNT(*) FROM bookings").fetchall()[0][0]
```

**Check** `checks/stage6/test_load_table.py`:

```python
import duckdb
import pytest

from checks.helpers import DATA, check, load


def query(db, sql):
    try:
        with duckdb.connect(db, read_only=True) as con:  # read_only fails while the learner's connection is still open
            return con.execute(sql).fetchall()
    except duckdb.ConnectionException:
        pytest.fail("the database is still open: use `with duckdb.connect(db_path) as con:`")
    except (duckdb.IOException, duckdb.CatalogException):
        pytest.fail("no table called bookings in the database file db_path")


def test_loads_the_rows(tmp_path):
    db = str(tmp_path / "a.duckdb")
    check("load_bookings(...)", load("stage6", "load_table").load_bookings(str(DATA / "bookings.csv"), db), 600)
    check("the sum of amount_vnd in the table", int(query(db, "SELECT SUM(amount_vnd) FROM bookings")[0][0]), 1_911_200_000)


def test_second_run_changes_nothing(tmp_path):
    db, load_bookings = str(tmp_path / "a.duckdb"), load("stage6", "load_table").load_bookings
    load_bookings(str(DATA / "bookings.csv"), db)
    check("the row count after the second run", load_bookings(str(DATA / "bookings.csv"), db), 600)
    check("the rows in the table", query(db, "SELECT COUNT(*) FROM bookings"), [(600,)])


def test_new_file_replaces_the_old_rows(tmp_path):
    db, load_bookings = str(tmp_path / "a.duckdb"), load("stage6", "load_table").load_bookings
    load_bookings(str(DATA / "bookings.csv"), db)
    small = tmp_path / "small.csv"
    small.write_text("booking_id,nights\nB1,2\nB2,3\n", encoding="utf-8")
    check("the row count for a file with 2 rows", load_bookings(str(small), db), 2)
    check("the rows in the table", query(db, "SELECT booking_id, nights FROM bookings ORDER BY 1"), [("B1", 2), ("B2", 3)])
```

**Pass or fail:** the function must return the row count, the table must hold the same data after one and two runs, and a second file must replace the first. A connection that is still open after the call, for example in a global variable, also fails. **The untouched scaffold fails** because the function returns `None`.

**Hints:**
1. Three parts inside one `with` block: connect, create, count.
2. The statement starts with `CREATE OR REPLACE TABLE bookings AS SELECT * FROM`. Pass the path as a parameter in the second argument of `con.execute`. The count comes back as a list with one tuple.
3. `con.execute("CREATE OR REPLACE TABLE bookings AS SELECT * FROM read_csv($path)", {"path": csv_path})`. Then `return con.execute("SELECT COUNT(*) FROM bookings").fetchall()[0][0]`. Both lines go inside `with duckdb.connect(db_path) as con:`.

### 6.6 `export_parquet` (exercise)

**Goal:** export the result of a query to a Parquet file.

**Scaffold** `originals/stage6/export_parquet.py`:

```python
"""Exercise: Export one month to Parquet

db_path is a database file with the table bookings. Finish
export_month(db_path, month, out_path). It writes the confirmed bookings with a
check_in in that month ("2026-03") to a Parquet file, ordered by booking_id, with
these columns:

    booking_id, check_in, nights, amount_vnd

It returns the number of rows in the file.
COPY ( your query ) TO $out (FORMAT parquet) writes the file. $out and $month are
parameters.

Do load_table first and run it: it makes workspace/homestay.duckdb.

Run it:   python exercises/stage6/export_parquet.py
Check it: press v in the course window.
"""

import duckdb


def export_month(db_path, month, out_path):
    """Write one month of confirmed bookings to out_path and return the row count."""
    # TODO


if __name__ == "__main__":
    print(export_month("workspace/homestay.duckdb", "2026-03", "workspace/bookings_2026-03.parquet"))
```

**Solution** `solutions/stage6/export_parquet.py`:

```python
import duckdb


def export_month(db_path, month, out_path):
    """Write one month of confirmed bookings to out_path and return the row count."""
    with duckdb.connect(db_path) as con:
        con.execute(
            """
            COPY (
                SELECT booking_id, check_in, nights, amount_vnd
                FROM bookings
                WHERE status = 'confirmed' AND strftime(check_in, '%Y-%m') = $month
                ORDER BY booking_id
            ) TO $out (FORMAT parquet)
            """,
            {"month": month, "out": out_path},
        )
        return con.execute("SELECT COUNT(*) FROM read_parquet($out)", {"out": out_path}).fetchall()[0][0]
```

**Check** `checks/stage6/test_export_parquet.py`:

```python
import duckdb
import pytest

from checks.helpers import DATA, check, load


@pytest.fixture
def db(tmp_path):
    path = str(tmp_path / "homestay.duckdb")
    with duckdb.connect(path) as con:
        con.execute("CREATE TABLE bookings AS SELECT * FROM read_csv($path) ORDER BY booking_id DESC", {"path": str(DATA / "bookings.csv")})
    return path


def export(db, month, tmp_path):
    out = tmp_path / f"{month}.parquet"
    count = load("stage6", "export_parquet").export_month(db, month, str(out))
    if not out.exists():
        pytest.fail("export_month did not write out_path")
    if out.read_bytes()[:4] != b"PAR1":
        pytest.fail("out_path is not a Parquet file: add (FORMAT parquet) to COPY")
    return count, duckdb.sql("SELECT * FROM read_parquet($out)", params={"out": str(out)})


def test_march(db, tmp_path):
    count, table = export(db, "2026-03", tmp_path)
    check("the returned count for 2026-03", count, 78)
    check("the rows in the file", len(table.fetchall()), 78)


def test_columns_and_order(db, tmp_path):
    table = export(db, "2026-06", tmp_path)[1]
    check("the columns", table.columns, ["booking_id", "check_in", "nights", "amount_vnd"])
    ids = [row[0] for row in table.fetchall()]
    check("the rows are in order of booking_id", ids == sorted(ids), True)
    check("the number of rows for 2026-06", len(ids), 80)


def test_month_without_bookings(db, tmp_path):
    check("the returned count for 2027-01", export(db, "2027-01", tmp_path)[0], 0)
```

**Pass or fail:** the file must be a real Parquet file with the four columns, in order, with the right rows for two months, and an empty month must give 0. **The untouched scaffold fails** because no file is written.

**Hints:**
1. Write the `SELECT` first and print its result for one month. Then wrap it in `COPY ( ... ) TO ...`.
2. The month filter is `strftime(check_in, '%Y-%m') = $month`. Pass both parameters in one dictionary. Count the rows by reading the new file.
3. `COPY (SELECT booking_id, check_in, nights, amount_vnd FROM bookings WHERE status = 'confirmed' AND strftime(check_in, '%Y-%m') = $month ORDER BY booking_id) TO $out (FORMAT parquet)` with `{"month": month, "out": out_path}`. Then `SELECT COUNT(*) FROM read_parquet($out)`.

## Stage 7 — HTTP APIs

Quiz topics (8): the parts of a URL; what status 200, 404, 401 and 503 mean; why every request needs a `timeout`; what `raise_for_status()` does; `params=` against building the URL by hand; where a token belongs (and where not); how you know there is another page; which errors are worth a retry.

Start every page of this stage with one line: the practice API runs on your own computer. Open a third tab, run `cd ~/learn_python`, `source .venv/bin/activate` and `python tools/stub_api.py`, and leave it running. The checks start their own copy.

### 7.1 `http_requests` (lesson)

**Goal:** the learner can send a GET request, read the JSON answer and handle a failed one.

**Sections:**
1. *What an API is.* A program that answers requests over HTTP. The URL has parts: `http://` the protocol, `127.0.0.1` the computer, `8642` the port, `/bookings` the path, `?page=2` the parameters. You send a method and a URL; you get a status code and a body, usually JSON.
2. *Look at one first.* `curl -i http://127.0.0.1:8642/listings/L01` shows the status line, the headers and the JSON.
3. *The same in Python.* `requests.get(url, params={"page": 2}, timeout=10)`. `params` builds the part after `?`. `response.json()` gives dictionaries and lists.
4. *Status codes.* 2xx worked, 4xx your request is wrong, 5xx the server has a problem. `response.raise_for_status()` turns 4xx and 5xx into an `HTTPError`. Without it, an error page is treated as data.
5. *Always set a timeout.* Without one, `requests` can wait for ever.
6. *Tokens.* Send `headers={"Authorization": f"Bearer {token}"}`. Read the token from an environment variable with `os.environ["PRACTICE_API_TOKEN"]`. A token in the code ends up in git.

**Diagram:** a script and a server. The request arrow carries `GET /listings/L01`. The answer arrow carries `200` and a small JSON body. A second pair shows `GET /listings/L99` and `404`.

**Worked example:** with the practice API running on port 8642.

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

Output:

```text
200 Hanoi
404 {'error': 'no listing L99'}
http://127.0.0.1:8642/bookings?month=2026-03&per_page=2
99 2
```

### 7.2 `get_listing` (exercise)

**Goal:** make one safe request and treat 404 differently from other errors.

**Scaffold** `originals/stage7/get_listing.py`:

```python
"""Exercise: Ask the API for one listing

GET <base_url>/listings/L01 returns a listing as JSON.
Finish get_listing(base_url, listing_id):

    - send the request with a timeout of 10 seconds
    - when the status is 404, return None: this listing does not exist
    - for any other error status, raise the error with raise_for_status()
    - otherwise return the listing as a dictionary

Start the practice API in another tab first:  python tools/stub_api.py

Run it:   python exercises/stage7/get_listing.py
Check it: press v in the course window.
"""

import requests


def get_listing(base_url, listing_id):
    """Return one listing as a dictionary, or None when it does not exist."""
    # TODO


if __name__ == "__main__":
    print(get_listing("http://127.0.0.1:8642", "L01"))
    print(get_listing("http://127.0.0.1:8642", "L99"))
```

**Solution** `solutions/stage7/get_listing.py`:

```python
import requests


def get_listing(base_url, listing_id):
    """Return one listing as a dictionary, or None when it does not exist."""
    response = requests.get(f"{base_url}/listings/{listing_id}", timeout=10)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    return response.json()
```

**Check** `checks/stage7/test_get_listing.py`:

```python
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


def test_the_request_has_a_timeout(api):
    load("stage7", "get_listing").get_listing(api.url, "L01")
    check("the timeout of your request", api.timeouts, {10})
```

**Pass or fail:** a real listing must come back, 404 must give `None`, a 500 must raise `HTTPError`, and the request must carry `timeout=10`. **The untouched scaffold fails** all four, because it never sends a request.

**Hints:**
1. Send the request, then look at `response.status_code` before you touch the body.
2. The order matters: check for 404 first and return `None`. After that, `raise_for_status()` handles every other error. Only then read the JSON.
3. `response = requests.get(f"{base_url}/listings/{listing_id}", timeout=10)`. Then `if response.status_code == 404: return None`, then `response.raise_for_status()`, then `return response.json()`.

### 7.3 `send_token` (exercise)

**Goal:** authenticate with a token that comes from the environment.

**Scaffold** `originals/stage7/send_token.py`:

```python
"""Exercise: A request with a token

GET <base_url>/payouts needs a token. It answers:

    {"payouts": [{"listing_id": "L01", "paid_vnd": 12200000}, ...]}

Finish total_paid(base_url):

    - read the token from the environment variable PRACTICE_API_TOKEN
    - when the variable is not set, raise RuntimeError("PRACTICE_API_TOKEN is not set")
    - send the header  Authorization: Bearer <token>  with a timeout of 10 seconds
    - raise an error when the answer is an error status, such as 401
    - return the sum of paid_vnd

Do not write the token in this file. Set it in your terminal instead:

    export PRACTICE_API_TOKEN=demo-token

Start the practice API in another tab first:  python tools/stub_api.py

Run it:   python exercises/stage7/send_token.py
Check it: press v in the course window.
"""

import os

import requests


def total_paid(base_url):
    """Return the total of all payouts in VND."""
    # TODO


if __name__ == "__main__":
    print(total_paid("http://127.0.0.1:8642"))
```

**Solution** `solutions/stage7/send_token.py`:

```python
import os

import requests


def total_paid(base_url):
    """Return the total of all payouts in VND."""
    token = os.environ.get("PRACTICE_API_TOKEN")
    if not token:
        raise RuntimeError("PRACTICE_API_TOKEN is not set")
    response = requests.get(f"{base_url}/payouts", headers={"Authorization": f"Bearer {token}"}, timeout=10)
    response.raise_for_status()
    return sum(row["paid_vnd"] for row in response.json()["payouts"])
```

**Check** `checks/stage7/test_send_token.py`:

```python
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
```

**Pass or fail:** the sum must be right for two different tokens set in the environment, a wrong token must raise `HTTPError`, and a missing one must raise the given `RuntimeError`. **The untouched scaffold fails** all four, because it does nothing.

**Hints:**
1. Two parts: get the token (or stop), then send the request with one header.
2. `os.environ.get("NAME")` gives `None` when the variable is missing. The header is a dictionary, passed as `headers=...`. There is one space between `Bearer` and the token.
3. `token = os.environ.get("PRACTICE_API_TOKEN")`, then `if not token: raise RuntimeError("PRACTICE_API_TOKEN is not set")`. Send it with `headers={"Authorization": f"Bearer {token}"}`. Sum `row["paid_vnd"]` over `response.json()["payouts"]`.

### 7.4 `pages_and_retries` (lesson)

**Goal:** the learner can collect every page of a list and try again when a server is busy for a moment.

**Sections:**
1. *Lists come in pages.* `GET /bookings` returns 50 of 600 rows. Look at `total` and `next_page`. A script that reads only page 1 looks fine and is wrong.
2. *The loop.* Start at page 1. Ask, add the rows, take `next_page`. Stop when it is `None`. The `while` loop is new here: it repeats as long as its condition is true.
3. *Check the end.* Compare the number of rows with `total`.
4. *Some errors pass.* 503 or a lost connection may work a second later. A 404 or 401 gives the same answer every time, so a retry only wastes time.
5. *Wait longer each time.* 1 second, then 2, then 4: `pause * 2 ** attempt`. This gives the server time to recover. It is called exponential backoff.
6. *Give up in the end.* After the last try, raise the error so that somebody sees it.

**Diagram:** a timeline of requests to `/rate`: 503, a wait of 1 second, 503, a wait of 2 seconds, 200. Below it, a 404 with no retry.

**Worked example:** with the practice API running on port 8642.

```python
import requests

page, sizes = 1, []
while page is not None:
    answer = requests.get("http://127.0.0.1:8642/bookings", params={"page": page, "per_page": 50, "month": "2026-03"}, timeout=10).json()
    sizes.append(len(answer["bookings"]))
    page = answer["next_page"]
print(sizes, answer["total"])
print([1 * 2 ** attempt for attempt in range(4)])
```

Output:

```text
[50, 49] 99
[1, 2, 4, 8]
```

### 7.5 `all_pages` (exercise)

**Goal:** collect every row from a list that comes in pages.

**Scaffold** `originals/stage7/all_pages.py`:

```python
"""Exercise: Collect every page

GET <base_url>/bookings?page=1&per_page=100 answers:

    {"page": 1, "total": 600, "bookings": [...], "next_page": 2}

On the last page, next_page is null, which becomes None in Python.

Finish all_bookings(base_url, month=None). It returns one list with the bookings of
all pages. Ask for 100 rows per page. When month is given ("2026-03"), send it as the
parameter month. Use a timeout of 10 seconds, and raise an error for an error status.

A parameter with the value None is left out by requests, so params can always
contain month.

Start the practice API in another tab first:  python tools/stub_api.py

Run it:   python exercises/stage7/all_pages.py
Check it: press v in the course window.
"""

import requests


def all_bookings(base_url, month=None):
    """Return all bookings from the API as a list of dictionaries."""
    # TODO


if __name__ == "__main__":
    print(len(all_bookings("http://127.0.0.1:8642") or []))
```

**Solution** `solutions/stage7/all_pages.py`:

```python
import requests


def all_bookings(base_url, month=None):
    """Return all bookings from the API as a list of dictionaries."""
    rows, page = [], 1
    while page is not None:
        params = {"page": page, "per_page": 100, "month": month}
        response = requests.get(f"{base_url}/bookings", params=params, timeout=10)
        response.raise_for_status()
        answer = response.json()
        rows.extend(answer["bookings"])
        page = answer["next_page"]
    return rows
```

**Check** `checks/stage7/test_all_pages.py`:

```python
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
```

**Pass or fail:** all 600 different rows must arrive in 6 requests, the month filter must work, an empty month must give an empty list, and an error status must raise. **The untouched scaffold fails** all five, because it sends nothing and returns `None`.

**Hints:**
1. You need two variables before the loop: an empty list for the rows, and the page to ask for next.
2. `while page is not None:` repeats until the API says there is no next page. Inside: send the request, add the rows with `rows.extend(...)`, then set `page` from the answer.
3. Inside the loop: `response = requests.get(f"{base_url}/bookings", params={"page": page, "per_page": 100, "month": month}, timeout=10)`, `response.raise_for_status()`, `answer = response.json()`, `rows.extend(answer["bookings"])`, `page = answer["next_page"]`.

### 7.6 `retry_request` (exercise)

**Goal:** retry a temporary failure with growing waits, and give up on a permanent one.

**Scaffold** `originals/stage7/retry_request.py`:

```python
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
```

**Solution** `solutions/stage7/retry_request.py`:

```python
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
```

**Check** `checks/stage7/test_retry_request.py`:

```python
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
```

**Pass or fail:** the check counts the requests that the server received and records the waits. It needs success on the third try, waits of `pause` and `2 * pause`, an error after the last try, and a single request for a 404. **The untouched scaffold fails** all four.

**Hints:**
1. Decide first which answers end the loop: every status below 500, and the last try. Everything else waits and goes round again.
2. `for attempt in range(tries):` counts 0, 1, 2. The wait is `pause * 2 ** attempt`. The last attempt has the number `tries - 1`.
3. In the loop: send the request, then `if response.status_code < 500 or attempt == tries - 1: break`, then `time.sleep(pause * 2**attempt)`. After the loop: `response.raise_for_status()` and `return response.json()`.

## Stage 8 — A tested script

Quiz topics (8): what pytest collects by default; what a failing `assert` shows; why to test the edges of a rule; `pytest.raises`; `dependencies` against the `dev` group in `pyproject.toml`; what `uv.lock` is for; what `uv run` does before it starts your script; what an exit code of 0 tells a scheduler.

### 8.1 `testing` (lesson)

**Goal:** the learner can write tests that fail when the code is wrong.

**Sections:**
1. *A test is a function.* Its name starts with `test_`, it calls your code and it uses `assert`. pytest finds files named `test_*.py`.
2. *Run it.* `pytest exercises/stage8/test_refunds.py`. A dot is a pass, an `F` is a failure. Show a failure and read its `E` lines.
3. *Choose good cases.* A normal value, both sides of every edge (13 and 14 days), and bad input. A rule breaks at its edges.
4. *Expect an error.* `with pytest.raises(ValueError):` passes only when the code raises that error.
5. *Temporary files.* A test with a parameter named `tmp_path` gets its own empty folder.
6. *A test must be able to fail.* Break the code on purpose and run the test again. If it still passes, it tests nothing.
7. *You know this already.* Pressing `v` has run pytest on your work since Stage 0.

**Diagram:** a number line of days before check-in with edges at 7 and 14 and three zones: 0%, 50%, 100%. Test points sit on 6, 7, 13 and 14.

**Worked example:** a small function and two tests in `test_nights.py`, with the pytest result `2 passed`, then the result after breaking the function.

### 8.2 `test_refunds` (exercise)

**Goal:** write tests that pass on right code and catch four planted bugs.

**Given file** `exercises/stage8/refunds.py` (a plain helper, not reset by `x`):

```python
"""The code to test in the test_refunds exercise. Read it, but do not change it."""


def refund(amount_vnd, days_before):
    """Return the refund in VND when a guest cancels days_before days before check-in.

    14 days or more: everything. 7 to 13 days: half. Less than 7 days: nothing.
    A negative number of days raises ValueError.
    """
    if days_before < 0:
        raise ValueError("days_before cannot be negative")
    if days_before >= 14:
        return amount_vnd
    if days_before >= 7:
        return amount_vnd // 2
    return 0
```

**Scaffold** `originals/stage8/test_refunds.py`:

```python
"""Exercise: Write the tests

refunds.py, in this folder, has a function refund(amount_vnd, days_before). Read it.
This time you write the tests and the course checks them. Your tests must:

    - pass on the correct refund function
    - fail on each of four broken versions: one with a wrong edge at 14 days, one with
      a wrong edge at 7 days, one with a wrong amount for the middle group, and one
      that accepts negative days

Give each test function a name that starts with test_.

Run it:   pytest exercises/stage8/test_refunds.py
Check it: press v in the course window.
"""

import pytest

from refunds import refund


def test_early_cancellation():
    assert refund(1_000_000, 30) == 1_000_000


# TODO: more tests
```

**Solution** `solutions/stage8/test_refunds.py`:

```python
import pytest

from refunds import refund


def test_full_refund_from_14_days():
    assert refund(1_000_000, 14) == 1_000_000


def test_half_refund_from_7_to_13_days():
    assert refund(1_000_000, 13) == 500_000
    assert refund(1_000_000, 7) == 500_000


def test_no_refund_below_7_days():
    assert refund(1_000_000, 6) == 0


def test_negative_days():
    with pytest.raises(ValueError):
        refund(1_000_000, -1)
```

**Check** `checks/stage8/test_test_refunds.py`:

```python
import os
import subprocess
import sys

import pytest

from checks.helpers import ROOT, path_of

CORRECT = (ROOT / "exercises" / "stage8" / "refunds.py").read_text(encoding="utf-8")


def run_tests(folder, old="", new=""):
    """Run the learner's tests on refunds.py with `old` replaced by `new`. Returns pytest's exit code."""
    code = CORRECT.replace(old, new) if old else CORRECT
    assert not old or code != CORRECT, f"{old!r} is not in refunds.py"
    (folder / "refunds.py").write_text(code, encoding="utf-8")
    (folder / "test_refunds.py").write_text(path_of("stage8", "test_refunds").read_text(encoding="utf-8"), encoding="utf-8")
    env = {key: value for key, value in os.environ.items() if key not in ("PYTHONPATH", "PYTEST_ADDOPTS")}
    env["PYTHONDONTWRITEBYTECODE"] = "1"  # a .pyc from a run in the same second would hide the broken version
    command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--rootdir", str(folder), "test_refunds.py"]
    return subprocess.run(command, cwd=folder, env=env, capture_output=True, stdin=subprocess.DEVNULL, timeout=9).returncode


def must_catch(folder, old, new, bug):
    if run_tests(folder) != 0:
        pytest.fail("first make your tests pass on the correct function: run pytest exercises/stage8/test_refunds.py")
    if run_tests(folder, old, new) != 1:
        pytest.fail(f"your tests still pass when {bug}")


def test_your_tests_pass_on_the_correct_code(tmp_path):
    code = run_tests(tmp_path)
    if code != 0:
        pytest.fail("pytest found no tests" if code == 5 else "your tests fail on the correct refund function: run them yourself to see why")


def test_catches_a_wrong_edge_at_14_days(tmp_path):
    must_catch(tmp_path, ">= 14", "> 14", "day 14 gives only half")


def test_catches_a_wrong_edge_at_7_days(tmp_path):
    must_catch(tmp_path, ">= 7", "> 7", "day 7 gives nothing")


def test_catches_a_wrong_half(tmp_path):
    must_catch(tmp_path, "// 2", "// 3", "the middle group gets a third, not a half")


def test_catches_missing_validation(tmp_path):
    must_catch(tmp_path, "days_before < 0", "days_before < -1000", "negative days are accepted")
```

**Pass or fail:** the check copies the learner's tests into a temp folder next to a copy of `refunds.py` and runs pytest. The right version needs exit code 0. Each of the four broken versions needs exit code 1 (tests ran and one failed). **The untouched scaffold fails** four of five: its single test never notices the bugs.

**Hints:**
1. Go through the docstring of `refund` sentence by sentence. Each sentence needs a test. A test with 30 days cannot see a mistake at 14.
2. Test the exact edges: 14 and 7. Use an amount such as `1_000_000`, where half is easy to see. For the error, use `with pytest.raises(ValueError):` and call `refund` with -1 inside it.
3. Add asserts for `refund(1_000_000, 14) == 1_000_000` and `refund(1_000_000, 7) == 500_000`. Add a test with `with pytest.raises(ValueError):` and `refund(1_000_000, -1)` indented below it.

### 8.3 `uv_projects` (lesson)

**Goal:** the learner can start a project of their own whose packages install the same way on every machine.

**Sections:**
1. *A project folder.* `uv init --no-package booking-report` makes `pyproject.toml`, `main.py`, `README.md`, `.python-version`, `.gitignore` and a git repo. Without `--no-package`, uv 0.13 makes a package with a `src/` folder, which a single script does not need.
2. *Add packages.* `uv add duckdb` writes the package to `pyproject.toml`, pins exact versions in `uv.lock` and installs it in `.venv/`. `uv add --dev pytest` puts tools for developers in their own group.
3. *Run.* `uv run main.py` makes sure the environment matches the lock file, then starts the script. You do not need to activate anything.
4. *What goes into git.* `pyproject.toml`, `uv.lock` and `.python-version`: yes. `.venv/`: no, and the `.gitignore` from `uv init` already leaves it out.
5. *On another machine.* `git clone`, then `uv sync`. You get the same versions.
6. *You have done this already.* `uv sync` installed this course from its own `uv.lock`. That is why every learner has the same pandas.
7. *Common mistakes.* Running `uv init` inside another project: uv adds the new one to the outer `pyproject.toml`. Editing `uv.lock` by hand. Running `uv pip install` in a uv project, which changes `.venv/` but not `pyproject.toml`.

**Diagram:** `pyproject.toml` ("duckdb 2.0.1 or newer") points to `uv.lock` ("duckdb is exactly 2.0.1"), which points to `.venv/` on two laptops that end up equal.

**Worked example:** the commands of exercise 8.4 with their real output, shortened. The builder runs them and pastes the output, without any personal name or path.

### 8.4 `uv_project` (exercise)

**Goal:** create a project with one dependency, one developer tool and a lock file.

**Scaffold** `originals/stage8/uv_project.py`:

```python
"""Exercise: Start your own project

Make a project outside the course folder. In your second tab:

    deactivate                       turns the course environment off in this tab
    cd ~
    uv init --no-package booking-report
    cd booking-report
    uv add duckdb
    uv add --dev pytest
    uv run main.py                   prints: Hello from booking-report!
    uv tree                          shows the packages with their versions

This step needs the internet: uv downloads the packages.

Then fill in LOCKED_DUCKDB below with the version of duckdb that uv tree shows,
without the letter v. If your project is in another folder, change PROJECT.

To go on with the course afterwards:  cd ~/learn_python && source .venv/bin/activate

Check it: press v in the course window.
"""

PROJECT = "~/booking-report"

LOCKED_DUCKDB = ""  # TODO: such as "1.2.3"
```

**Solution** `solutions/stage8/uv_project.py`:

```python
PROJECT = "tests/fixtures/booking-report"

LOCKED_DUCKDB = "2.0.1"
```

The solution points to a committed copy of such a project, so the course tests need no network:

**Fixture** `tests/fixtures/booking-report/pyproject.toml`:

```toml
[project]
name = "booking-report"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
requires-python = ">=3.13"
dependencies = [
    "duckdb>=2.0.1",
]

[dependency-groups]
dev = [
    "pytest>=9.2.0",
]
```

**Fixture** `tests/fixtures/booking-report/uv.lock` (shortened by hand: only the parts the check reads):

```toml
version = 1
requires-python = ">=3.13"

[[package]]
name = "duckdb"
version = "2.0.1"

[[package]]
name = "pytest"
version = "9.2.0"
```

**Check** `checks/stage8/test_uv_project.py`:

```python
import re
import tomllib
from pathlib import Path

import pytest

from checks.helpers import ROOT, check, load


def project_file(name):
    folder = ROOT / Path(load("stage8", "uv_project").PROJECT).expanduser()  # an absolute path ignores ROOT
    if not folder.is_dir():
        pytest.fail(f"there is no folder {folder}: run `uv init --no-package booking-report` in your home folder")
    if folder.resolve() == ROOT or (folder / "curriculum.yaml").exists():
        pytest.fail("PROJECT is the course folder: make your project outside it")
    if not (folder / name).is_file():
        pytest.fail(f"there is no {name} in {folder}")
    return tomllib.loads((folder / name).read_text(encoding="utf-8"))


def names(requirements):
    return [re.match(r"[A-Za-z0-9._-]+", text)[0].lower() for text in requirements if isinstance(text, str)]


def test_duckdb_is_a_dependency():
    found = names(project_file("pyproject.toml").get("project", {}).get("dependencies", []))
    if "duckdb" not in found:
        pytest.fail("duckdb is not under dependencies in pyproject.toml: run `uv add duckdb` in the project folder")


def test_pytest_is_a_dev_dependency():
    data = project_file("pyproject.toml")
    if "pytest" not in names(data.get("dependency-groups", {}).get("dev", [])):
        pytest.fail("pytest is not in the dev group: run `uv add --dev pytest`")
    if "pytest" in names(data.get("project", {}).get("dependencies", [])):
        pytest.fail("pytest is also a normal dependency: run `uv remove pytest`, then `uv add --dev pytest`")


def test_locked_version():
    versions = [p.get("version") for p in project_file("uv.lock").get("package", []) if p["name"] == "duckdb"]
    check("LOCKED_DUCKDB", load("stage8", "uv_project").LOCKED_DUCKDB.strip(), versions[0] if versions else "a version (run uv add duckdb)")
```

**Pass or fail:** the check reads `pyproject.toml` and `uv.lock` and never runs uv. duckdb must be a dependency, pytest must be only in the dev group, and `LOCKED_DUCKDB` must equal the version in `uv.lock`. **The untouched scaffold fails** because the folder does not exist. If the learner already has such a folder, `test_locked_version` still fails on the empty string.

**Hints:**
1. Check where you are with `pwd` before `uv init`. You should be in your home folder, not in `learn_python`.
2. Run `uv add` inside `~/booking-report`. Open `pyproject.toml` after each command and look at what changed. `uv tree` prints lines such as `duckdb v2.0.1`.
3. Run `cd ~ && uv init --no-package booking-report && cd booking-report`, then `uv add duckdb`, then `uv add --dev pytest`, then `uv tree`. Copy the duckdb version into `LOCKED_DUCKDB`, for example `"2.0.1"`.

### 8.5 `command_line_scripts` (lesson)

**Goal:** the learner can write a script that takes arguments, reports problems and tells the caller whether it worked.

**Sections:**
1. *Arguments.* `argparse` reads what stands after the file name. `parser.add_argument("csv_path")` is required, `parser.add_argument("--month", required=True)` has a name. `--help` comes for free.
2. *A `main` function.* `def main(argv=None):` with `parser.parse_args(argv)`. A test can call `main(["data/bookings.csv", "--month", "2026-03"])`.
3. *Exit codes.* 0 means it worked, anything else means it failed. `sys.exit(main())` passes on what `main` returns. A scheduler such as Airflow looks at this number. `echo $?` shows it.
4. *Two streams.* The result goes to standard output with `print`. Messages go to standard error with `logging`. Then `python report.py ... > result.txt` holds only the result.
5. *Logging.* `logging.basicConfig(level=logging.INFO)` once, then `logging.info("loaded %s rows", n)` and `logging.error(...)`.
6. *All or nothing.* A nightly load deletes a month and inserts it again. Put both in one transaction: `con.begin()`, the statements, `con.commit()`. If something fails in between, the old rows stay. `executemany` with an empty list raises an error in DuckDB 2.0, so check for no rows first.
7. *Where next.* The last exercise joins it all: an API, a check, a transaction and a script. It is a small version of what a data engineer builds with dlt, dbt and Airflow. After it: Docker, a tool course (link learn_snowflake and learn_ai_agents), then a capstone project.

**Diagram:** a script as a box. Arguments go in on the left. On the right leave three arrows: standard output (the result), standard error (the log), and the exit code 0 or 1, which goes to a clock labelled scheduler.

**Worked example:**

```python
import argparse


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_path")
    parser.add_argument("--month", required=True)
    args = parser.parse_args(argv)
    print(args.csv_path, args.month)
    return 0


print(main(["data/bookings.csv", "--month", "2026-03"]))
```

Output:

```text
data/bookings.csv 2026-03
0
```

### 8.6 `report_script` (exercise)

**Goal:** build a command-line script with arguments, an error message and exit codes.

**Scaffold** `originals/stage8/report_script.py`:

```python
"""Exercise: A script for the terminal

Finish main. This command:

    python exercises/stage8/report_script.py data/bookings.csv --month 2026-03

prints one line, for the confirmed bookings with a check_in in that month:

    2026-03: 78 bookings, 249,470,000 VND

    - csv_path is a required argument, --month a required option
    - when it works, main returns 0
    - when the file does not exist, main logs an error with logging.error, prints
      nothing, and returns 1

Run it with the command above, then with a file name that does not exist. echo $?
right after a command shows its exit code.

Check it: press v in the course window.
"""

import argparse
import csv
import logging
import sys


def main(argv=None):
    """Print the report for one month. Return 0, or 1 when the file is missing."""
    parser = argparse.ArgumentParser(description="Report one month of bookings.")
    # TODO: add the two arguments
    args = parser.parse_args(argv)
    # TODO: read the file, print the line, return 0 or 1


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    sys.exit(main())
```

**Solution** `solutions/stage8/report_script.py`:

```python
import argparse
import csv
import logging
import sys


def main(argv=None):
    """Print the report for one month. Return 0, or 1 when the file is missing."""
    parser = argparse.ArgumentParser(description="Report one month of bookings.")
    parser.add_argument("csv_path")
    parser.add_argument("--month", required=True)
    args = parser.parse_args(argv)
    try:
        with open(args.csv_path, newline="", encoding="utf-8") as f:
            rows = [row for row in csv.DictReader(f) if row["status"] == "confirmed" and row["check_in"].startswith(args.month)]
    except FileNotFoundError:
        logging.error("file not found: %s", args.csv_path)
        return 1
    total = sum(int(row["amount_vnd"]) for row in rows)
    print(f"{args.month}: {len(rows)} bookings, {total:,} VND")
    return 0


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    sys.exit(main())
```

**Check** `checks/stage8/test_report_script.py`:

```python
import pytest

from checks.helpers import check, last_error, run_script


def run(*args):
    return run_script("stage8", "report_script", *args)


def test_march():
    result = run("data/bookings.csv", "--month", "2026-03")
    if result.returncode != 0:
        pytest.fail(f"the exit code is {result.returncode}, expected 0: {last_error(result)}")
    check("the printed text", result.stdout.strip(), "2026-03: 78 bookings, 249,470,000 VND")


def test_month_without_bookings():
    check("the printed text for 2027-01", run("data/bookings.csv", "--month", "2027-01").stdout.strip(), "2027-01: 0 bookings, 0 VND")


def test_missing_file():
    result = run("data/nothing.csv", "--month", "2026-03")
    if "Traceback" in result.stderr:
        pytest.fail(f"a missing file should not crash the script: {last_error(result)}")
    check("the exit code for a missing file", result.returncode, 1)
    check("standard output for a missing file", result.stdout, "")
    if "ERROR" not in result.stderr:
        pytest.fail("log a message with logging.error when the file is missing")


def test_month_is_required():
    result = run("data/bookings.csv")
    check("the exit code without --month", result.returncode, 2)
    if "--month" not in result.stderr:
        pytest.fail("argparse should ask for --month: add required=True")
```

**Pass or fail:** the check runs the script as a separate program and looks at its output, its error stream and its exit code in four situations. **The untouched scaffold fails** all four: argparse does not know the arguments yet.

**Hints:**
1. Add the two arguments first and run the script with `--help`. Then read the file and count. Handle the missing file last.
2. A name without dashes is a required argument. `--month` needs `required=True`. The file name is then `args.csv_path`. Python's error for a missing file is `FileNotFoundError`.
3. `parser.add_argument("csv_path")` and `parser.add_argument("--month", required=True)`. Put the `with open(...)` block inside `try`. In `except FileNotFoundError:` write `logging.error("file not found: %s", args.csv_path)` and `return 1`. At the end, print the f-string and `return 0`.

### 8.7 `nightly_load` (exercise)

**Goal:** write a load that fetches one month from the API and is safe to run again.

**Scaffold** `originals/stage8/nightly_load.py`:

```python
"""Exercise: The nightly load

This script copies one month of bookings from the API into DuckDB. It runs every
night, so it must be safe to run again. fetch_month is ready: you wrote it in Stage 7.
Finish two functions.

load_month(db_path, month, rows)
    - creates the table when it is not there (the statement is in CREATE)
    - in one transaction: deletes the rows of that month, then inserts rows.
      If anything fails, the old rows must still be there.
    - returns the number of rows the table now has for that month

run(base_url, db_path, month)
    - fetches the month
    - when the API returns no rows, raises ValueError("no bookings for " + month) and
      leaves the table alone. An empty answer usually means that something is wrong.
    - otherwise loads the rows and returns the count

Start the practice API in another tab first:  python tools/stub_api.py

Run it:   python exercises/stage8/nightly_load.py 2026-03
          Run it twice: the count must stay the same.
Check it: press v in the course window.
"""

import argparse
from pathlib import Path

import duckdb
import requests

CREATE = "CREATE TABLE IF NOT EXISTS bookings (booking_id VARCHAR, check_in DATE, status VARCHAR, amount_vnd BIGINT)"


def fetch_month(base_url, month):
    """Return the bookings of one month from the API."""
    rows, page = [], 1
    while page is not None:
        response = requests.get(f"{base_url}/bookings", params={"page": page, "per_page": 100, "month": month}, timeout=10)
        response.raise_for_status()
        answer = response.json()
        rows.extend(answer["bookings"])
        page = answer["next_page"]
    return rows


def load_month(db_path, month, rows):
    """Replace the rows of one month and return how many there are."""
    # TODO


def run(base_url, db_path, month):
    """Fetch one month and load it. Return the number of rows."""
    # TODO


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Load one month of bookings.")
    parser.add_argument("month", help="for example 2026-03")
    args = parser.parse_args()
    Path("workspace").mkdir(exist_ok=True)
    print(run("http://127.0.0.1:8642", "workspace/nightly.duckdb", args.month), "rows")
```

**Solution** `solutions/stage8/nightly_load.py`:

```python
import duckdb
import requests

CREATE = "CREATE TABLE IF NOT EXISTS bookings (booking_id VARCHAR, check_in DATE, status VARCHAR, amount_vnd BIGINT)"


def fetch_month(base_url, month):
    """Return the bookings of one month from the API."""
    rows, page = [], 1
    while page is not None:
        response = requests.get(f"{base_url}/bookings", params={"page": page, "per_page": 100, "month": month}, timeout=10)
        response.raise_for_status()
        answer = response.json()
        rows.extend(answer["bookings"])
        page = answer["next_page"]
    return rows


def load_month(db_path, month, rows):
    """Replace the rows of one month and return how many there are."""
    values = [(row["booking_id"], row["check_in"], row["status"], row["amount_vnd"]) for row in rows]
    with duckdb.connect(db_path) as con:
        con.execute(CREATE)
        con.begin()
        con.execute("DELETE FROM bookings WHERE strftime(check_in, '%Y-%m') = $month", {"month": month})
        con.executemany("INSERT INTO bookings VALUES (?, ?, ?, ?)", values)
        con.commit()
        count = "SELECT COUNT(*) FROM bookings WHERE strftime(check_in, '%Y-%m') = $month"
        return con.execute(count, {"month": month}).fetchall()[0][0]


def run(base_url, db_path, month):
    """Fetch one month and load it. Return the number of rows."""
    rows = fetch_month(base_url, month)
    if not rows:
        raise ValueError(f"no bookings for {month}")
    return load_month(db_path, month, rows)
```

When an error leaves the `with` block before `con.commit()`, DuckDB closes the connection and drops the open transaction. The old rows stay. A learner who writes `con.rollback()` in an `except` also passes.

**Check** `checks/stage8/test_nightly_load.py`:

```python
import duckdb
import pytest

from checks.helpers import check, load

GOOD = [{"booking_id": "B1", "check_in": "2026-03-02", "status": "confirmed", "amount_vnd": 100},
        {"booking_id": "B2", "check_in": "2026-03-09", "status": "pending", "amount_vnd": 250}]


@pytest.fixture
def db(tmp_path):
    return str(tmp_path / "nightly.duckdb")


def table(db):
    try:
        with duckdb.connect(db, read_only=True) as con:
            return con.execute("SELECT strftime(check_in, '%Y-%m') AS m, COUNT(*), SUM(amount_vnd)::BIGINT FROM bookings GROUP BY m ORDER BY m").fetchall()
    except duckdb.ConnectionException:
        pytest.fail("the database is still open: use `with duckdb.connect(db_path) as con:`")
    except (duckdb.IOException, duckdb.CatalogException):
        pytest.fail("no table called bookings in the database file db_path")


def test_load_month(db):
    check("load_month(...)", load("stage8", "nightly_load").load_month(db, "2026-03", GOOD), 2)
    check("(month, rows, amount) in the table", table(db), [("2026-03", 2, 350)])


def test_run_twice_gives_the_same_table(api, db):
    run = load("stage8", "nightly_load").run
    check("run(...) for 2026-03", run(api.url, db, "2026-03"), 99)
    first = table(db)
    check("run(...) for 2026-03, second time", run(api.url, db, "2026-03"), 99)
    check("the table after the second run", table(db), first)


def test_other_months_stay(api, db):
    run = load("stage8", "nightly_load").run
    run(api.url, db, "2026-03")
    run(api.url, db, "2026-04")
    check("(month, rows) in the table", [row[:2] for row in table(db)], [("2026-03", 99), ("2026-04", 92)])


def test_a_failed_load_keeps_the_old_rows(db):
    load_month = load("stage8", "nightly_load").load_month
    load_month(db, "2026-03", GOOD)
    try:
        load_month(db, "2026-03", [GOOD[0], {**GOOD[1], "amount_vnd": "not a number"}])
    except duckdb.Error:
        return check("the table after a failed load (the old rows must still be there)", table(db), [("2026-03", 2, 350)])
    pytest.fail("a row that does not fit the table must raise DuckDB's error: do not hide it")


def test_empty_month_is_refused(api, db):
    module = load("stage8", "nightly_load")
    module.load_month(db, "2027-01", [{**GOOD[0], "check_in": "2027-01-05"}])
    try:
        module.run(api.url, db, "2027-01")
    except ValueError as error:
        check("the error text", str(error), "no bookings for 2027-01")
        return check("the table after the refused run", table(db), [("2027-01", 1, 100)])
    pytest.fail('run should raise ValueError("no bookings for 2027-01") when the API returns no rows')
```

**Pass or fail:** loading, running twice, keeping other months, keeping old rows after a failed load, and refusing an empty month must all work. The check opens the database itself after each call. **The untouched scaffold fails** all five.

**Hints:**
1. Write `load_month` without a transaction first and make "run twice" pass: delete the month, then insert. Add the transaction after that. `run` is three short steps.
2. The order inside `with duckdb.connect(db_path) as con:` is create, `con.begin()`, delete, insert, `con.commit()`, count. `con.executemany(sql, list_of_tuples)` inserts many rows. Use one `?` per column.
3. Build `values = [(row["booking_id"], row["check_in"], row["status"], row["amount_vnd"]) for row in rows]`. Delete with `"DELETE FROM bookings WHERE strftime(check_in, '%Y-%m') = $month"`, then `con.executemany("INSERT INTO bookings VALUES (?, ?, ?, ?)", values)`. In `run`: `if not rows: raise ValueError(f"no bookings for {month}")`.

## Course tests

- `tests/test_engine_smoke.py`, from the engine's template, runs the real command on a copy of the course. For all 37 exercises, the scaffold must fail and the solution must pass. It took 85 seconds on a busy laptop.
- `tests/test_data.py` runs `data/generate.py` into a temp folder and compares every file with the committed one.
- `tests/test_messages.py` puts wrong answers in a copy of the course and checks the failure message that the learner sees.
- `python-learn lint` must report no errors.

**File** `tests/test_data.py`:

```python
"""The committed data files are exactly what the generator writes."""

import subprocess
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def test_generator_matches_the_committed_files(tmp_path):
    subprocess.run([sys.executable, str(DATA / "generate.py"), str(tmp_path)], check=True)
    names = sorted(path.name for path in tmp_path.iterdir())
    assert names == sorted(path.name for path in DATA.iterdir() if path.suffix in {".csv", ".json", ".log"})
    for name in names:
        assert (tmp_path / name).read_bytes() == (DATA / name).read_bytes(), f"{name} is out of date: run python data/generate.py"
```

## Build order

1. The integrator adds the template files, `pyproject.toml`, the shared files above, the data, and an empty image folder per stage.
2. One builder per stage writes only that stage's files. Stages do not depend on each other's files, with one exception for learners: 6.6 reads the database that 6.5 writes.
3. The integrator runs the course tests and lint, then follows the README from a fresh clone.

Two exercises need a look by hand, because the tests replace part of them: 8.4 (run the real `uv` commands) and Stage 7 (start the practice API in a second tab and run each file).
