## Hint 1

Four steps in this order: filter, sort, pick the columns, take the first `n`. Print the result after each step.

## Hint 2

Put parentheses around each condition and join them with `&`. `sort_values` takes a list of columns and a list for `ascending`. Two pairs of brackets pick several columns: `df[["a", "b"]]`.

## Hint 3

`ranked = bookings[(bookings["status"] == "confirmed") & (bookings["nights"] >= 3)].sort_values(["amount_vnd", "booking_id"], ascending=[False, True])`. Then `ranked[["booking_id", "nights", "amount_vnd"]].head(n).reset_index(drop=True)`.
