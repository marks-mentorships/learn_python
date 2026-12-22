# Welcome to Python for data

## What you will build

The course data comes from a small homestay booking app: 24 listings and 600 bookings, with prices in VND. Linh founded the company, Tuan is the engineer, and you work like An, the analyst.

You start with one booking. You finish with a tested script that loads bookings from an API into a database.

## Why Python after SQL

SQL answers questions about tables. But someone has to fetch the data, clean it, run the SQL and do it all again every night. Python does that work.

## How an exercise works

You use two terminal tabs and an editor.

**Tab 1** runs the course window, `python-learn`. Type a letter, then press **Enter**. These are the keys you need most:

| Key | What it does |
|---|---|
| `l` | opens the lesson in your browser |
| `v` | checks your work |
| `h` | shows all three hints at once, so read them one at a time |
| `n` | goes to the next item. An exercise must pass first, or be skipped |
| `s` | skips an exercise, after you confirm with `y` |
| `x` | puts the exercise file back to its start, without asking |

**Tab 2** is for your own commands. Open it now (**Mac:** **Cmd + T**. **WSL:** **Ctrl + Shift + D** in Windows Terminal). Then run:

```bash
cd ~/learn_python
source .venv/bin/activate
```

The prompt now starts with `(python-learn)`. The next lesson explains what that means.

For each exercise:

1. Open the exercise file in your editor.
2. Read the text at the top.
3. Replace the parts marked `TODO`, and save.
4. Run the file yourself in tab 2.
5. Press `v` in tab 1.

![A loop. In your editor you change first_script.py and save it. In tab 2 you run it and it prints "Hello, data". In tab 1, the course window, you press v. If the exercise has not passed yet, you edit the file again.](../../images/stage0/welcome/01_exercise_loop.png)

## What the check does

The check runs your code. It often runs it with values that are not in the file. So an answer that you typed in by hand fails.

## One round, as an example

Only read this for now. `v` works when the exercise is the current item in the course window.

The example uses `exercises/stage0/first_script.py`. You do this exercise soon. The file starts with a text that describes the task, then this code:

```python
print("Hello")
# TODO: change the line above, and add a second print line
```

An changes the first line and saves:

```python
print("Hello, data")
# TODO: change the line above, and add a second print line
```

Then An runs it in tab 2:

```bash
python exercises/stage0/first_script.py
```

```text
Hello, data
```

Then An presses `v` in tab 1. The course answers:

```text
  PASS test_script_runs
  FAIL test_prints_the_two_lines — the printed lines: expected ['Hello, data', 
'Nights booked: 12'], got ['Hello, data']
  FAIL test_python_does_the_multiplication — use 3 * 4 in the script instead of 
typing 12

FAIL: 2/3 test(s) failed. Fix and press v to retry.
```

A `FAIL` is normal. Each line says what is still missing. Here the second line of output is not there yet. You add it when you do the exercise.

## Common mistakes

- **Forgetting to save.** The check reads the file on disk, not the text in your editor.
- **Running from another folder.** Paths such as `data/bookings.csv` start at the course folder. Run `cd ~/learn_python` first.
- **A second tab without `(python-learn)` in front of the prompt.** Run `source .venv/bin/activate` in that tab.

Press `n` to move on.
