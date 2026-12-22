## Hint 1

Follow the numbered list from top to bottom, one line per step. Print `len(df)` after steps 1 and 5: you should see 600 and then 577.

## Hint 2

The tools are all in the lesson: `drop_duplicates`, `.str.strip().str.lower()`, `.str.replace(",", "")` inside `pd.to_numeric`, `pd.to_datetime` with `errors="coerce"`, `dropna(subset=[...])`, `astype("int64")`.

## Hint 3

Start with `df = raw.drop_duplicates().copy()`. The two harder lines are `df["check_in"] = pd.to_datetime(df["check_in"], format="%Y-%m-%d", errors="coerce")` and `df = df.dropna(subset=["nights", "check_in"])`. Change the type of `nights` after that.
