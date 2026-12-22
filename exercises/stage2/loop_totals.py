"""Exercise: Totals with a loop

Go through bookings with one for loop and work out:

    revenue          the sum of amount_vnd, for confirmed bookings only
    count_by_status  how many bookings have each status, for example
                     {"confirmed": 2, "cancelled": 1}

The check runs your file again with other bookings, and with an empty list.

Run it:   python exercises/stage2/loop_totals.py
Check it: press v in the course window.
"""

bookings = [
    {"booking_id": "B0001", "status": "confirmed", "amount_vnd": 2_550_000},
    {"booking_id": "B0002", "status": "cancelled", "amount_vnd": 900_000},
    {"booking_id": "B0003", "status": "confirmed", "amount_vnd": 1_200_000},
    {"booking_id": "B0004", "status": "pending", "amount_vnd": 500_000},
]

revenue = 0
count_by_status = {}

# TODO: write the loop

print(revenue, count_by_status)
