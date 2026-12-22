import duckdb
import pytest

from checks.helpers import DATA, check, load


@pytest.fixture
def db(tmp_path):
    path = str(tmp_path / "homestay.duckdb")
    with duckdb.connect(path) as con:
        con.execute("CREATE TABLE bookings AS SELECT * FROM read_csv($path) ORDER BY booking_id DESC", {"path": str(DATA / "bookings.csv")})
    return path


def export(db, month, tmp_path):
    out = tmp_path / f"{month}.parquet"
    count = load("stage6", "export_parquet").export_month(db, month, str(out))
    if not out.exists():
        pytest.fail("export_month did not write out_path")
    if out.read_bytes()[:4] != b"PAR1":
        pytest.fail("out_path is not a Parquet file: add (FORMAT parquet) to COPY")
    return count, duckdb.sql("SELECT * FROM read_parquet($out)", params={"out": str(out)})


def test_march(db, tmp_path):
    count, table = export(db, "2026-03", tmp_path)
    check("the returned count for 2026-03", count, 78)
    check("the rows in the file", len(table.fetchall()), 78)


def test_columns_and_order(db, tmp_path):
    table = export(db, "2026-06", tmp_path)[1]
    check("the columns", table.columns, ["booking_id", "check_in", "nights", "amount_vnd"])
    ids = [row[0] for row in table.fetchall()]
    check("the rows are in order of booking_id", ids == sorted(ids), True)
    check("the number of rows for 2026-06", len(ids), 80)


def test_month_without_bookings(db, tmp_path):
    check("the returned count for 2027-01", export(db, "2027-01", tmp_path)[0], 0)
