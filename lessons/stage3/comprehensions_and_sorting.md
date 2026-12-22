# Comprehensions and sorting

## From loop to comprehension

You know how to build a list with a loop:

```python
bookings = [
    {"booking_id": "B1", "city": "Hue", "nights": 5},
    {"booking_id": "B2", "city": "Hanoi", "nights": 2},
    {"booking_id": "B3", "city": "Hue", "nights": 4},
]

long_ids = []
for b in bookings:
    if b["nights"] > 3:
        long_ids.append(b["booking_id"])
print(long_ids)
```

```text
['B1', 'B3']
```

A **list comprehension** builds the same list in one line:

```python
print([b["booking_id"] for b in bookings if b["nights"] > 3])
```

```text
['B1', 'B3']
```

Read it as: this value, for each row, if the condition holds. It matches SQL:

| Comprehension | SQL |
|---|---|
| `b["booking_id"]` | `SELECT booking_id` |
| `for b in bookings` | `FROM bookings` |
| `if b["nights"] > 3` | `WHERE nights > 3` |

The `if` part is optional. Without it you get one value per row.

![The comprehension with its three parts underlined. The value b["booking_id"] points to SELECT, for b in bookings points to FROM, and if b["nights"] > 3 points to WHERE. The result is B1 and B3.](../../images/stage3/comprehensions_and_sorting/01_select_from_where.png)

## Dictionary comprehension

Use `{key: value for ...}` to build a dictionary, for example to look up an amount by booking id:

```python
bookings = [
    {"booking_id": "B1", "city": "Hue", "amount_vnd": 900},
    {"booking_id": "B2", "city": "Hanoi", "amount_vnd": 1500},
    {"booking_id": "B3", "city": "Hue", "amount_vnd": 1500},
]
print({b["booking_id"]: b["amount_vnd"] for b in bookings})
```

```text
{'B1': 900, 'B2': 1500, 'B3': 1500}
```

The next examples use the same three rows.

## Sets

A **set** keeps each value once, like `SELECT DISTINCT`. Curly brackets without a colon build one: `{b["city"] for b in bookings}`.

A set has no fixed order. Pass it to `sorted(...)` to get a list in order:

```python
print(sorted({b["city"] for b in bookings}))
```

```text
['Hanoi', 'Hue']
```

## Sorting rows

`sorted` cannot compare two dictionaries. You tell it what to sort by with `key`, like `ORDER BY`:

```python
rows = sorted(bookings, key=lambda b: b["amount_vnd"], reverse=True)
print([b["booking_id"] for b in rows])
```

```text
['B2', 'B3', 'B1']
```

- `lambda b: b["amount_vnd"]` is a small function without a name. It takes a row `b` and gives back the amount.
- `reverse=True` sorts from high to low.

`sorted` returns a new list. `.sort()` changes the list you have and returns `None`:

```python
amounts = [900, 1500, 700]
print(sorted(amounts))
print(amounts)
print(amounts.sort())
print(amounts)
```

```text
[700, 900, 1500]
[900, 1500, 700]
None
[700, 900, 1500]
```

## Ties

B2 and B3 have the same amount. To decide between them, sort by a **tuple**: a few values in brackets. Python compares the first values. When they are equal, it compares the second.

```python
rows = sorted(bookings, key=lambda b: (-b["amount_vnd"], b["city"]))
print([b["booking_id"] for b in rows])
```

```text
['B2', 'B3', 'B1']
```

The minus sign makes numbers go from high to low. The cities still go from A to Z, so Hanoi (B2) comes before Hue (B3).

## When not to

Use a comprehension for one value and at most one condition. If you need more than that, write the loop. It is easier to read.

## Worked example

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

```text
['B2', 'B3']
{'B1': 900, 'B2': 1500, 'B3': 1500}
['Hanoi', 'Hue']
['B2', 'B3', 'B1']
```

## Common mistakes

- **Writing `rows = rows.sort()`.** `.sort()` returns `None`, so your rows are gone.
- **Sorting the caller's list with `.sort()`.** The caller's order changes too. Use `sorted`.
- **Forgetting the colon in a dictionary comprehension.** Without `key: value` you build a set.
- **Expecting a set to keep its order.** Use `sorted(...)`.

Press `n` and do the exercise.
