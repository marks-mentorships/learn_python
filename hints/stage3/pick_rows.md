## Hint 1

All three start with `return` and loop over `bookings`. The brackets decide what you build: `[ ]` a list, `{key: value}` a dictionary, `{value}` a set.

## Hint 2

Only the first function needs an `if`. For the cities, build a set first, then pass it to a function that returns an ordered list.

## Hint 3

`return [b["booking_id"] for b in bookings if b["status"] == "confirmed"]`. The second is `{b["booking_id"]: ... for b in bookings}`. The third is `sorted({b["city"] for b in bookings})`.
