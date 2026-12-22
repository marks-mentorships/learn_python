## Hint 1

Write it as four steps with one variable each: filter, merge, group, sort. It is the same order as the SQL you would write.

## Hint 2

`merge` needs `on="listing_id"` and the `validate` argument. `agg` takes `new_name=("column", "function")` pairs.

## Hint 3

`joined = confirmed.merge(listings, on="listing_id", how="left", validate="many_to_one")`. Then `joined.groupby("city", as_index=False).agg(stays=("booking_id", "count"), revenue_vnd=("amount_vnd", "sum"))`. Then sort and `reset_index(drop=True)`.
