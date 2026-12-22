"""Exercise: The change that does nothing

zero_cancelled should set amount_vnd to 0 for each cancelled booking. Run this file:
pandas prints a ChainedAssignmentError warning, and the amounts do not change.

    1. Fix the marked line with .loc.
    2. The caller's table must not change: work on a copy of it.

Run it:   python exercises/stage5/change_with_loc.py
Check it: press v in the course window.
"""

import pandas as pd


def zero_cancelled(bookings):
    """Return a copy of bookings where cancelled rows have amount_vnd 0."""
    result = bookings
    result[result["status"] == "cancelled"]["amount_vnd"] = 0  # TODO: this changes nothing
    return result


if __name__ == "__main__":
    table = pd.DataFrame({"status": ["confirmed", "cancelled"], "amount_vnd": [900, 500]})
    print(zero_cancelled(table))
    print("the caller's table:")
    print(table)
