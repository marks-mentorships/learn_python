## Hint 1

Two parts: get the token (or stop), then send the request with one header.

## Hint 2

`os.environ.get("NAME")` gives `None` when the variable is missing. The header is a dictionary, passed as `headers=...`. There is one space between `Bearer` and the token.

## Hint 3

`token = os.environ.get("PRACTICE_API_TOKEN")`, then `if not token: raise RuntimeError("PRACTICE_API_TOKEN is not set")`. Send it with `headers={"Authorization": f"Bearer {token}"}`. Sum `row["paid_vnd"]` over `response.json()["payouts"]`.
