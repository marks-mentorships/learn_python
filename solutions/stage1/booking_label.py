booking_id = "B0001"
city = "Hoi An"
nights = 3
amount_text = "2550000"
city_total = 20_000_000

amount = int(amount_text)
label = f"{booking_id} | {city} | {nights} nights | {amount:,} VND | {amount / city_total:.1%} of city"

print(label)
