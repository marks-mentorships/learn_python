import duckdb


def export_month(db_path, month, out_path):
    """Write one month of confirmed bookings to out_path and return the row count."""
    with duckdb.connect(db_path) as con:
        con.execute(
            """
            COPY (
                SELECT booking_id, check_in, nights, amount_vnd
                FROM bookings
                WHERE status = 'confirmed' AND strftime(check_in, '%Y-%m') = $month
                ORDER BY booking_id
            ) TO $out (FORMAT parquet)
            """,
            {"month": month, "out": out_path},
        )
        return con.execute("SELECT COUNT(*) FROM read_parquet($out)", {"out": out_path}).fetchall()[0][0]
