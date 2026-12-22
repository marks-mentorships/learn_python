## Hint 1

One loop does both jobs. Every booking is counted. Only some are added to `revenue`.

## Hint 2

Inside the loop, count with `count_by_status.get(status, 0) + 1`. Then use an `if` for the confirmed ones.

## Hint 3

Start with `for booking in bookings:` and `status = booking["status"]`. Then `count_by_status[status] = count_by_status.get(status, 0) + 1`. Last, `if status == "confirmed":` and add `booking["amount_vnd"]` to `revenue`.
