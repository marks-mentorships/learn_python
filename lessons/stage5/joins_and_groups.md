# Joins and groups

## From SQL to pandas

You know these already. pandas has its own name for each.

| SQL | pandas |
|---|---|
| `WHERE` | a filter: `df[condition]` |
| `JOIN` | `.merge()` |
| `GROUP BY` | `.groupby()` |
| `ORDER BY` | `.sort_values()` |

## `merge`

`bookings` has a `listing_id` but no city. The city is in `listings`. Here are two small tables:

```python
import pandas as pd

bookings = pd.DataFrame({"booking_id": ["B1", "B2", "B3"], "listing_id": ["L1", "L2", "L1"], "amount_vnd": [900, 400, 600]})
listings = pd.DataFrame({"listing_id": ["L1", "L2"], "city": ["Hue", "Hanoi"]})
joined = bookings.merge(listings, on="listing_id", how="left")
print(joined)
```

```text
  booking_id listing_id  amount_vnd   city
0         B1         L1         900    Hue
1         B2         L2         400  Hanoi
2         B3         L1         600    Hue
```

- `on="listing_id"` is the column to match, like `ON` in SQL.
- `how="left"` keeps every row of the left table, `bookings`. A booking without a match gets `NaN` (no value) as its city.
- The default is `how="inner"`. It drops bookings without a match, and it says nothing.

## Guard the join

If a listing appears twice in `listings`, each of its bookings appears twice in the result. Revenue grows, and there is no error.

```python
twice = pd.concat([listings, listings.head(1)])
print(len(bookings), len(bookings.merge(twice, on="listing_id", how="left")))
```

```text
3 5
```

`pd.concat` stacks tables. Here it adds a second row for `L1`. Three bookings became five rows.

`validate="many_to_one"` says: many bookings may point at one listing, but each `listing_id` must be only once in the right table. If not, pandas stops:

```python
bookings.merge(twice, on="listing_id", how="left", validate="many_to_one")
```

The last line of the error is shown below, followed by the repeated ids:

```text
pandas.errors.MergeError: Merge keys are not unique in right dataset; not a many-to-one merge
```

Also compare the row count before and after a join. It costs one line.

## `groupby` and `agg`

`groupby` puts the rows with the same value together. `agg` makes one row per group:

```python
joined = bookings.merge(listings, on="listing_id", how="left", validate="many_to_one")
totals = joined.groupby("city", as_index=False).agg(stays=("booking_id", "count"), revenue_vnd=("amount_vnd", "sum"))
print(totals)
```

```text
    city  stays  revenue_vnd
0  Hanoi      1          400
1    Hue      2         1500
```

Each part of `agg` reads `new_name=("column", "function")`. So `revenue_vnd=("amount_vnd", "sum")` is `SUM(amount_vnd) AS revenue_vnd`.

![Three bookings and two listings are joined on listing_id. The joined rows go into two groups, Hue and Hanoi, and each group becomes one result row: Hanoi 1 stay 400, Hue 2 stays 1500.](../../images/stage5/joins_and_groups/01_join_then_group.png)

The groups come out in alphabetical order. For another order, sort the result and number the rows again:

```python
print(totals.sort_values("revenue_vnd", ascending=False).reset_index(drop=True))
```

```text
    city  stays  revenue_vnd
0    Hue      2         1500
1  Hanoi      1          400
```

## Common mistakes

- **No `as_index=False`.** The group column becomes the index, not a normal column.
- **Filtering after the sum.** Remove the cancelled bookings before `groupby`. After it, the `status` column is gone.
- **Forgetting `how="left"`.** Rows without a match disappear.
- **No `validate`.** A repeated listing makes revenue too high.

Press `n` and do the exercise.
