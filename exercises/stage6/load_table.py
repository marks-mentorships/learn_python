"""Exercise: Load a table you can load again

Finish load_bookings(csv_path, db_path). It:

    1. opens the database file db_path and closes it again at the end
    2. creates the table bookings from the CSV file, with all its columns.
       If the table is already there, it is replaced.
    3. returns the number of rows in the table

Running it twice must give the same table, not twice the rows.
FROM read_csv($path) reads the file whose name is in the parameter path.

Run it:   python exercises/stage6/load_table.py
          (it writes homestay.duckdb in the workspace/ folder)
Check it: press v in the course window.
"""

from pathlib import Path

import duckdb


def load_bookings(csv_path, db_path):
    """Load the CSV file into the table bookings and return its row count."""
    # TODO


if __name__ == "__main__":
    Path("workspace").mkdir(exist_ok=True)
    print(load_bookings("data/bookings.csv", "workspace/homestay.duckdb"))
