## Hint 1

You add a key and change a key in the same way: `booking["name"] = value`.

## Hint 2

The amount uses two values that are already in the dictionary: `booking["nights"]` and `booking["price_vnd"]`. For the note, `booking["note"]` would crash when the key is missing. Look for `.get()` in the lesson.

## Hint 3

`booking["amount_vnd"] = booking["nights"] * booking["price_vnd"]` and `note = booking.get("note", "none")`.
