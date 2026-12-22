from checks.helpers import check, load_with


def label(nights):
    return load_with("stage2", "stay_label", nights=nights)["label"]


def test_middle_of_each_group():
    for nights, expected in ((1, "short"), (4, "standard"), (10, "long")):
        check(f"label for {nights} nights", label(nights), expected)


def test_edges_of_each_group():
    for nights, expected in ((2, "short"), (3, "standard"), (6, "standard"), (7, "long")):
        check(f"label for {nights} nights", label(nights), expected)


def test_invalid():
    for nights in (0, -2):
        check(f"label for {nights} nights", label(nights), "invalid")
