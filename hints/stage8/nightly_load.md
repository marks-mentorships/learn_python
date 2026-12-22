## Hint 1

Write `load_month` without a transaction first and make "run twice" pass: delete the month, then insert. Add the transaction after that. `run` is three short steps.

## Hint 2

The order inside `with duckdb.connect(db_path) as con:` is create, `con.begin()`, delete, insert, `con.commit()`, count. `con.executemany(sql, list_of_tuples)` inserts many rows. Use one `?` per column.

## Hint 3

Build `values = [(row["booking_id"], row["check_in"], row["status"], row["amount_vnd"]) for row in rows]`. Delete with `"DELETE FROM bookings WHERE strftime(check_in, '%Y-%m') = $month"`, then `con.executemany("INSERT INTO bookings VALUES (?, ?, ?, ?)", values)`. In `run`: `if not rows: raise ValueError(f"no bookings for {month}")`.
