## Hint 1

`csv.DictReader` already gives you one dictionary per row, with the column names as keys. You build a new, smaller one from each.

## Hint 2

Open the file with `newline=""` and `encoding="utf-8"`. Two of the four values need `int()`.

## Hint 3

Inside `with open(...) as f:`, loop `for row in csv.DictReader(f):` and append `{"booking_id": row["booking_id"], "check_in": row["check_in"], "nights": int(row["nights"]), "amount_vnd": int(row["amount_vnd"])}` to a list. Return the list after the loop.
