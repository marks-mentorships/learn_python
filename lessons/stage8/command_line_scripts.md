# Scripts for the command line

A script that runs at night has nobody watching. It must take its input from the command, report problems, and tell the caller whether it worked.

## Arguments

The words after the file name are **arguments**. The standard module `argparse` reads them.

- `parser.add_argument("csv_path")` adds a required argument. You give only its value.
- `parser.add_argument("--month", required=True)` adds a named one. You give the name and the value.

## A `main` function

Put the work in `def main(argv=None):` and call `parser.parse_args(argv)`. With `argv=None`, argparse reads the command line. With a list, it reads the list, so a test can call `main` directly.

Save this as `workspace/args_demo.py` and run it:

```python
import argparse


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_path")
    parser.add_argument("--month", required=True)
    args = parser.parse_args(argv)
    print(args.csv_path, args.month)
    return 0


print(main(["data/bookings.csv", "--month", "2026-03"]))
```

```bash
python workspace/args_demo.py
```

```text
data/bookings.csv 2026-03
0
```

## A whole script

Save this as `workspace/rooms.py`. The next sections use it.

```python
import argparse
import csv
import logging
import sys


def main(argv=None):
    """Print how many listings one city has. Return 0, or 1 for an unknown city."""
    parser = argparse.ArgumentParser(description="Count the listings in a city.")
    parser.add_argument("csv_path")
    parser.add_argument("--city", required=True)
    args = parser.parse_args(argv)

    with open(args.csv_path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    logging.info("loaded %s rows", len(rows))

    count = sum(1 for row in rows if row["city"] == args.city)
    if count == 0:
        logging.error("no listings in %s", args.city)
        return 1
    print(f"{args.city}: {count} listings")
    return 0


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    sys.exit(main())
```

You get `--help` without writing it:

```bash
python workspace/rooms.py --help
```

```text
usage: rooms.py [-h] --city CITY csv_path

Count the listings in a city.

positional arguments:
  csv_path

options:
  -h, --help   show this help message and exit
  --city CITY
```

## Exit codes

Every command ends with a number, its **exit code**. 0 means it worked. Anything else means it failed. `sys.exit(main())` uses what `main` returns as the exit code. `echo $?` shows the code of the last command, so run it right after.

```bash
python workspace/rooms.py data/listings.csv --city Hue
echo $?
```

```text
INFO:root:loaded 24 rows
Hue: 5 listings
0
```

```bash
python workspace/rooms.py data/listings.csv --city Paris
echo $?
```

```text
INFO:root:loaded 24 rows
ERROR:root:no listings in Paris
1
```

When a required argument is missing, argparse stops the script itself, with code 2:

```bash
python workspace/rooms.py data/listings.csv
echo $?
```

```text
usage: rooms.py [-h] --city CITY csv_path
rooms.py: error: the following arguments are required: --city
2
```

A scheduler such as Airflow reads this number to decide whether the task failed.

## Two streams

A program has two outputs. **Standard output** is for the result: `print` writes there. **Standard error** is for messages: `logging` writes there. Both show on the screen, but `>` sends only standard output to a file:

```bash
python workspace/rooms.py data/listings.csv --city Hue > workspace/result.txt
cat workspace/result.txt
```

```text
INFO:root:loaded 24 rows
Hue: 5 listings
```

The first line appeared on the screen when the script ran. The second is all that `result.txt` holds.

![A script as a box. The arguments go in on the left. Three things come out on the right: the result on standard output, the log on standard error, and the exit code 0 or 1, which goes to a clock labelled scheduler.](../../images/stage8/command_line_scripts/01_three_outputs.png)

## Logging

Call `logging.basicConfig(level=logging.INFO)` once, where the script starts. Then:

- `logging.info("loaded %s rows", len(rows))` for what happened.
- `logging.error("no listings in %s", args.city)` for what went wrong.

`%s` is a slot. The value after the text fills it.

## All or nothing

A nightly load deletes a month and inserts it again. If the insert fails after the delete, the month is gone. A **transaction** is a group of statements that all happen or none do: `con.begin()`, the statements, then `con.commit()`. `con.rollback()` undoes them.

`con.executemany` runs one statement once for each row in a list. Each `?` takes one value of the row. Save this as `workspace/prices.py`:

```python
import duckdb

new_prices = [("L01", 1300000), ("L02", "not a number")]

with duckdb.connect() as con:
    con.execute("CREATE TABLE prices (listing_id VARCHAR, price_vnd BIGINT)")
    con.execute("INSERT INTO prices VALUES ('L01', 1220000), ('L02', 1650000)")
    try:
        con.begin()
        con.execute("DELETE FROM prices")
        con.executemany("INSERT INTO prices VALUES (?, ?)", new_prices)
        con.commit()
    except duckdb.Error as error:
        con.rollback()
        print("load failed:", type(error).__name__)
    print(con.execute("SELECT * FROM prices ORDER BY listing_id").fetchall())
```

```bash
python workspace/prices.py
```

```text
load failed: ConversionException
[('L01', 1220000), ('L02', 1650000)]
```

The second row does not fit, so the old prices are still there. Change `"not a number"` to `1700000` and run it again:

```text
[('L01', 1300000), ('L02', 1700000)]
```

If an error leaves the `with` block before `con.commit()`, DuckDB also drops the open transaction.

A real load replaces only one month. In DuckDB, `strftime(check_in, '%Y-%m')` turns the date 2026-03-09 into the text `2026-03`, so you can put it in `WHERE`.

## Where next

The last exercise joins it all: an API, a check, a transaction and a script. It is a small version of what a data engineer builds with dlt, dbt and Airflow.

After that exercise, learn Docker. Then take a tool course, such as [learn_snowflake](https://github.com/marks-mentorships/learn_snowflake) or [learn_ai_agents](https://github.com/marks-mentorships/learn_ai_agents). Finish with a capstone project of your own.

## Common mistakes

- **Forgetting `required=True`.** A `--month` that is left out is then `None`.
- **Printing error messages.** They end up in the result file. Use `logging.error`.
- **Logging an error and returning 0.** The scheduler thinks it worked.
- **`logging.info` shows nothing.** Without `basicConfig(level=logging.INFO)`, only warnings and errors show.
- **`executemany` with an empty list.** DuckDB 2.0 raises an error. Check for no rows first.

Press `n` and do the exercise.
