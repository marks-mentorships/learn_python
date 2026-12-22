## Hint 1

The function is one `duckdb.sql(...)` call with a longer SQL text, and something at the end that turns the result into a DataFrame.

## Hint 2

Use triple quotes for SQL over several lines. Group and order by the month. The table name is the name of the function's parameter.

## Hint 3

`return duckdb.sql("""SELECT strftime(check_in, '%Y-%m') AS month, COUNT(*) AS stays, SUM(amount_vnd)::BIGINT AS revenue_vnd FROM bookings WHERE status = 'confirmed' GROUP BY month ORDER BY month""").df()`.
