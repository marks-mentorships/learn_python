## Hint 1

You need two variables before the loop: an empty list for the rows, and the page to ask for next.

## Hint 2

`while page is not None:` repeats until the API says there is no next page. Inside: send the request, add the rows with `rows.extend(...)`, then set `page` from the answer.

## Hint 3

Inside the loop: `response = requests.get(f"{base_url}/bookings", params={"page": page, "per_page": 100, "month": month}, timeout=10)`, `response.raise_for_status()`, `answer = response.json()`, `rows.extend(answer["bookings"])`, `page = answer["next_page"]`.
