## Hint 1

One line reads the file. One line per new column follows. Do not write a loop.

## Hint 2

`pd.read_csv` has an argument called `parse_dates` that takes a list of column names. Dates plus a timedelta column give dates.

## Hint 3

`df = pd.read_csv(path, parse_dates=["check_in"])`, then `df["price_per_night"] = df["amount_vnd"] / df["nights"]`, then `df["check_out"] = df["check_in"] + pd.to_timedelta(df["nights"], unit="D")`. Return `df`.
