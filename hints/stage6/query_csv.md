## Hint 1

Write the query with a fixed city first, as you would in any SQL tool. When it works, put `$city` in its place, without quotes around it.

## Hint 2

Join the two files on `listing_id`. You need two conditions in `WHERE`: the status and the city.

## Hint 3

`FROM 'data/bookings.csv' AS b JOIN 'data/listings.csv' AS l ON l.listing_id = b.listing_id WHERE b.status = 'confirmed' AND l.city = $city`, with `SELECT COALESCE(SUM(b.amount_vnd), 0)` above it.
