import requests


def all_bookings(base_url, month=None):
    """Return all bookings from the API as a list of dictionaries."""
    rows, page = [], 1
    while page is not None:
        params = {"page": page, "per_page": 100, "month": month}
        response = requests.get(f"{base_url}/bookings", params=params, timeout=10)
        response.raise_for_status()
        answer = response.json()
        rows.extend(answer["bookings"])
        page = answer["next_page"]
    return rows
