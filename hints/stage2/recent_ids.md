## Hint 1

Add first, then count. Positions start at 0, and negative positions count from the end.

## Hint 2

`booking_ids.append(...)` stands on a line by itself, without `booking_ids =` in front. A slice from the third-last item to the end has nothing after the colon.

## Hint 3

`booking_ids.append(new_id)`, `how_many = len(booking_ids)`, `newest_three = booking_ids[-3:]`. `oldest` is the item at position 0.
