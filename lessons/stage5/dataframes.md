# DataFrames

## A table in one variable

**pandas** is a Python library for tables. A **DataFrame** is one table with rows and named columns. Each column is a **Series**: a list of values with one type. `pd` is the usual short name for pandas.

## Load and look

Put the code on this page in your own file, or type it at the `>>>` prompt of `python`. Run it from the course folder.

```python
import pandas as pd

bookings = pd.read_csv("data/bookings.csv", parse_dates=["check_in"])
print(bookings.shape)
print(bookings[["booking_id", "check_in", "nights", "amount_vnd"]].head())
```

```text
(600, 8)
  booking_id   check_in  nights  amount_vnd
0      B0001 2026-01-18       3     4950000
1      B0002 2026-03-01      10    17700000
2      B0003 2026-02-11       3     2760000
3      B0004 2026-06-24       2     1880000
4      B0005 2026-03-04       1     1230000
```

- `read_csv` reads the file into a DataFrame.
- `parse_dates=["check_in"]` turns that column into real dates. Without it, `check_in` is text.
- `.shape` is (rows, columns).
- `.head()` gives the first five rows.
- A list of names inside the brackets picks those columns. That is why there are two pairs of brackets.

`.dtypes` shows the type of each column:

```python
print(bookings.dtypes)
```

```text
booking_id                str
listing_id                str
guest_email               str
check_in       datetime64[us]
nights                  int64
guests                  int64
status                    str
amount_vnd              int64
dtype: object
```

`str` is text. `int64` is a whole number. `datetime64[us]` is a date with a time. The last line, `dtype: object`, describes this printed list and not one of your columns.

## Whole columns at once

One line of math works on every row. You do not write a loop.

```python
first = bookings.head(3).copy()
first["price_per_night"] = first["amount_vnd"] / first["nights"]
print(first[["booking_id", "nights", "amount_vnd", "price_per_night"]])
```

```text
  booking_id  nights  amount_vnd  price_per_night
0      B0001       3     4950000        1650000.0
1      B0002      10    17700000        1770000.0
2      B0003       3     2760000         920000.0
```

`first["price_per_night"] = ...` adds a new column. `.copy()` makes `first` a table of its own, so `bookings` stays as it is.

A column of day counts becomes a column of time spans with `pd.to_timedelta`. A date plus a time span is a date:

```python
first["check_out"] = first["check_in"] + pd.to_timedelta(first["nights"], unit="D")
print(first[["check_in", "nights", "check_out"]])
```

```text
    check_in  nights  check_out
0 2026-01-18       3 2026-01-21
1 2026-03-01      10 2026-03-11
2 2026-02-11       3 2026-02-14
```

## Filter and sort

A comparison on a column gives one `True` or `False` per row. Put that column inside the brackets and you keep the `True` rows. It is the `WHERE` of pandas.

![Five bookings with their index numbers 0 to 4. A column of True and False values for nights == 3 stands next to them. The two True rows move into a smaller table and keep index numbers 0 and 2.](../../images/stage5/dataframes/01_boolean_filter.png)

For two conditions, use `&` (and) or `|` (or). Put parentheses around **each** condition:

```python
long_stays = bookings[(bookings["status"] == "confirmed") & (bookings["nights"] >= 10)]
print(len(long_stays))
print(long_stays[["booking_id", "nights", "amount_vnd"]].head(3))
```

```text
12
   booking_id  nights  amount_vnd
1       B0002      10    17700000
5       B0006      10     9900000
13      B0014      10     8200000
```

Without the parentheses, Python joins `"confirmed" & bookings["nights"]` first, and you get an error.

`sort_values` is `ORDER BY`. Give a list of columns and one `True` or `False` for each. `False` means highest first:

```python
ranked = long_stays.sort_values(["amount_vnd", "booking_id"], ascending=[False, True])
print(ranked[["booking_id", "amount_vnd"]].head(3))
```

```text
    booking_id  amount_vnd
210      B0211    18200000
1        B0002    17700000
101      B0102    16500000
```

## Change some rows with `.loc`

`.loc[rows, "column"]` names the rows and the column in one step. Use it to change values:

```python
table = pd.DataFrame({"status": ["confirmed", "cancelled"], "amount_vnd": [900, 500]})
table.loc[table["status"] == "cancelled", "amount_vnd"] = 0
print(table)
```

```text
      status  amount_vnd
0  confirmed         900
1  cancelled           0
```

Two steps do not work. This first picks rows, then sets a column on what came out:

```python
table = pd.DataFrame({"status": ["confirmed", "cancelled"], "amount_vnd": [900, 500]})
table[table["status"] == "cancelled"]["amount_vnd"] = 0
print(table)
```

The first step made a temporary copy. pandas changes the copy and throws it away. It prints a warning with your file name and line number, then this text. The program goes on:

```text
ChainedAssignmentError: A value is being set on a copy of a DataFrame or Series through chained assignment.
```

`table` is as it was:

```text
      status  amount_vnd
0  confirmed         900
1  cancelled         500
```

## The index

The numbers on the left are the **index**. They are labels, not positions. A filtered table keeps the old labels, so there are gaps:

```python
three = bookings.head(5)
three = three[three["nights"] == 3]
print(three[["booking_id", "nights"]])
print(three.reset_index(drop=True)[["booking_id", "nights"]])
```

```text
  booking_id  nights
0      B0001       3
2      B0003       3
  booking_id  nights
0      B0001       3
1      B0003       3
```

`.reset_index(drop=True)` numbers the rows again from 0. `drop=True` throws the old numbers away instead of keeping them as a column.

## Common mistakes

- **`and` instead of `&`.** `and` needs one `True` or `False`, and a column has many. You get `ValueError: The truth value of a Series is ambiguous.` The same goes for `or` and `|`.
- **Missing parentheses** around a condition.
- **`df[rows]["column"] = value`.** It changes nothing. Use `df.loc[rows, "column"] = value`.
- **Changing the table a caller passed in.** Inside a function, start with `df = df.copy()`.
- **Forgetting that most methods return a new table.** `df.sort_values(...)` leaves `df` unsorted. Store the result.

Press `n` and do the exercise.
