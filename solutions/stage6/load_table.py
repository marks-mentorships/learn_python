import duckdb


def load_bookings(csv_path, db_path):
    """Load the CSV file into the table bookings and return its row count."""
    with duckdb.connect(db_path) as con:
        con.execute("CREATE OR REPLACE TABLE bookings AS SELECT * FROM read_csv($path)", {"path": str(csv_path)})
        return con.execute("SELECT COUNT(*) FROM bookings").fetchall()[0][0]
