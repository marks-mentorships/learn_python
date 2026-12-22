bookings = [
    {"booking_id": "B0001", "status": "confirmed", "amount_vnd": 2_550_000},
    {"booking_id": "B0002", "status": "cancelled", "amount_vnd": 900_000},
    {"booking_id": "B0003", "status": "confirmed", "amount_vnd": 1_200_000},
    {"booking_id": "B0004", "status": "pending", "amount_vnd": 500_000},
]

revenue = 0
count_by_status = {}

for booking in bookings:
    status = booking["status"]
    count_by_status[status] = count_by_status.get(status, 0) + 1
    if status == "confirmed":
        revenue = revenue + booking["amount_vnd"]

print(revenue, count_by_status)
