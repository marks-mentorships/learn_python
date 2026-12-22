"""Exercise: Use another file

price_tools.py, in this folder, has two functions. Open it and read them.

    1. Import to_usd and format_vnd from price_tools.
    2. Finish price_line. price_line("B0001", 2550000) returns this text, using
       both functions:
           B0001: 2,550,000 VND (100.39 USD)
    3. Move the last line of this file into an  if __name__ == "__main__":  block.
       Then a script that imports price_line does not print anything.

Run it:   python exercises/stage3/price_report.py
Check it: press v in the course window.
"""

# TODO: the import


def price_line(booking_id, amount_vnd):
    """Return one line of the price report."""
    # TODO


print(price_line("B0001", 2_550_000))
