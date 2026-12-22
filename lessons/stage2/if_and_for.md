# Decisions and loops

A program often has to choose: is this booking confirmed? It also has to repeat: do this for every booking. `if` chooses and `for` repeats.

## Decisions

`if` runs some lines only when a condition is true. `elif` (short for "else if") adds another condition. `else` covers everything that is left.

```python
amount = 900_000
if amount <= 0:
    size = "bad"
elif amount < 1_000_000:
    size = "small"
elif amount < 10_000_000:
    size = "medium"
else:
    size = "large"
print(amount, size)
```

```text
900000 small
```

Python checks the conditions from top to bottom. It takes the **first** one that is true and skips the rest, so the order matters. `900_000` is also below `10_000_000`, but Python never gets to that line.

The comparisons are `==`, `!=` (not equal), `<`, `<=`, `>` and `>=`. Join them with `and`, `or` and `not`. SQL has the same three words.

```python
status = "confirmed"
nights = 7
if status == "confirmed" and nights >= 7:
    print("long confirmed stay")
if status != "cancelled" or nights > 30:
    print("keep")
if not status == "pending":
    print("not pending")
```

```text
long confirmed stay
keep
not pending
```

## Indentation is the block

A line with `if`, `elif`, `else` or `for` ends with a colon. The lines under it that are **indented** by four spaces belong to it. They are its **block**. The first line that is not indented ends the block.

```python
nights = 10
if nights >= 7:
    print("long stay")
    print("  inside the block")
print("after the block")
```

```text
long stay
  inside the block
after the block
```

With `nights = 2`, only `after the block` is printed.

## Loops

`for city in ["Hue", "Hanoi"]:` runs the block once for each item. On each turn the name `city` holds the next item. With a list of dictionaries, `for booking in bookings:` gives you one row on each turn.

```python
bookings = [
    {"booking_id": "B0001", "city": "Hoi An"},
    {"booking_id": "B0002", "city": "Sa Pa"},
]
for booking in bookings:
    print(booking["city"])
print("done")
```

```text
Hoi An
Sa Pa
done
```

## The running total

To add up values, set a total to 0 **before** the loop and add to it inside the loop. To count rows per group, keep a dictionary and use `get` with the default 0. This is `SUM` with `WHERE`, and `COUNT(*)` with `GROUP BY`, written out by hand.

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

```text
9 {'Hue': 3, 'Hanoi': 1}
```

`counts.get(city, 0)` gives the count so far, or 0 the first time a city appears. Every booking is counted. Only confirmed ones add nights to `total`.

`total += booking["nights"]` is a shorter way to write `total = total + booking["nights"]`. You will see `+=` in later lessons.

![Four bookings reach the check if status == "confirmed" one by one. Three pass and the total grows from 0 to 3, 5 and 9. The cancelled booking of 7 nights is turned away and the total stays 5.](../../images/stage2/if_and_for/01_running_total.png)

## Count and leave

`range(3)` gives the numbers 0, 1 and 2. Use it to repeat something a fixed number of times.

```python
for number in range(3):
    print(number)
```

```text
0
1
2
```

`continue` skips to the next item. `break` ends the loop.

```python
for nights in [2, 0, 3, 99, 4]:
    if nights == 0:
        continue
    if nights > 30:
        break
    print("kept", nights)
```

```text
kept 2
kept 3
```

The 0 is skipped. The loop stops at 99, so the 4 is never read.

## Common mistakes

- **Writing `if status = "confirmed":`.** A single `=` stores a value. To compare, use `==`. Python stops with `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?`
- **Forgetting to indent.** Python stops with `IndentationError: expected an indented block after 'if' statement on line 1` (with your line number).
- **Setting `total = 0` inside the loop.** The total starts again on every turn, so at the end it holds only the last value. With the four bookings above you get 4.
- **Checking the widest case first.** If `amount > 500_000` comes before `amount > 1_000_000`, the second branch never runs.

Press `n` and do the exercise.
