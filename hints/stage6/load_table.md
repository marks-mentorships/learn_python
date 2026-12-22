## Hint 1

Three parts inside one `with` block: connect, create, count.

## Hint 2

The statement starts with `CREATE OR REPLACE TABLE bookings AS SELECT * FROM`. Pass the path as a parameter in the second argument of `con.execute`. The count comes back as a list with one tuple.

## Hint 3

`con.execute("CREATE OR REPLACE TABLE bookings AS SELECT * FROM read_csv($path)", {"path": csv_path})`. Then `return con.execute("SELECT COUNT(*) FROM bookings").fetchall()[0][0]`. Both lines go inside `with duckdb.connect(db_path) as con:`.
