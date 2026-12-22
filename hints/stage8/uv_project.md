## Hint 1

Check where you are with `pwd` before `uv init`. You should be in your home folder, not in `learn_python`.

## Hint 2

Run `uv add` inside `~/booking-report`. Open `pyproject.toml` after each command and look at what changed. `uv tree` prints lines such as `duckdb v2.0.1`.

## Hint 3

Run `cd ~ && uv init --no-package booking-report && cd booking-report`, then `uv add duckdb`, then `uv add --dev pytest`, then `uv tree`. Copy the duckdb version into `LOCKED_DUCKDB`, for example `"2.0.1"`.
