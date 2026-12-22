"""Exercise: Price a stay

Finish stay_cost. It returns the cost of a stay in VND, as a whole number:

    - nights times price_per_night
    - 10% off that part when the stay is 7 nights or longer
    - plus cleaning_fee, which never gets the discount

To take 10% off and stay with whole numbers: amount * 90 // 100

Run it:   python exercises/stage3/stay_cost.py
Check it: press v in the course window.
"""


def stay_cost(price_per_night, nights, cleaning_fee=150_000):
    """Return the cost of a stay in VND."""
    # TODO


if __name__ == "__main__":
    print(stay_cost(850_000, 3))  # should show 2700000
    print(stay_cost(500_000, 7))  # should show 3300000
