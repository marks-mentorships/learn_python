import csv


def read_checked(path, required):
    """Return the rows of a CSV file, or raise ValueError when it is not usable."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [name for name in required if name not in reader.fieldnames]
        if missing:
            raise ValueError(f"missing columns: {', '.join(missing)}")
        rows = list(reader)
    if not rows:
        raise ValueError("no rows")
    return rows
