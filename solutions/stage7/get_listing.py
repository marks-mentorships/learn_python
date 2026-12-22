import requests


def get_listing(base_url, listing_id):
    """Return one listing as a dictionary, or None when it does not exist."""
    response = requests.get(f"{base_url}/listings/{listing_id}", timeout=10)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    return response.json()
