# learn_python: authoring guide

An interactive, rustlings-style CLI course (`python-learn`): Python for data work. It runs on **Mac** (zsh) and on **Windows through WSL** (Ubuntu, bash). Learners have finished [learn_terminal](https://github.com/marks-mentorships/learn_terminal) and [learn_git_github](https://github.com/marks-mentorships/learn_git_github), and know basic SQL. Do not teach `cd`, `git` or `SELECT` again; link back when needed.

The course runs on the shared engine, [learn_engine](https://github.com/marks-mentorships/learn_engine). This repo holds content, checks and a short `cli/main.py`. The clone lives at `~/learn_python`.

**Read [SPEC.md](SPEC.md) before you write anything.** It has the outline of every lesson, and the complete scaffold, solution, check and hints of every exercise. Its code was run. Copy it, do not retype it. If you must change it, change SPEC.md too.

## Files for one item

| What | Path |
|---|---|
| Lesson page | `lessons/stageN/<id>.md` and its built `.html` |
| Exercise file | `exercises/stageN/<id>.py`: the task in the docstring, then the scaffold |
| Original | `originals/stageN/<id>.py`: byte for byte the same as the exercise file |
| Solution | `solutions/stageN/<id>.py` |
| Check | `checks/stageN/test_<id>.py`, named by `test:` on the item |
| Hints | `hints/stageN/<id>.md`: exactly 3 `## Hint N` sections |
| Quiz | `quiz/stageN.yaml`, attached to the stage's last item |
| Drawing | `images/stageN/<id>/01_name.png`, one per lesson |

An exercise's `lesson:` points at the page that teaches it, so one page serves several exercises. An `id` never changes: `progress.txt` stores it. An id is also a file name, so it must never be the name of a module (`json`, `csv`, `types`, `pandas`): Python would import the learner's file instead.

After writing Markdown, build the HTML: `uv run python build_lessons.py lessons/stageN/<id>.md`. Never edit `.html` by hand.

## Writing style

Read one page of learn_git_github first and match it, for example `../learn_git_github/lessons/stage3/restore_files.md`.

- Short, plain sentences. Active voice. One idea per sentence. Bold a term the first time you define it.
- Show the code, then say what each part does.
- Show real output. Run the code from the course folder with the course's Python and paste what you see. Never type a result by hand, and never paste a personal name, email or home path.
- Use the course data in examples: bookings, listings, guests, VND. The people are Linh (founder), Tuan (engineer) and An (analyst, the learner's role).
- Where Mac and WSL differ, write both, as `**Mac:** ...` and `**WSL:** ...` lines. Example: a new tab is **Cmd + T** on a Mac and **Ctrl + Shift + D** in Windows Terminal.
- Compare with SQL where it helps. Learners know `WHERE` and `GROUP BY`.
- Do not use a Python feature before the stage that teaches it. `range`, `break` and `continue` come in lesson 2.4, functions in Stage 3, comprehensions in lesson 3.4, `try` in lesson 4.5.
- No filler words, no hype, and no em dashes.

**Lesson page:** `# Title`, short `##` sections in the order of SPEC.md, one drawing next to the text it explains, the worked example with its output, a `## Common mistakes` list, and a last line: `Press \`n\` and do the exercise.` or `Press \`n\` to move on.`

**Exercise file:** `Exercise: <title>`, the task, what the results must look like, `Run it:` and `Check it:`. Every exact name, message and format that the check wants stands in this text.

**Hints:** Hint 1 says where to look. Hint 2 names the tool. Hint 3 gives the decisive lines.

## Checks

`verifier: local` is built into the engine. It checks the syntax of the exercise file and runs the `test:` file with pytest. The course has no verifier of its own.

- Use `checks/helpers.py`: `load` (import the file), `load_with` (run it with other input values), `run_script` (run it as a program) and `check` (compare, with a plain message).
- Call `load(...)` **inside** a test function. Learner code that runs at the top of a check file or in a fixture turns every mistake into a "collection error".
- Never use `capsys`. To look at printed text, use `redirect_stdout` as in `checks/stage0/test_read_traceback.py`, or `run_script`.
- Do not use classes or parametrized tests in a check. The engine reads test names from pytest's output, and shows them to the learner. Name a test after what it proves.
- Give every failure a message that says what to do, in one sentence of at most 200 characters.
- Check what the code does, not how it is written. Any correct answer must pass.
- Call functions with values that the task does not show, so a typed-in answer fails.
- Every exercise fails on its untouched scaffold and passes with its solution. At least one test must fail even if the function returns `None`.
- Numbers in a check come from the data. Work them out a second way (plain Python against pandas, for example) before you write them down.
- No check uses the internet. The `api` fixture starts the practice API on a free port. Learners use `python tools/stub_api.py` on port 8642.
- Learner files write only to `workspace/`. Checks write only to `tmp_path`.

## Library behaviour

SPEC.md, "Library behaviour that the content relies on", lists what changed in pandas 3 and DuckDB 2.0. The most common mistakes in examples:

- `duckdb.sql(...).fetchone()` does not exist any more. Use `.fetchall()` or `.df()`.
- `con.execute(...).fetchone()` leaves the connection busy. Use `.fetchall()`.
- Chained assignment in pandas never works. Use `.loc`.
- `uv init` in the course folder changes the course's `pyproject.toml`. Never tell a learner to run it there.

The versions are pinned with `==` in `pyproject.toml`. After an upgrade, run every worked example again.

## Quizzes

One file per stage, 8 questions, one for each topic that SPEC.md lists for the stage. Use `multiple_choice` with options `a` to `d`, or True/False. Each question has an `explanation` and a `related_item` that names an item id from this stage.

- The correct option must not be the longest one.
- Spread the correct answers across a, b, c and d.
- The engine shuffles options. In an explanation write "option b"; never "the first option" or "all of the above".
- Run every code snippet that a question asks about.

## Drawings

Load the `draw-like-me` skill and follow its style: ink on white, handwriting, one violet highlight on the point, at most one blue accent. One drawing per lesson, with the content that SPEC.md describes. The alt text says what the picture shows. Values in a drawing match the data and the page. Open every picture and check for cut-off text, overlaps and wrong data.

## Tests

```bash
uv run pytest -q tests          # solutions pass, scaffolds fail, data matches its generator
uv run python-learn lint        # curriculum and files agree
```

`tests/test_engine_smoke.py` takes one to two minutes. For one exercise, put your solution in `exercises/stageN/<id>.py`, run `uv run pytest checks/stageN/test_<id>.py`, then copy the original back.

Do not run `uv run pytest` on `checks/` as a whole: those tests fail until a learner solves the exercises.

## Rules for agents working in parallel

- Touch only your own stage's files: `lessons/stageN/`, `exercises/stageN/`, `originals/stageN/`, `solutions/stageN/`, `checks/stageN/`, `hints/stageN/`, `quiz/stageN.yaml` and `images/stageN/`.
- Do not edit `curriculum.yaml`, `cli/`, `tests/`, `tools/`, `data/`, `checks/helpers.py` or `checks/conftest.py`. If something there is wrong, say so in your report.
- Port 8642 may be in use by another agent. Use `python tools/stub_api.py <port>` with another port for your own runs.
- Do not commit or push unless your task says so.
- Never link to a private repo from this course.
