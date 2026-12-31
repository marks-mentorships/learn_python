# Learn Python for data

An interactive course that teaches Python for data work in your terminal. You start with `print` and finish with a tested script that fetches bookings from an API, checks them and loads them into a database. You write `.py` files, and the course checks them.

The data comes from a small homestay booking app: 24 listings and 600 bookings. Everything runs on your own computer. No account, no Docker.

## Who it is for

Beginners in Python who want to become a data analyst, analytics engineer or data engineer. You should be able to use a terminal and git, and to read a SQL query with `WHERE`, `JOIN` and `GROUP BY`.

## What you'll be able to do

- Read an error message and find the line that caused it
- Clean text and numbers, and write functions that handle missing values
- Read and write text, CSV and JSON files
- Keep good rows, collect bad ones, and stop a job when a file is wrong
- Filter, join, group and clean tables with pandas
- Run SQL on files and DataFrames with DuckDB, and save tables and Parquet files
- Call an HTTP API with a token, collect all its pages, and retry when it is busy
- Write tests, start a project with uv, and build a script that is safe to run every night

## What you need

- **Mac**, or **Windows with WSL** (Ubuntu)
- **git**
- A text editor, such as VS Code
- **uv**, the tool that installs Python and its packages. Check with `uv --version`. If it is missing:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then close the terminal and open it again.

You do not need to install Python. uv downloads Python 3.13 for the course when you do not have it. You need the internet for the installation and for one exercise in Stage 8.

## Start

```bash
cd ~
git clone https://github.com/marks-mentorships/learn_python.git
cd learn_python
uv sync
source .venv/bin/activate
python-learn
```

Next time, only this:

```bash
cd ~/learn_python
source .venv/bin/activate
python-learn
```

The course remembers where you stopped. `python-learn doctor` checks that your computer has what the course needs.

## How it works

The course runs in one terminal tab. To use a key, type it and press **Enter**. Open a second tab for your own commands (Mac: **Cmd + T**, Windows Terminal: **Ctrl + Shift + D**). In that tab, run `cd ~/learn_python` and `source .venv/bin/activate` too.

- **Lessons**: press `l` to open the page in your browser. Read it, then press `n`.
- **Exercises**: open the file in your editor and read the task at the top. Change the parts marked `TODO`, save, and run the file in your second tab. Press `v` in the course tab to check it.

| Key | Action |
| --- | --- |
| `l` | Open the lesson |
| `v` | Check your work |
| `h` | Show all three hints. Read one at a time |
| `n` / `p` | Next / previous item |
| `s` | Skip this exercise |
| `x` | Put the exercise file back to its start |
| `c` | Open the whole curriculum in your browser |
| `r` | Start over from the first item. Your files stay |
| `q` | Quit |

| Command | What it does |
| --- | --- |
| `python-learn list` | Shows every item and your progress |
| `python-learn quiz` | Asks the quiz questions |
| `python-learn reset` | Asks first, then deletes your progress and puts every exercise file back |
| `python-learn certificate` | Makes a certificate page when every exercise is done and none is skipped |

Stages 7 and 8 use a practice API that runs on your own computer. Open a third tab, go to the course folder, activate the environment as above, and run `python tools/stub_api.py`. Leave it running.

## Study with an AI tutor

If you use an AI coding agent (Claude Code, Codex, Copilot, Cursor or Gemini CLI), the course has a tutor for it. Open the agent in the course folder and type:

```
tutor me
```

- The tutor asks a few questions to see what you already know. Then it teaches with one question at a time.
- Say `I'm stuck` when an exercise does not pass. The tutor checks your file with the course's own check and helps you find the mistake. It does not hand you the solution.
- Say `resume` next time. The tutor keeps your skill map in `tutor-state.md`, a private file that git ignores.
- Say `just tell me` if you want the answer to one question anyway.

You do not need an agent for the course. Everything works without one.

## Curriculum

9 stages, 21 lessons and 37 exercises, with a short quiz after each stage (72 questions in all).

| Stage | Topics | Lessons | Exercises |
| --- | --- | --- | --- |
| 0 Setup | Virtual environments, running a script, reading an error | 2 | 3 |
| 1 Values and text | Numbers, strings, f-strings | 2 | 3 |
| 2 Collections and loops | Lists, dictionaries, `if`, `for` | 2 | 4 |
| 3 Functions and modules | `return`, comprehensions, sorting, `import` | 3 | 5 |
| 4 Files and errors | Text, CSV, JSON, `try`, `raise` | 2 | 5 |
| 5 pandas | Load, filter, join, group, clean | 3 | 5 |
| 6 DuckDB from Python | SQL on files and DataFrames, database files, Parquet | 2 | 4 |
| 7 HTTP APIs | Requests, tokens, pages, retries | 2 | 4 |
| 8 A tested script | pytest, uv projects, command-line scripts, a nightly load | 3 | 4 |

## Where this course sits

1. Terminal: [learn_terminal](https://github.com/marks-mentorships/learn_terminal)
2. Git and GitHub: [learn_git_github](https://github.com/marks-mentorships/learn_git_github)
3. SQL
4. **Python for data** (this course)
5. Docker
6. The tool courses, such as [learn_snowflake](https://github.com/marks-mentorships/learn_snowflake) and [learn_ai_agents](https://github.com/marks-mentorships/learn_ai_agents)
7. The capstone project

## For contributors

[CLAUDE.md](CLAUDE.md) is the authoring guide. [SPEC.md](SPEC.md) describes every lesson and exercise. The course runs on [learn_engine](https://github.com/marks-mentorships/learn_engine).
