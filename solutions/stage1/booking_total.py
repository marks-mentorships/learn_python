price_per_night = 850_000
nights = 17
cleaning_fee = 150_000

total = price_per_night * nights + cleaning_fee
deposit = round(total * 0.3)
full_weeks = nights // 7
extra_nights = nights % 7

print(total, deposit, full_weeks, extra_nights)
