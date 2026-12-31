# Course card: Learn Python for data

Python for data work, for beginners who can read SQL. The learner fills in the `TODO` parts of one `.py` file per exercise. The course runs that file's tests and shows one `PASS` or `FAIL` line per test.

- **Command:** `python-learn`, installed in the course's `.venv`. From your shell, run it as `.venv/bin/python-learn`. If `.venv` is missing, the learner has not installed the course yet: send them to "Start" in `README.md`.
- **Stages and place:** `.venv/bin/python-learn list`. `>>` marks the item the course is on. Its id is the first line of `progress.txt` after the warning (no file yet: the first item).
- **Files of an item:** exercise `exercises/stageN/<id>.py`, with the task in the text at the top. Hints `hints/stageN/<id>.md`. Lesson pages `lessons/stageN/*.md` (not the `.html`).
- **Check:** `.venv/bin/python-learn verify`. It checks only the item the course is on. It exits with 0 on a fail too: read the `PASS` and `FAIL` lines. A pass is saved in the learner's progress.
- **See what a file prints:** the `Run it:` line at the top of the exercise file gives the command. From your shell, put `.venv/bin/` in front of its `python` or `pytest`. The learner types it as written, in their second terminal tab.
- **Must be running:** nothing for the check. Only the learner's own runs in Stage 7, and of `nightly_load` in Stage 8, need the practice API: `python tools/stub_api.py` in a third tab. It runs when `curl -s http://127.0.0.1:8642/health` prints `{"status": "ok"}`. If it does not, ask the learner to start it. Do not start it yourself.
- **Move to another item:** the learner types `python-learn --go <number from list>` in the course tab. Do not run it yourself: it opens the course screen. A jump is safe: each check needs only its own exercise file. One own run needs earlier work: `export_parquet` reads the file that a run of `load_table` writes.
- **Skill map:** the 9 stages from `list`, one line each.
- **Closed, never open:** `solutions/`, `checks/`, `SPEC.md`, `curriculum.yaml`, `tests/`, and the `answer` and `explanation` lines in `quiz/`.
- **Your eyes only, never show or reword:** `hints/` (Hint 3 gives the decisive lines of the solution) and the quiz prompts. Read prompts only with `grep "prompt:" quiz/stageN.yaml`, and change the numbers when you use one.
- **Open:** `README.md`, `GLOSSARY.md`, `lessons/`, `exercises/`, `originals/` (the untouched exercise files), `data/` (the CSV, JSON and log files that the exercises read), `tools/stub_api.py`, and `workspace/` (files that the learner's runs write; it is missing until the first such run).
