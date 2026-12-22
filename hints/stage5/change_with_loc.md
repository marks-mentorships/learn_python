## Hint 1

The marked line does two steps: pick rows, then set a column on what came out. The second step works on a temporary table. You need one step that names the rows and the column together.

## Hint 2

The form is `table.loc[rows, "column"] = value`. The rows part is the same condition as before. For the second task, look at the first line of the function.

## Hint 3

`result = bookings.copy()`, then `result.loc[result["status"] == "cancelled", "amount_vnd"] = 0`.
