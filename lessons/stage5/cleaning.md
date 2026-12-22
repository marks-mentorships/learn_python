# Cleaning a raw file

`data/bookings_raw.csv` holds the same bookings as `data/bookings.csv`, but damaged. There are five usual problems. You find them first, then repair them one by one.

## Look first

```python
import pandas as pd

raw = pd.read_csv("data/bookings_raw.csv")
print(len(raw))
print(raw.dtypes)
```

```text
620
booking_id         str
listing_id         str
guest_email        str
check_in           str
nights         float64
guests           int64
status             str
amount_vnd         str
dtype: object
```

`amount_vnd` should be a whole number, but it is `str`. One value with a comma turns the whole column into text. `nights` is `float64`, a decimal number, because some values are missing.

```python
print(raw["status"].value_counts())
print(raw.isna().sum())
print(raw.duplicated().sum())
```

```text
status
confirmed     420
cancelled      83
pending        57
 Confirmed     20
confirmed      16
CONFIRMED      11
CANCELLED       8
PENDING         5
Name: count, dtype: int64
booking_id      0
listing_id      0
guest_email     0
check_in        0
nights         15
guests          0
status          0
amount_vnd      0
dtype: int64
20
```

- `.value_counts()` counts each different value. Here three statuses are written in eight ways. `confirmed` shows twice because one of them has a space at the end.
- `.isna()` marks missing values. `.sum()` counts them per column.
- `.duplicated()` marks a row that is equal to an earlier row in every column.

## Repeated rows

`drop_duplicates()` removes those rows:

```python
df = raw.drop_duplicates().copy()
print(len(df))
```

```text
600
```

## Messy text

`.str` runs a string method on every row. `strip` removes spaces at the ends. `lower` makes lowercase:

```python
df["status"] = df["status"].str.strip().str.lower()
print(df["status"].value_counts())
```

```text
status
confirmed    453
cancelled     86
pending       61
Name: count, dtype: int64
```

## Numbers stored as text

Remove the commas, then turn the text into numbers with `pd.to_numeric`:

```python
print(df["amount_vnd"].head(3).tolist())
df["amount_vnd"] = pd.to_numeric(df["amount_vnd"].str.replace(",", ""))
print(df["amount_vnd"].dtype)
```

```text
['6500000', '830000', '3300000']
int64
```

`pd.to_numeric` stops with an error at a value that is not a number. With `errors="coerce"`, it puts a missing value there instead and goes on:

```python
amounts = pd.Series(["830000", "6,500,000"])
print(pd.to_numeric(amounts, errors="coerce"))
```

```text
0    830000.0
1         NaN
dtype: float64
```

The second amount was a good number with commas. Now it is `NaN`, with no warning.

## Dates

`pd.to_datetime` turns text into dates. `format` says how the text looks: year, month, day.

```python
dates = pd.Series(["2026-05-23", "not given"])
print(pd.to_datetime(dates, format="%Y-%m-%d", errors="coerce"))
```

```text
0   2026-05-23
1          NaT
dtype: datetime64[us]
```

A bad date becomes `NaT`, the missing value for dates.

```python
df["check_in"] = pd.to_datetime(df["check_in"], format="%Y-%m-%d", errors="coerce")
print(df["check_in"].isna().sum())
```

```text
8
```

## Missing values

`dropna(subset=[...])` removes the rows that miss a value in one of those columns. `fillna(value)` fills the gaps with a value. Which one is right is a business question. Here a booking without nights or a date is not usable, so we remove it.

```python
df = df.dropna(subset=["nights", "check_in"])
df["nights"] = df["nights"].astype("int64")
print(len(df), df["nights"].dtype)
```

```text
577 int64
```

`.astype("int64")` changes the type to whole numbers. Do it after you remove the missing values. A missing value cannot be a whole number of this type, so pandas raises an error.

## Count what you drop

Print the row count after each step. Then you can say where every row went.

![A funnel for bookings_raw.csv: 620 rows, minus 20 repeated rows leaves 600, minus 15 without nights leaves 585, minus 8 without a date leaves 577 clean rows.](../../images/stage5/cleaning/01_row_funnel.png)

`errors="coerce"` without a count hides problems. Count the missing values right after you use it.

## Common mistakes

- **`errors="coerce"` before removing commas.** Good amounts become `NaN`.
- **Calling a method and not storing the result.** `df.dropna(...)` leaves `df` as it was. Write `df = df.dropna(...)`.
- **Forgetting `.str`.** A column has no `.lower()`. Write `.str.lower()`, and use `.str` again for each string method.
- **Changing the raw table.** Keep `raw` as it is and work on a copy. Then you can compare.

Press `n` and do the exercise.
