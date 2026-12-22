# Variables and numbers

To try any code on this page, open your second tab, type `python`, and paste the lines at the `>>>` prompt. Type `exit()` to leave.

## Variables

A **variable** is a name for a value.

```python
nights = 3
print(nights)
nights = 4
print(nights)
```

```text
3
4
```

- `nights = 3` gives the value `3` the name `nights`.
- `=` stores a value. It does not ask whether two things are equal. That is `==`, which you meet in the next lesson.
- A later line can give the same name a new value. The old value is gone.
- Write names in lowercase words with underscores, such as `price_per_night`.

In SQL you name a column with `AS`. In Python you name any value with `=`, and you use the name on later lines.

## Number types

An **int** is a whole number. A **float** is a number with a decimal point. `type(x)` shows which one you have.

```python
price = 850_000
rating = 4.8
print(price)
print(type(price))
print(type(rating))
```

```text
850000
<class 'int'>
<class 'float'>
```

`850_000` is the same number as `850000`. The underscore only makes it easier to read. Python does not print it back.

## Operators

`+`, `-`, `*` and `/` work as you expect. Two more are useful: `//` divides and drops the remainder, and `%` gives the remainder.

```python
print(850_000 + 150_000)
print(850_000 - 150_000)
print(850_000 * 3)
print(17 / 7)
print(17 // 7)
print(17 % 7)
```

```text
1000000
700000
2550000
2.4285714285714284
2
3
```

17 nights are 2 full weeks and 3 extra nights.

![17 nights drawn as 17 small boxes in rows of 7. Two full rows are labelled 17 // 7 = 2. The three boxes left over are labelled 17 % 7 = 3.](../../images/stage1/names_and_numbers/01_weeks_and_nights.png)

`/` always gives a float, even when the division is exact. `//` between two ints gives an int.

```python
print(6 / 2)
print(6 // 2)
```

```text
3.0
3
```

## Floats are not exact

A computer stores most decimals as a close approximation.

```python
print(0.1 + 0.2)
```

```text
0.30000000000000004
```

So keep money in whole units. VND has no cents, so amounts in this course are ints.

`round(x)` turns a float into the nearest whole number. A value exactly halfway goes to the even neighbour.

```python
print(round(2549999.7))
print(round(2.5))
print(round(3.5))
```

```text
2550000
2
4
```

## Worked example

A guest stays 17 nights at 850,000 VND a night.

```python
nights = 17
price = 850_000
print(nights * price)
print(nights // 7, nights % 7)
print(6 / 2)
print(0.1 + 0.2)
```

```text
14450000
2 3
3.0
0.30000000000000004
```

`print` with a comma between two values puts a space between them.

## Common mistakes

- **Using a name before it has a value.** Python runs from top to bottom. The line that stores the value must come first, or you get `NameError: name 'total' is not defined`.
- **Commas inside numbers.** `850,000` is two values, `850` and `000`, not one number. `print(850,000)` shows `850 0`. Write `850_000` or `850000`.
- **Expecting `6 / 2` to be `3`.** It is `3.0`. Use `//` when you need a whole number of weeks, rows or pages.

Press `n` and do the exercise.
