"""Exercise: Text to amount

A sheet holds amounts as text. Finish parse_amount so that it returns:

    "1,250,000 VND"  ->  1250000
    " 900000 "       ->  900000
    "0"              ->  0
    ""  or  "   "    ->  None
    None             ->  None

Run it:   python exercises/stage3/parse_amount.py
Check it: press v in the course window.
"""


def parse_amount(text):
    """Return the amount as a whole number, or None when there is no value."""
    # TODO


if __name__ == "__main__":
    for value in ["1,250,000 VND", " 900000 ", "0", "", None]:
        print(repr(value), "->", parse_amount(value))
