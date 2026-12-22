# Keeping tables in a file

## Memory or file

`duckdb.sql(...)` works **in memory**: the tables are gone when the script ends. A **database file** keeps them. You open it with `duckdb.connect` and a path, and you get a **connection**, here called `con`.

```python
from pathlib import Path

import duckdb

Path("workspace").mkdir(exist_ok=True)

with duckdb.connect("workspace/demo.duckdb") as con:
    con.execute("CREATE OR REPLACE TABLE listings AS SELECT * FROM 'data/listings.csv'")

with duckdb.connect("workspace/demo.duckdb") as con:
    print(con.sql("SELECT COUNT(*) FROM listings").fetchall())
```

```text
[(24,)]
```

The first block creates the table. The second block opens the file again, and the table is still there. `duckdb.connect()` with no path gives a database in memory.

Run the examples on this page from the course folder. `workspace/` is ignored by git.

## Close the connection

`with duckdb.connect(path) as con:` closes the connection when the indented block ends, also when an error stops the block.

While one program has the file open for writing, a second program that opens it gets an error. The message is long. It starts like this:

```text
_duckdb.IOException: IO Error: Could not set lock on file
```

Close the other program, or wait for it to finish, then run your script again.

## Run statements

Use `con.execute(sql)` for statements that change data. Values go in the second argument, a dictionary. The names match the `$name` places in the SQL.

```python
from pathlib import Path

import duckdb

Path("workspace").mkdir(exist_ok=True)

with duckdb.connect("workspace/demo.duckdb") as con:
    con.execute(
        "CREATE OR REPLACE TABLE march AS SELECT * FROM read_csv($path) WHERE strftime(check_in, '%Y-%m') = $month",
        {"path": "data/bookings.csv", "month": "2026-03"},
    )
    print(con.execute("SELECT COUNT(*) FROM march").fetchall())
```

```text
[(99,)]
```

`read_csv($path)` reads the file whose name is in the parameter `path`.

Finish every query with `.fetchall()` or `.df()`. If you take one row with `.fetchone()` and stop, the connection is still busy with that result. The next `con.sql(...)` then raises `ResourceInUseException`.

## Scripts run twice

A load script runs again tomorrow, or after a failure. `INSERT` alone adds the same rows again. `CREATE OR REPLACE TABLE ... AS SELECT` builds the table new each time.

![The same load script run twice. With INSERT INTO the bookings table grows from 600 rows to 1200. With CREATE OR REPLACE TABLE it stays at 600 rows.](../../images/stage6/database_files/01_run_twice.png)

```python
import duckdb

with duckdb.connect() as con:
    con.execute("CREATE TABLE added AS SELECT * FROM 'data/bookings.csv' LIMIT 0")
    for run in [1, 2]:
        con.execute("INSERT INTO added SELECT * FROM 'data/bookings.csv'")
        con.execute("CREATE OR REPLACE TABLE replaced AS SELECT * FROM 'data/bookings.csv'")
        added = con.sql("SELECT COUNT(*) FROM added").fetchall()[0][0]
        replaced = con.sql("SELECT COUNT(*) FROM replaced").fetchall()[0][0]
        print(run, added, replaced)
```

```text
1 600 600
2 1200 600
```

`LIMIT 0` makes an empty table with the right columns. A step that gives the same result however many times you run it is called **idempotent**.

## Parquet

**Parquet** is a file format for tables. It stores the data by column, compressed, together with the type of each column. A CSV file holds only text, so every reader has to guess the types.

`COPY (your query) TO 'file.parquet' (FORMAT parquet)` writes one. `FROM 'file.parquet'` reads it. The file name can be a parameter too.

```python
from pathlib import Path

import duckdb

Path("workspace").mkdir(exist_ok=True)

with duckdb.connect() as con:
    con.execute(
        """
        COPY (
            SELECT booking_id, check_in, amount_vnd
            FROM 'data/bookings.csv'
            WHERE nights >= $nights
            ORDER BY booking_id
        ) TO $out (FORMAT parquet)
        """,
        {"nights": 7, "out": "workspace/long.parquet"},
    )

print(duckdb.sql("FROM 'workspace/long.parquet' LIMIT 3"))
```

```text
┌────────────┬────────────┬────────────┐
│ booking_id │  check_in  │ amount_vnd │
│  varchar   │    date    │   int64    │
├────────────┼────────────┼────────────┤
│ B0002      │ 2026-03-01 │   17700000 │
│ B0006      │ 2026-06-26 │    9900000 │
│ B0014      │ 2026-03-06 │    8200000 │
└────────────┴────────────┴────────────┘
```

`check_in` is still a date and `amount_vnd` is still a whole number. pandas, Spark and cloud warehouses read Parquet too. `read_parquet($out)` reads a file whose name is in a parameter.

## Worked example

Load the listings into a table twice, then insert them once more. Watch the row count.

```python
import duckdb

with duckdb.connect() as con:
    for _ in range(2):
        con.execute("CREATE OR REPLACE TABLE listings AS SELECT * FROM 'data/listings.csv'")
    print(con.sql("SELECT COUNT(*) FROM listings").fetchall())
    con.execute("INSERT INTO listings SELECT * FROM 'data/listings.csv'")
    print(con.sql("SELECT COUNT(*) FROM listings").fetchall())
```

```text
[(24,)]
[(48,)]
```

Two runs of `CREATE OR REPLACE TABLE` leave 24 rows. One `INSERT` doubles them.

## Common mistakes

- **Using `INSERT` in a load script.** The second run adds every row again.
- **Using the connection after the `with` block.** It is closed: `con.execute(...)` stops with `ConnectionException: Connection Error: Connection already closed!`.
- **Committing the `.duckdb` file to git.** The script can build it again. Keep it in `workspace/`, or add it to `.gitignore`.
- **Keeping the file open in another DuckDB window while the script runs.** The script gets `Could not set lock on file`.

Press `n` and do the exercise.
