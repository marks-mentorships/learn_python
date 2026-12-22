booking_ids = ["B0001", "B0002", "B0003", "B0004", "B0005"]
new_id = "B0006"

booking_ids.append(new_id)

how_many = len(booking_ids)
oldest = booking_ids[0]
newest_three = booking_ids[-3:]

print(how_many, oldest, newest_three)
