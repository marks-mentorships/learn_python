# Errors: catch and raise

Real files have bad values in them. This page shows how to handle the errors you expect, and how to stop your script on the ones you do not.

## An error stops the script

```python
nights = int("")
print("done")
```

```text
Traceback (most recent call last):
  File ".../workspace/try.py", line 1, in <module>
    nights = int("")
ValueError: invalid literal for int() with base 10: ''
```

`done` never prints. (The folder part of the path is cut here and below.) That is useful. A script that stops is better than one that loads wrong numbers.

## Catch what you expect

`try` runs some code. `except` says what to do when one kind of error happens. `else` runs when there was no error.

```python
for text in ["3", "", "2"]:
    try:
        nights = int(text)
    except ValueError:
        print("not a number:", repr(text))
    else:
        print("nights:", nights)
```

```text
nights: 3
not a number: ''
nights: 2
```

- Keep `try:` around the one line that can fail.
- Name the error after `except`. Here it is `ValueError`: the value has the right type, but its content is wrong.
- The loop goes on after the bad value.

## Do not hide the rest

A bare `except:` catches every error. This code has a typo, `night` for `nights`:

```python
rows = [{"nights": "3"}, {"nights": "2"}]
total = 0
for row in rows:
    try:
        total += int(row["night"])
    except:
        pass
print(total)
```

```text
0
```

The total is wrong and nothing says so. `pass` means "do nothing". `except Exception: pass` hides the typo in the same way. With `except ValueError:` instead, the typo shows:

```text
Traceback (most recent call last):
  File ".../workspace/try.py", line 5, in <module>
    total += int(row["night"])
                 ~~~^^^^^^^^^
KeyError: 'night'
```

## Keep the bad rows

Do not drop a bad row in silence. Put it in a list, count the list, and show the count. Silent loss is the worst bug in data work.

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
print("good:", len(good), "bad:", len(bad))
```

```text
B2 invalid literal for int() with base 10: ''
[3, 2] ['B2']
good: 2 bad: 1
```

- `good, bad = [], []` makes two empty lists.
- `as error` gives the error a name, so you can print its message.

The picture adds two rows to this example. `B4` is one more good row. `B5` has no `nights` key at all. That is not a bad value but a broken file, so `except ValueError` does not catch it and the script stops.

![Five booking rows go into try int(). B1, B3 and B4 come out as good rows. B2, with an empty value, drops into a tray of bad rows with its reason. B5 has no nights key, raises KeyError and stops the script.](../../images/stage4/errors/01_bad_rows_tray.png)

## Raise your own

`raise` makes an error yourself. Use it when the input is wrong and the script must not go on.

```python
def nightly_price(amount, nights):
    if nights <= 0:
        raise ValueError(f"nights must be 1 or more, got {nights}")
    return amount // nights


print(nightly_price(4950000, 3))
print(nightly_price(4950000, 0))
print("done")
```

```text
1650000
Traceback (most recent call last):
  File ".../workspace/try.py", line 8, in <module>
    print(nightly_price(4950000, 0))
          ~~~~~~~~~~~~~^^^^^^^^^^^^
  File ".../workspace/try.py", line 3, in nightly_price
    raise ValueError(f"nights must be 1 or more, got {nights}")
ValueError: nights must be 1 or more, got 0
```

`raise` stops the function at that line. The caller gets the error, and it stops too unless it catches `ValueError`. Write a message that says what to fix.

## Common errors

| Error | A line that causes it | Message |
|---|---|---|
| `ValueError` | `int("two")` | `invalid literal for int() with base 10: 'two'` |
| `KeyError` | `{"nights": 3}["night"]` | `'night'` |
| `TypeError` | `"3" + 1` | `can only concatenate str (not "int") to str` |
| `FileNotFoundError` | `open("data/booking.csv")` | `[Errno 2] No such file or directory: 'data/booking.csv'` |
| `IndexError` | `["a", "b"][2]` | `list index out of range` |

## Common mistakes

- **A bare `except:`.** It hides typos and missing columns. Name the error you expect.
- **A large `try` block.** You then cannot tell which line failed. Keep it to one line.
- **`pass` in `except`.** The bad row is lost. Keep it in a list and show the count.
- **Catching `KeyError` to get past a missing column.** A missing column means the file is wrong. Let the script stop.

Press `n` and do the exercise.
