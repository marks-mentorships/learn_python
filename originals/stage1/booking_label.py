"""Exercise: Build a line for a report

Values from a CSV file arrive as text, even the numbers.

    amount  amount_text as a whole number
    label   text that looks exactly like this:

            B0001 | Hoi An | 3 nights | 2,550,000 VND | 12.8% of city

The percentage is amount divided by city_total, with one decimal.
The check runs your file again with other values.

Run it:   python exercises/stage1/booking_label.py
Check it: press v in the course window.
"""

booking_id = "B0001"
city = "Hoi An"
nights = 3
amount_text = "2550000"
city_total = 20_000_000

amount = None  # TODO
label = None  # TODO

print(label)
