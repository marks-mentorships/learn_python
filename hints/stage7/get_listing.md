## Hint 1

Send the request, then look at `response.status_code` before you touch the body.

## Hint 2

The order matters: check for 404 first and return `None`. After that, `raise_for_status()` handles every other error. Only then read the JSON.

## Hint 3

`response = requests.get(f"{base_url}/listings/{listing_id}", timeout=10)`. Then `if response.status_code == 404: return None`, then `response.raise_for_status()`, then `return response.json()`.
