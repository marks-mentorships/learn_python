import os

import requests


def total_paid(base_url):
    """Return the total of all payouts in VND."""
    token = os.environ.get("PRACTICE_API_TOKEN")
    if not token:
        raise RuntimeError("PRACTICE_API_TOKEN is not set")
    response = requests.get(f"{base_url}/payouts", headers={"Authorization": f"Bearer {token}"}, timeout=10)
    response.raise_for_status()
    return sum(row["paid_vnd"] for row in response.json()["payouts"])
