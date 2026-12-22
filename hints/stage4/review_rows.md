## Hint 1

Write `flatten` first and test it alone. `guest` is a dictionary inside a dictionary. `tags` is a list, and you only need its length.

## Hint 2

`review["guest"]["name"]` goes two levels deep. In `save_reviews`, `json.load(f)` gives the list. `csv.DictWriter(f, fieldnames=COLUMNS)` writes dictionaries.

## Hint 3

In `save_reviews`: load the list, open `csv_path` with `"w"`, `newline=""` and `encoding="utf-8"`, then call `writer.writeheader()` and `writer.writerows([flatten(r) for r in reviews])`. Return `len(reviews)`.
