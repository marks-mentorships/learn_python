## Hint 1

Add the two arguments first and run the script with `--help`. Then read the file and count. Handle the missing file last.

## Hint 2

A name without dashes is a required argument. `--month` needs `required=True`. The file name is then `args.csv_path`. Python's error for a missing file is `FileNotFoundError`.

## Hint 3

`parser.add_argument("csv_path")` and `parser.add_argument("--month", required=True)`. Put the `with open(...)` block inside `try`. In `except FileNotFoundError:` write `logging.error("file not found: %s", args.csv_path)` and `return 1`. At the end, print the f-string and `return 0`.
