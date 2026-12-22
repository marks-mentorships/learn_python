# Python, uv and the virtual environment

## Running a file

A **script** is a text file with Python code. `python file.py` reads the file from top to bottom and runs each line.

Here is a small script, `run.py`:

```python
print("Rooms:", 5)
print("Guests:", 2 * 3)
print("Total: " + str(850000 * 2))
print(int("3") + 1)
```

```bash
python run.py
```

```text
Rooms: 5
Guests: 6
Total: 1700000
4
```

- `print` shows a value on the screen. Text goes between quotes.
- A comma between two values makes `print` put one space between them.
- `*` multiplies. Python works out `2 * 3` before it prints.
- `+` joins two texts. `str(...)` turns a number into text, so you can join it.
- `int(...)` turns text into a whole number, so you can calculate with it.

`python` without a file name opens the **interactive prompt**, `>>>`. It runs each line as you type it. `exit()` leaves it.

```text
>>> 1 + 1
2
>>> exit()
```

## One computer, many Pythons

A computer can hold several Pythons. Each one has its own packages. Two commands tell you which one this tab uses:

```bash
which python
python --version
```

- `which python` prints the path of the program that runs when you type `python`.
- `python --version` prints its version number.

## The virtual environment

A **virtual environment** is a folder with a Python and the packages of one project. In this course it is `.venv/` inside `~/learn_python`. You made it when you ran `uv sync`.

```bash
source .venv/bin/activate
```

**Activating** puts `.venv/bin` first on your `PATH`. `PATH` is the list of folders where the shell looks for a program. It searches from left to right and takes the first match.

Activation does this for one tab only. It also adds `(python-learn)` to the prompt. `deactivate` undoes it.

![The shell searches PATH from left to right. First comes ~/learn_python/.venv/bin, which holds python. The environment has pandas 3.1.2, duckdb 2.0.1, requests 2.34.2 and pytest 9.2.0. Further right is /usr/bin with a system python3 with no pandas and no duckdb.](../../images/stage0/python_and_uv/01_path_search.png)

The same command before and after activation, on a Mac with no other `python` installed:

```bash
which python
```

```text
python not found
```

```bash
source .venv/bin/activate
which python
```

```text
/Users/an/learn_python/.venv/bin/python
```

```bash
python --version
```

```text
Python 3.13.15
```

Your path has your own user name. Your last number can differ.

- **Mac:** before activation you may see the path of another Python instead of `python not found`.
- **WSL:** `which python` prints nothing when it finds no `python`. After activation the path starts with `/home/`, such as `/home/an/learn_python/.venv/bin/python`.

## Packages

A **package** is code that other people wrote, which you can use in your script. `uv sync` read the course's `pyproject.toml` and `uv.lock`, made `.venv/` and installed pandas, DuckDB, requests and pytest into it. `uv.lock` records the exact versions, so every learner gets the same ones.

You can ask a package for its version. `python -c "..."` runs the code between the quotes, without a file:

```bash
python -c "import pandas; print(pandas.__version__)"
```

```text
3.1.2
```

`import pandas` loads the package. Stage 8 shows how to start a project like this yourself.

## When a script stops

When a line fails, Python stops and prints a **traceback**: a report of what went wrong and where. Read it from the bottom:

1. The **last** line gives the kind of error and a reason.
2. Go up to the nearest line that starts with `File`. It gives the file and the line number. Under it, Python shows the code and marks the spot with `^` or `~`.

With packages such as pandas, the nearest `File` line can be inside the package. Its path contains `site-packages`. Keep going up to the first `File` line that names your own file.

The three examples below are small files of their own. They are not part of the exercises.

**NameError:** you used a name that does not exist. Often it is a typo.

```python
price = 850000
print("Price:", price)
print("Two nights:", prise * 2)
```

```text
Price: 850000
Traceback (most recent call last):
  File "/Users/an/learn_python/name_error.py", line 3, in <module>
    print("Two nights:", prise * 2)
                         ^^^^^
NameError: name 'prise' is not defined. Did you mean: 'price'?
```

Lines 1 and 2 ran. Line 3 stopped.

**TypeError:** you used a value of the wrong type. Here `+` gets a text and a number.

```python
print("Checking booking")
print("Booking " + 1)
```

```text
Checking booking
Traceback (most recent call last):
  File "/Users/an/learn_python/type_error.py", line 2, in <module>
    print("Booking " + 1)
          ~~~~~~~~~~~^~~
TypeError: can only concatenate str (not "int") to str
```

`str` means text and `int` means whole number. "Concatenate" means join. The fix is `"Booking " + str(1)`.

**SyntaxError:** Python cannot read the file. A bracket or a quote is missing, for example.

```python
print("Checking booking")
print("Price:", 850000
```

```text
  File "/Users/an/learn_python/syntax_error.py", line 2
    print("Price:", 850000
         ^
SyntaxError: '(' was never closed
```

Look: `Checking booking` was not printed. Python reads the whole file before it runs anything. With a `SyntaxError`, not even the first line runs.

## Common mistakes

- **`ModuleNotFoundError: No module named 'pandas'`.** The environment is almost always not active. Run `source .venv/bin/activate`.
- **Installing packages into the system Python.** In this course you install nothing by hand. `uv sync` does it.
- **Naming your own file `pandas.py` or `csv.py`.** Python then imports your file instead of the library.
- **Reading a traceback from the top.** Start at the last line.

Press `n` and do the exercise.
