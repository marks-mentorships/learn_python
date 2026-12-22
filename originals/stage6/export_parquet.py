"""Exercise: Export one month to Parquet

db_path is a database file with the table bookings. Finish
export_month(db_path, month, out_path). It writes the confirmed bookings with a
check_in in that month ("2026-03") to a Parquet file, ordered by booking_id, with
these columns:

    booking_id, check_in, nights, amount_vnd

It returns the number of rows in the file.
COPY ( your query ) TO $out (FORMAT parquet) writes the file. $out and $month are
parameters.

Do load_table first and run it: it makes workspace/homestay.duckdb.

Run it:   python exercises/stage6/export_parquet.py
Check it: press v in the course window.
"""

import duckdb


def export_month(db_path, month, out_path):
    """Write one month of confirmed bookings to out_path and return the row count."""
    # TODO


if __name__ == "__main__":
    print(export_month("workspace/homestay.duckdb", "2026-03", "workspace/bookings_2026-03.parquet"))
