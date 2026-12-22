import duckdb

SQL = """
    SELECT COALESCE(SUM(b.amount_vnd), 0)
    FROM 'data/bookings.csv' AS b
    JOIN 'data/listings.csv' AS l ON l.listing_id = b.listing_id
    WHERE b.status = 'confirmed' AND l.city = $city
"""


def city_revenue(city):
    """Return the confirmed revenue of one city in VND."""
    rows = duckdb.sql(SQL, params={"city": city}).fetchall()
    return int(rows[0][0])
