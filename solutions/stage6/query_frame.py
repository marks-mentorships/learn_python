import duckdb


def monthly_revenue(bookings):
    """Return stays and revenue per month as a DataFrame."""
    return duckdb.sql("""
        SELECT strftime(check_in, '%Y-%m') AS month, COUNT(*) AS stays, SUM(amount_vnd)::BIGINT AS revenue_vnd
        FROM bookings
        WHERE status = 'confirmed'
        GROUP BY month
        ORDER BY month
    """).df()
