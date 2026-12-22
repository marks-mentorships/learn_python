"""Exercise: SQL on CSV files

Finish the SQL text. city_revenue(city) returns the total amount_vnd of the confirmed
bookings in one city, as a whole number. A city without bookings gives 0.

    - data/bookings.csv has listing_id, status and amount_vnd
    - data/listings.csv has listing_id and city
    - write the city as $city in the SQL. Do not use an f-string.
    - COALESCE(SUM(...), 0) gives 0 when there are no rows

Run it:   python exercises/stage6/query_csv.py
Check it: press v in the course window.
"""

import duckdb

SQL = """
    SELECT 0
"""  # TODO: write the query


def city_revenue(city):
    """Return the confirmed revenue of one city in VND."""
    rows = duckdb.sql(SQL, params={"city": city}).fetchall()
    return int(rows[0][0])


if __name__ == "__main__":
    print(city_revenue("Hanoi"))
