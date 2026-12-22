booking = {"booking_id": "B0001", "nights": 3, "price_vnd": 850_000, "status": "pending"}

booking["amount_vnd"] = booking["nights"] * booking["price_vnd"]
booking["status"] = "confirmed"
note = booking.get("note", "none")

print(booking, note)
