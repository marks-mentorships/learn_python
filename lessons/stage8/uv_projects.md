# A project of your own with uv

The course came with its packages ready. Now you make a project of your own, with packages that install the same way on every computer.

Run these commands **outside** the course folder, in a second tab:

```bash
deactivate
cd ~
```

`deactivate` turns the course environment off in this tab. Without it, uv warns that `VIRTUAL_ENV` does not match the new project.

## A project folder

```bash
uv init --no-package booking-report
cd booking-report
ls -a
```

```text
Initialized project `booking-report` at `/Users/an/booking-report`
.
..
.git
.gitignore
.python-version
README.md
main.py
pyproject.toml
```

| File | What it holds |
|---|---|
| `pyproject.toml` | The project's name, its Python version and its packages |
| `main.py` | A first script |
| `README.md` | An empty page for notes |
| `.python-version` | The Python version that uv uses here |
| `.gitignore`, `.git` | uv also made a git repo |

`--no-package` asks for a simple project with `main.py`. Without it, uv 0.13 makes a package with a `src/` folder, which one script does not need.

```bash
cat pyproject.toml
```

```text
[project]
name = "booking-report"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
requires-python = ">=3.14"
dependencies = []
```

uv chose a Python that it found on this computer. Your number may differ, for example `3.13`.

## Add packages

A **dependency** is a package that your project needs.

```bash
uv add duckdb
```

```text
Using CPython 3.14.7
Creating virtual environment at: .venv
Resolved 2 packages in 222ms
Installed 1 package in 4ms
 + duckdb==2.0.1
```

Some tools are only for the person who works on the code, such as pytest. `--dev` puts them in their own group.

```bash
uv add --dev pytest
```

```text
Resolved 8 packages in 439ms
Installed 5 packages in 20ms
 + iniconfig==2.3.1
 + packaging==26.4
 + pluggy==1.7.0
 + pygments==2.21.0
 + pytest==9.2.0
```

The end of `pyproject.toml` now reads:

```toml
dependencies = [
    "duckdb>=2.0.1",
]

[dependency-groups]
dev = [
    "pytest>=9.2.0",
]
```

`uv add` did three things. It wrote the package to `pyproject.toml`, it recorded exact versions in `uv.lock`, and it installed them in `.venv/`. Your version numbers may be newer.

`pyproject.toml` says which versions are **allowed**: 2.0.1 or newer. `uv.lock` says which version you **got**: exactly 2.0.1.

![pyproject.toml says duckdb 2.0.1 or newer. It points to uv.lock, which says duckdb is exactly 2.0.1. uv.lock points to the .venv folder on two laptops, and both have duckdb 2.0.1.](../../images/stage8/uv_projects/01_lock_file.png)

```bash
uv tree
```

```text
Resolved 8 packages in 7ms
booking-report v0.1.0
├── duckdb v2.0.1
└── pytest v9.2.0 (group: dev)
    ├── iniconfig v2.3.1
    ├── packaging v26.4
    ├── pluggy v1.7.0
    └── pygments v2.21.0
```

The indented packages are the ones that pytest needs itself.

## Run

```bash
uv run main.py
```

```text
Hello from booking-report!
```

Before `uv run` starts your script, it makes sure that the environment has what the lock file lists. You do not activate anything. If you delete `.venv/`, the next `uv run` makes it again:

```text
Using CPython 3.14.7
Creating virtual environment at: .venv
Installed 6 packages in 11ms
Hello from booking-report!
```

## What goes into git

```bash
git add -A
git ls-files
```

```text
.gitignore
.python-version
README.md
main.py
pyproject.toml
uv.lock
```

`pyproject.toml`, `uv.lock` and `.python-version` go in. `.venv/` stays out: the `.gitignore` from `uv init` already lists it.

## On another machine

A teammate clones your repo and runs one command in it:

```bash
uv sync
```

```text
Using CPython 3.14.7
Creating virtual environment at: .venv
Resolved 8 packages in 5ms
Installed 6 packages in 17ms
 + duckdb==2.0.1
 + iniconfig==2.3.1
 + packaging==26.4
 + pluggy==1.7.0
 + pygments==2.21.0
 + pytest==9.2.0
```

They get the same package versions as you.

## You have done this already

`uv sync` installed this course from its own `uv.lock`. That is why every learner has the same pandas.

## Common mistakes

- **Running `uv init` inside another project.** uv adds the new project to the outer `pyproject.toml`, and prints ``Adding `inner` as member of workspace``. In the course folder this would change the course. Check with `pwd` first.
- **Editing `uv.lock` by hand.** uv writes it. Use `uv add` and `uv remove`.
- **Using `uv pip install` in a project.** It changes `.venv/` but not `pyproject.toml`, so nobody else gets the package. The next `uv sync` removes it.

To go on with the course, run `cd ~/learn_python && source .venv/bin/activate`.

Press `n` and do the exercise.
