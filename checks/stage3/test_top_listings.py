from checks.helpers import check, load


def rows():
    return [{"name": name, "price_vnd": price} for name, price in (("D", 5), ("C", 9), ("A", 7), ("B", 9), ("E", 1))]


def test_highest_price_first():
    check("top_listings(rows, 1) for one clear winner", load("stage3", "top_listings").top_listings(rows()[2:3] + rows()[4:], 1), ["A"])


def test_ties_go_by_name():
    check("top_listings(rows, 3)", load("stage3", "top_listings").top_listings(rows(), 3), ["B", "C", "A"])


def test_default_is_three_and_short_lists_work():
    top_listings = load("stage3", "top_listings").top_listings
    check("top_listings(rows) without n", top_listings(rows()), ["B", "C", "A"])
    check("top_listings with n=10 and 5 rows", top_listings(rows(), 10), ["B", "C", "A", "D", "E"])


def test_the_given_list_keeps_its_order():
    given = rows()
    result = load("stage3", "top_listings").top_listings(given, 2)
    check("top_listings(rows, 2)", result, ["B", "C"])
    check("the names in your input list after the call", [row["name"] for row in given], ["D", "C", "A", "B", "E"])
