import duckdb
import pytest

from checks.helpers import DATA, check, load


def query(db, sql):
    try:
        with duckdb.connect(db, read_only=True) as con:  # read_only fails while the learner's connection is still open
            return con.execute(sql).fetchall()
    except duckdb.ConnectionException:
        pytest.fail("the database is still open: use `with duckdb.connect(db_path) as con:`")
    except (duckdb.IOException, duckdb.CatalogException):
        pytest.fail("no table called bookings in the database file db_path")


def test_loads_the_rows(tmp_path):
    db = str(tmp_path / "a.duckdb")
    check("load_bookings(...)", load("stage6", "load_table").load_bookings(str(DATA / "bookings.csv"), db), 600)
    check("the sum of amount_vnd in the table", int(query(db, "SELECT SUM(amount_vnd) FROM bookings")[0][0]), 1_911_200_000)


def test_second_run_changes_nothing(tmp_path):
    db, load_bookings = str(tmp_path / "a.duckdb"), load("stage6", "load_table").load_bookings
    load_bookings(str(DATA / "bookings.csv"), db)
    check("the row count after the second run", load_bookings(str(DATA / "bookings.csv"), db), 600)
    check("the rows in the table", query(db, "SELECT COUNT(*) FROM bookings"), [(600,)])


def test_new_file_replaces_the_old_rows(tmp_path):
    db, load_bookings = str(tmp_path / "a.duckdb"), load("stage6", "load_table").load_bookings
    load_bookings(str(DATA / "bookings.csv"), db)
    small = tmp_path / "small.csv"
    small.write_text("booking_id,nights\nB1,2\nB2,3\n", encoding="utf-8")
    check("the row count for a file with 2 rows", load_bookings(str(small), db), 2)
    check("the rows in the table", query(db, "SELECT booking_id, nights FROM bookings ORDER BY 1"), [("B1", 2), ("B2", 3)])
