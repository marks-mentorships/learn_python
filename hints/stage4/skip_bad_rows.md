## Hint 1

`int()` already knows which values are not whole numbers: it raises an error for them. Try it on `""` and `"two"` in the `python` prompt and note the name of the error.

## Hint 2

Put only the conversion inside `try`. In the `except` for that one error, append the row to `bad`. In `else`, append a row with the number to `good`.

## Hint 3

`try:` `nights = int(row["nights"])`, `except ValueError:` `bad.append(row)`, `else:` `good.append({**row, "nights": nights})`. `{**row, "nights": nights}` is a copy of the row with one value replaced.
