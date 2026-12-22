# SQL inside Python

## A database inside your script

**DuckDB** is a database that runs inside your program. It is a **library**: code that you import, like pandas. There is no server to start and no password.

```python
import duckdb

print(duckdb.sql("SELECT 2 + 3 AS total"))
```

```text
┌───────┐
│ total │
│ int32 │
├───────┤
│     5 │
└───────┘
```

`duckdb.sql(...)` takes SQL as text. `print` shows the result as a small table, with the type of each column under its name.

![A Python script report.py with DuckDB inside it. A CSV file, a Parquet file and a DataFrame go in. A list of tuples, a DataFrame and a new file come out.](../../images/stage6/duckdb_in_python/01_inside_your_script.png)

To try the code on this page, save it in a file such as `workspace/try.py`. Run it from the course folder:

```bash
mkdir -p workspace
python workspace/try.py
```

## Query a file

Put the path of a file, in single quotes, where a table name goes.

```python
import duckdb

print(duckdb.sql("SELECT listing_id, city, price_vnd FROM 'data/listings.csv' LIMIT 3"))
```

```text
┌────────────┬─────────┬───────────┐
│ listing_id │  city   │ price_vnd │
│  varchar   │ varchar │   int64   │
├────────────┼─────────┼───────────┤
│ L01        │ Hanoi   │   1220000 │
│ L02        │ Hoi An  │   1650000 │
│ L03        │ Da Nang │    650000 │
└────────────┴─────────┴───────────┘
```

You did not load the file first, and you did not name any types. DuckDB read the header and found the types by itself: `price_vnd` is a whole number (`int64`), `city` is text (`varchar`).

The path starts at the folder where you run the command.

## Query a DataFrame

DuckDB can also read a pandas DataFrame. Use the name of the Python variable as the table name.

```python
import duckdb
import pandas as pd

bookings = pd.read_csv("data/bookings.csv")
result = duckdb.sql("SELECT status, COUNT(*) AS bookings FROM bookings GROUP BY status ORDER BY status")
print(result)
```

```text
┌───────────┬──────────┐
│  status   │ bookings │
│  varchar  │  int64   │
├───────────┼──────────┤
│ cancelled │       86 │
│ confirmed │      453 │
│ pending   │       61 │
└───────────┴──────────┘
```

`FROM bookings` means the variable `bookings`. Nothing is copied into a database first. Inside a function, a parameter name works the same way.

## Get the result

Printing is good for looking. To use the values in code, ask for them.

| Call | You get |
| --- | --- |
| `.fetchall()` | a list of tuples, one tuple per row |
| `.df()` | a pandas DataFrame |

```python
import duckdb

result = duckdb.sql("SELECT city, price_vnd FROM 'data/listings.csv' ORDER BY listing_id LIMIT 2")
print(result.fetchall())
print(result.df())
print(result.fetchall()[0][0])
```

```text
[('Hanoi', 1220000), ('Hoi An', 1650000)]
     city  price_vnd
0   Hanoi    1220000
1  Hoi An    1650000
Hanoi
```

`fetchall()[0][0]` is the first column of the first row. Use it when a query returns one value.

Many older guides call `.fetchone()` on the result of `duckdb.sql`. In DuckDB 2.0 that raises `AttributeError`. Use `.fetchall()[0]`.

## Pass values with parameters

Often a value in the query comes from a variable. Write `$name` in the SQL and give the value in `params`.

```python
import duckdb

city = "O'Hara"
sql = "SELECT COUNT(*) FROM 'data/listings.csv' WHERE city = $city"
print(duckdb.sql(sql, params={"city": city}).fetchall())
```

```text
[(0,)]
```

`$city` has no quotes around it. DuckDB receives the query and the value separately, so the value is always treated as a value. No listing is in a city called `O'Hara`, so the count is 0.

Do not build the query with an f-string. With `city = "O'Hara"`, this query:

```python
sql = f"SELECT COUNT(*) FROM 'data/listings.csv' WHERE city = '{city}'"
```

fails with `ParserException: Parser Error: unterminated string literal`. The quote inside the name ends the SQL text too early.

It can be worse than an error. Here the value was typed by a stranger:

```python
import duckdb

city = "x' OR '1'='1"
sql = f"SELECT COUNT(*) FROM 'data/listings.csv' WHERE city = '{city}'"
print(duckdb.sql(sql).fetchall())

sql = "SELECT COUNT(*) FROM 'data/listings.csv' WHERE city = $city"
print(duckdb.sql(sql, params={"city": city}).fetchall())
```

```text
[(24,)]
[(0,)]
```

The f-string turned the value into SQL, and the query counted all 24 listings. With a parameter it counted none. Text that changes your query like this is called **SQL injection**.

## Types on the way back

`SUM` of whole numbers does not stay a normal whole number in DuckDB. In `.df()` it arrives as `float64`, a number with a decimal point. Add `::BIGINT` to keep whole numbers.

```python
import duckdb

for total in ["SUM(amount_vnd)", "SUM(amount_vnd)::BIGINT"]:
    df = duckdb.sql(f"SELECT {total} AS revenue_vnd FROM 'data/bookings.csv'").df()
    print(df["revenue_vnd"].dtype, df["revenue_vnd"][0])
```

```text
float64 1911200000.0
int64 1911200000
```

This f-string is safe: the text in the braces is written in your own code, not typed by a user. A parameter can only stand for a value, not for a piece of SQL.

## SQL or pandas?

Use SQL for joins and totals. Use pandas for steps that need Python. Mixing them in one script is normal: a DataFrame goes into a query, and `.df()` brings the result back.

## Worked example

How many listings in each city cost more than 1,000,000 VND a night? Run this from the course folder.

```python
import duckdb

sql = """
    SELECT city, COUNT(*) AS listings
    FROM 'data/listings.csv'
    WHERE price_vnd > $price
    GROUP BY city
    ORDER BY listings DESC, city
"""
result = duckdb.sql(sql, params={"price": 1_000_000})
print(result.fetchall())
print(result.df())
```

```text
[('Da Nang', 2), ('Hanoi', 2), ('Hoi An', 2), ('Sa Pa', 2), ('Hue', 1)]
      city  listings
0  Da Nang         2
1    Hanoi         2
2   Hoi An         2
3    Sa Pa         2
4      Hue         1
```

The triple quotes let the SQL run over several lines. `$price` gets the value `1_000_000`.

## Common mistakes

- **Quotes around a parameter.** `'$city'` is the text `$city`, not a parameter. With `params`, DuckDB raises `Parameter/argument count mismatch`.
- **Calling `.fetchone()` on `duckdb.sql(...)`.** It raises `AttributeError`. Use `.fetchall()[0]`.
- **Building the query with an f-string from a value.** Use `$name` and `params`.
- **Running from another folder.** `'data/bookings.csv'` is then not found, and DuckDB raises `IOException: ... No files found`.
- **Dates that are still text.** `pd.read_csv` without `parse_dates` keeps `check_in` as text, and `strftime` on it fails with `BinderException`. Add `parse_dates=["check_in"]`.

Press `n` and do the exercise.
