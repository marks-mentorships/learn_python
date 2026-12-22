# Glossary

Words used in this course. The words every course shares (stage, item, lesson, exercise) are in the [engine glossary](https://github.com/marks-mentorships/learn_engine/blob/main/GLOSSARY.md).

## Python

**Script**:
A `.py` file that you run with `python file.py`. Python runs its lines from top to bottom.

**Variable**:
A name for a value, such as `nights = 3`. A later line can give the name another value.

**Type**:
The kind of a value: `int` (whole number), `float` (decimal), `str` (text), `bool` (`True` or `False`), `list`, `dict`. The type decides what you can do with the value.

**None**:
The value that means "no value". It is not the same as `0` or empty text. A function without `return` gives `None`.

**String**:
A piece of text, written between quotes. Its type is `str`.

**f-string**:
Text with an `f` before the quotes. Python replaces each `{...}` with a value: `f"{nights} nights"`.

**List**:
Values in order, such as `["B0001", "B0002"]`. You pick one by its position, and positions start at 0.

**Dictionary**:
Pairs of a key and a value, such as `{"city": "Hue"}`. You look up a value by its key. One table row fits in one dictionary.

**Loop**:
Lines that run again for each value, written with `for`.

**Function**:
A named piece of code that takes values and returns a result. You run it by calling it: `stay_cost(850_000, 3)`.

**Method**:
A function that belongs to a value and is called with a dot: `city.strip()`.

**Parameter and argument**:
A parameter is a name in the `def` line of a function. An argument is the value you give it when you call the function.

**Comprehension**:
A list, dictionary or set built from a loop in one line: `[b["city"] for b in bookings]`.

**Module**:
A `.py` file that another file imports. `import csv` loads a module that comes with Python.

**Main guard**:
The line `if __name__ == "__main__":`. The code under it runs when you start the file as a script, and not when another file imports it.

**Exception**:
An error that Python raises while the code runs, such as `ValueError`. It stops the script unless the code catches it with `try` and `except`.

**Traceback**:
The text Python prints when an exception stops a script. The last line names the error. The lines above it show where it happened.

## Environment and packages

**Package**:
Code from other people that you install, such as pandas. Also called a library.

**Virtual environment**:
A folder, here `.venv/`, with a Python and the packages of one project. Other projects cannot change it.

**Activate**:
To make one terminal tab use a virtual environment: `source .venv/bin/activate`.

**uv**:
The tool this course uses to install Python and packages.

**pyproject.toml**:
The file that describes a project: its name, its Python version and the packages it needs.

**Lock file**:
A file, here `uv.lock`, with the exact version of every installed package. It makes the project install the same way on every computer.

**Environment variable**:
A named value that lives in the terminal session, outside the code. Scripts read secrets such as tokens from it.

## Files and tables

**CSV**:
A text file with one row per line and commas between the values. Every value in it is text.

**JSON**:
A text format for lists and objects that can sit inside each other. Most web APIs answer in JSON.

**Parquet**:
A file format for tables that stores the type of every column. Programs read it, people do not.

**DataFrame**:
A pandas table: rows, named columns, and one type per column.

**Index**:
The labels of the rows of a DataFrame. A filter keeps the labels, so they can have gaps.

**Mask**:
A column of `True` and `False` values that picks rows of a DataFrame.

**DuckDB**:
A database that runs inside your Python program. It needs no server and reads CSV files, Parquet files and DataFrames.

**Connection**:
An open link from a program to a database. Close it when you are done, so that other programs can open the file.

**Query parameter (SQL)**:
A value that you send next to a query instead of writing it into the text, such as `$city`. The database never reads it as SQL.

**Transaction**:
A group of changes to a database that all happen or all do not. `commit` makes them final.

**Safe to run again**:
Said of a load that leaves the same table after one run and after two. Also called idempotent.

## HTTP APIs

**API**:
A program that answers requests from other programs. The practice API of this course runs on your own computer.

**Status code**:
The number in every HTTP answer. 200 means success, 404 not found, 401 no valid token, 503 busy, try again.

**Token**:
A secret text that tells an API who is asking. It never belongs in the code or in git.

**Timeout**:
The number of seconds that a request waits for the server before it gives up.

**Pagination**:
Sending a long list in pages. You ask for the next page until there is none.

**Retry**:
Sending a request again after a temporary error, with a longer wait each time and a maximum number of tries.

## Tests and scripts

**Test**:
A function that runs your code and compares the result with the right answer. `pytest` finds and runs the functions whose names start with `test_`.

**Edge case**:
A value where the rule changes, such as exactly 7 nights when the discount starts at 7. Most mistakes hide there.

**Command-line argument**:
A value typed after the name of a script: `2026-03` in `python report.py 2026-03`.

**Standard output and standard error**:
The two places a script can print to. Results go to standard output, problems to standard error.

**Exit code**:
The number a program returns when it ends. 0 means it worked, any other number means it failed.
