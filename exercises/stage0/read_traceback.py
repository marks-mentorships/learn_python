"""Exercise: Read the error, fix the line

This script should print:

    Booking B0001: 3 nights, 2550000 VND

It has two mistakes. Run it, read the LAST line of the error, then find the line
number in the nearest `File` line above it. Fix that line and run it again.
A new error means progress.

Keep the first three lines as they are.

Run it:   python exercises/stage0/read_traceback.py
Check it: press v in the course window.
"""

booking_id = "B0001"
nights = "3"
price = 850000

total = int(nigths) * price
print("Booking " + booking_id + ": " + nights + " nights, " + total + " VND")
