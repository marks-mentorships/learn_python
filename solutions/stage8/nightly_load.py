import duckdb
import requests

CREATE = "CREATE TABLE IF NOT EXISTS bookings (booking_id VARCHAR, check_in DATE, status VARCHAR, amount_vnd BIGINT)"


def fetch_month(base_url, month):
    """Return the bookings of one month from the API."""
    rows, page = [], 1
    while page is not None:
        response = requests.get(f"{base_url}/bookings", params={"page": page, "per_page": 100, "month": month}, timeout=10)
        response.raise_for_status()
        answer = response.json()
        rows.extend(answer["bookings"])
        page = answer["next_page"]
    return rows


def load_month(db_path, month, rows):
    """Replace the rows of one month and return how many there are."""
    values = [(row["booking_id"], row["check_in"], row["status"], row["amount_vnd"]) for row in rows]
    with duckdb.connect(db_path) as con:
        con.execute(CREATE)
        con.begin()
        con.execute("DELETE FROM bookings WHERE strftime(check_in, '%Y-%m') = $month", {"month": month})
        con.executemany("INSERT INTO bookings VALUES (?, ?, ?, ?)", values)
        con.commit()
        count = "SELECT COUNT(*) FROM bookings WHERE strftime(check_in, '%Y-%m') = $month"
        return con.execute(count, {"month": month}).fetchall()[0][0]


def run(base_url, db_path, month):
    """Fetch one month and load it. Return the number of rows."""
    rows = fetch_month(base_url, month)
    if not rows:
        raise ValueError(f"no bookings for {month}")
    return load_month(db_path, month, rows)
