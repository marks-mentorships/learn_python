"""Exercise: Start your own project

Make a project outside the course folder. In your second tab:

    deactivate                       turns the course environment off in this tab
    cd ~
    uv init --no-package booking-report
    cd booking-report
    uv add duckdb
    uv add --dev pytest
    uv run main.py                   prints: Hello from booking-report!
    uv tree                          shows the packages with their versions

This step needs the internet: uv downloads the packages.

Then fill in LOCKED_DUCKDB below with the version of duckdb that uv tree shows,
without the letter v. If your project is in another folder, change PROJECT.

To go on with the course afterwards:  cd ~/learn_python && source .venv/bin/activate

Check it: press v in the course window.
"""

PROJECT = "~/booking-report"

LOCKED_DUCKDB = ""  # TODO: such as "1.2.3"
