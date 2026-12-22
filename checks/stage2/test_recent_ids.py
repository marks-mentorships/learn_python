from checks.helpers import check, load_with


def run(ids, new_id):
    return load_with("stage2", "recent_ids", booking_ids=ids, new_id=new_id)


def test_new_id_is_added():
    values = run(["B0001", "B0002", "B0003", "B0004", "B0005"], "B0006")
    check("booking_ids", values["booking_ids"], ["B0001", "B0002", "B0003", "B0004", "B0005", "B0006"])
    check("how_many", values["how_many"], 6)


def test_oldest_and_newest():
    values = run(["B0001", "B0002", "B0003", "B0004", "B0005"], "B0006")
    check("oldest", values["oldest"], "B0001")
    check("newest_three", values["newest_three"], ["B0004", "B0005", "B0006"])


def test_a_list_of_another_length():
    values = run(["B0100", "B0101", "B0102"], "B0200")
    got = (values["how_many"], values["oldest"], values["newest_three"])
    check("(how_many, oldest, newest_three) for a list of 3 plus 1", got, (4, "B0100", ["B0101", "B0102", "B0200"]))
