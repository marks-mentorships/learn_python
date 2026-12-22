"""Exercise: Complete a booking

booking is one row of the bookings table.

    1. Add the key "amount_vnd" to booking: its nights times its price_vnd.
    2. Change its "status" to "confirmed".
    3. Set note to the booking's "note". Not every booking has one: use "none"
       when the key is missing.

The check runs your file again with other bookings.

Run it:   python exercises/stage2/booking_record.py
Check it: press v in the course window.
"""

booking = {"booking_id": "B0001", "nights": 3, "price_vnd": 850_000, "status": "pending"}

# TODO: add "amount_vnd"
# TODO: change "status"
note = None  # TODO

print(booking, note)
