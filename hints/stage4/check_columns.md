## Hint 1

Collect the missing names in a list first. Raise only if that list is not empty.

## Hint 2

A comprehension finds them: each name in `required` that is `not in reader.fieldnames`. `", ".join(names)` turns a list into text.

## Hint 3

`missing = [name for name in required if name not in reader.fieldnames]`, then `if missing:` and `raise ValueError(f"missing columns: {', '.join(missing)}")`. After the `with` block: `if not rows: raise ValueError("no rows")`.
