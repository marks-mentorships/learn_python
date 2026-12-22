# Tests with pytest

You ran code and looked at the output. That works once. A **test** is code that checks your code, so you can check it again after every change.

## A test is a function

A test is a function whose name starts with `test_`. It calls your code and uses `assert` to say what must be true. `assert` does nothing when the condition is true. When it is false, the test fails.

**pytest** is the tool that finds and runs tests. It looks for files named `test_*.py` (or `*_test.py`), and in them for functions whose names start with `test`.

Make a folder for practice files and save this as `workspace/test_nights.py`:

```bash
mkdir -p workspace
```

```python
def discount_percent(nights):
    """A stay of 7 nights or more gets 10% off."""
    if nights >= 7:
        return 10
    return 0


def test_short_stay_pays_full_price():
    assert discount_percent(6) == 0


def test_a_week_gets_the_discount():
    assert discount_percent(7) == 10
```

Here the function and its tests are in one file. In a real project, the code is in one file and the tests import it.

## Run it

```bash
pytest workspace/test_nights.py
```

```text
============================= test session starts ==============================
platform darwin -- Python 3.13.15, pytest-9.2.0, pluggy-1.7.0
rootdir: /Users/an/learn_python
configfile: pyproject.toml
collected 2 items

workspace/test_nights.py ..                                              [100%]

============================== 2 passed in 0.03s ===============================
```

Each dot is a test that passed. On WSL the second line starts with `platform linux`.

For your exercise the command is `pytest exercises/stage8/test_refunds.py`.

Now break the code on purpose: change `>= 7` to `> 7`, save, and run the tests again.

```text
============================= test session starts ==============================
platform darwin -- Python 3.13.15, pytest-9.2.0, pluggy-1.7.0
rootdir: /Users/an/learn_python
configfile: pyproject.toml
collected 2 items

workspace/test_nights.py .F                                              [100%]

=================================== FAILURES ===================================
________________________ test_a_week_gets_the_discount _________________________

    def test_a_week_gets_the_discount():
>       assert discount_percent(7) == 10
E       assert 0 == 10
E        +  where 0 = discount_percent(7)

workspace/test_nights.py:13: AssertionError
=========================== short test summary info ============================
FAILED workspace/test_nights.py::test_a_week_gets_the_discount - assert 0 == 10
========================= 1 failed, 1 passed in 0.05s ==========================
```

`F` is a failure. Read the lines that start with `E`: the function gave `0`, the test wanted `10`. The line with `>` shows which `assert` failed. Put `>=` back.

## Choose good cases

A rule breaks at its **edges**, the values where the answer changes. Test:

- a normal value,
- both sides of every edge (6 and 7 nights above),
- bad input.

A test with 30 nights would still pass with `> 7`. It cannot see the mistake.

The refund rule in your exercise has two edges. Each one needs a value on both sides.

![A number line of days before check-in. Below 7 days the refund is 0%, from 7 to 13 days it is 50%, from 14 days it is 100%. Test points sit on 6, 7, 13 and 14.](../../images/stage8/testing/01_refund_edges.png)

## Expect an error

Sometimes the right behaviour is an error. `pytest.raises` passes only when the code inside the block raises that error. Save this as `workspace/test_more.py`:

```python
import pytest


def stay_total(price_vnd, nights):
    if nights < 1:
        raise ValueError("a stay has at least one night")
    return price_vnd * nights


def test_zero_nights_is_refused():
    with pytest.raises(ValueError):
        stay_total(850_000, 0)


def test_file_has_two_bookings(tmp_path):
    path = tmp_path / "bookings.csv"
    path.write_text("booking_id,nights\nB0001,2\nB0002,3\n", encoding="utf-8")
    assert len(path.read_text(encoding="utf-8").splitlines()) - 1 == 2
```

```bash
pytest workspace/test_more.py
```

The last lines:

```text
workspace/test_more.py ..                                                [100%]

============================== 2 passed in 0.02s ===============================
```

## Temporary files

Look at `test_file_has_two_bookings`. A test with a parameter named `tmp_path` gets its own new, empty folder. pytest fills in the parameter for you. Write test files there, never into your real data.

## A test must be able to fail

A test that always passes checks nothing. So break the code on purpose and run the test again. If it still passes, it tests nothing.

Try it on `test_more.py`. Change `nights < 1` to `nights < 0` and run it again. Zero nights is now accepted, so no error comes:

```text
E       Failed: DID NOT RAISE ValueError
```

Put `< 1` back.

## You know this already

Each time you pressed `v` in this course, pytest ran tests like these on your work. Now you write them.

## Common mistakes

- **A function name without `test`.** pytest skips it without a warning. Check the number after `collected`.
- **A file name such as `check_refunds.py`.** `pytest` on a folder does not find it.
- **`print` instead of `assert`.** A test that only prints passes even when the result is wrong.
- **Two calls inside one `pytest.raises` block.** The block stops at the first error, so the second call never runs. Keep one call in it.

Press `n` and do the exercise.
