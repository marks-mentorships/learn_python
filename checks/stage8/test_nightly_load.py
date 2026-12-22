import duckdb
import pytest

from checks.helpers import check, load

GOOD = [{"booking_id": "B1", "check_in": "2026-03-02", "status": "confirmed", "amount_vnd": 100},
        {"booking_id": "B2", "check_in": "2026-03-09", "status": "pending", "amount_vnd": 250}]


@pytest.fixture
def db(tmp_path):
    return str(tmp_path / "nightly.duckdb")


def table(db):
    try:
        with duckdb.connect(db, read_only=True) as con:
            return con.execute("SELECT strftime(check_in, '%Y-%m') AS m, COUNT(*), SUM(amount_vnd)::BIGINT FROM bookings GROUP BY m ORDER BY m").fetchall()
    except duckdb.ConnectionException:
        pytest.fail("the database is still open: use `with duckdb.connect(db_path) as con:`")
    except (duckdb.IOException, duckdb.CatalogException):
        pytest.fail("no table called bookings in the database file db_path")


def test_load_month(db):
    check("load_month(...)", load("stage8", "nightly_load").load_month(db, "2026-03", GOOD), 2)
    check("(month, rows, amount) in the table", table(db), [("2026-03", 2, 350)])


def test_run_twice_gives_the_same_table(api, db):
    run = load("stage8", "nightly_load").run
    check("run(...) for 2026-03", run(api.url, db, "2026-03"), 99)
    first = table(db)
    check("run(...) for 2026-03, second time", run(api.url, db, "2026-03"), 99)
    check("the table after the second run", table(db), first)


def test_other_months_stay(api, db):
    run = load("stage8", "nightly_load").run
    run(api.url, db, "2026-03")
    run(api.url, db, "2026-04")
    check("(month, rows) in the table", [row[:2] for row in table(db)], [("2026-03", 99), ("2026-04", 92)])


def test_a_failed_load_keeps_the_old_rows(db):
    load_month = load("stage8", "nightly_load").load_month
    load_month(db, "2026-03", GOOD)
    try:
        load_month(db, "2026-03", [GOOD[0], {**GOOD[1], "amount_vnd": "not a number"}])
    except duckdb.Error:
        return check("the table after a failed load (the old rows must still be there)", table(db), [("2026-03", 2, 350)])
    pytest.fail("a row that does not fit the table must raise DuckDB's error: do not hide it")


def test_empty_month_is_refused(api, db):
    module = load("stage8", "nightly_load")
    module.load_month(db, "2027-01", [{**GOOD[0], "check_in": "2027-01-05"}])
    try:
        module.run(api.url, db, "2027-01")
    except ValueError as error:
        check("the error text", str(error), "no bookings for 2027-01")
        return check("the table after the refused run", table(db), [("2027-01", 1, 100)])
    pytest.fail('run should raise ValueError("no bookings for 2027-01") when the API returns no rows')
