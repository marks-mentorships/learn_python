# Modules and the main guard

## A module is a file

A **module** is a file of Python code. `greet.py` is the module `greet`. Another file can **import** it and use its functions.

This is `greet.py`:

```python
def hello(name):
    return f"Hello, {name}"


if __name__ == "__main__":
    print(hello("An"))
```

You can import the module and put its name before the function:

```python
import greet

print(greet.hello("Tuan"))
```

```text
Hello, Tuan
```

Or you can take the function name directly:

```python
from greet import hello

print(hello("Linh"))
```

```text
Hello, Linh
```

Write the module name without `.py`.

## Where Python looks

For `import greet`, Python looks in this order:

1. The folder of the script you started.
2. The standard library.
3. The installed packages.

It is the folder of the script, not the folder your terminal is in. So `python exercises/stage3/price_report.py` finds `price_tools.py` next to it, even though you run the command from the course folder.

## Three sources

- **Your own files**, such as `price_tools.py`.
- **The standard library**: modules that come with Python, such as `datetime`, `pathlib`, `json` and `csv`.
- **Installed packages**: code that the project adds, such as `pandas`.

All three use the same `import` line:

```python
from datetime import date

import pandas

print(date(2026, 3, 1))
print(pandas.__version__)
```

```text
2026-03-01
3.1.2
```

## Import runs the file

Python runs a module from top to bottom the first time a program imports it. A `print` at the top level of a module shows up in every script that imports it.

`noisy.py`:

```python
print("loading noisy")


def double(x):
    return x * 2
```

A script that imports it:

```python
import noisy

print(noisy.double(4))
```

```text
loading noisy
8
```

## The main guard

Python gives every module a variable called `__name__`. In the file you started, it is `"__main__"`. In an imported file, it is the module name.

So this condition is true only for the file you started:

```python
if __name__ == "__main__":
    print(hello("An"))
```

It is called the **main guard**. Put the code that does things under it. Keep functions outside it, so other files can import them.

![Two files side by side, price_report.py and price_tools.py. When you start price_report.py, the import, the function and the main block all run. When a test imports it, the function loads and the main block is grey: it does not run.](../../images/stage3/modules_and_main/01_run_or_import.png)

## Worked example

`greet.py`, as above, and a second file `welcome.py` in the same folder:

```python
from greet import hello

print(hello("Linh"))
```

```bash
python greet.py
```

```text
Hello, An
```

```bash
python welcome.py
```

```text
Hello, Linh
```

The second run does not print `Hello, An`. The import loads `hello`, and the guard skips the rest.

## Common mistakes

- **Naming your file like a library.** A file of your own called `json.py` that says `import json` and calls `json.dumps` imports itself. It fails with `AttributeError: module 'json' has no attribute 'dumps'`, and the message suggests renaming the file.
- **`from price_tools import *`.** It takes every name, so a reader cannot tell where a function comes from. List the names.
- **Putting a function inside the main block.** Importing files cannot get it.
- **Leaving a `print` outside the guard.** Every import prints it.

Press `n` and do the exercise.
