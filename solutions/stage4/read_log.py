def count_levels(path):
    """Return a dictionary: level -> number of lines."""
    counts = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip() == "":
                continue
            level = line.split()[2]
            counts[level] = counts.get(level, 0) + 1
    return counts


def save_errors(path, out_path):
    """Copy the ERROR lines to out_path and return how many there are."""
    with open(path, encoding="utf-8") as f:
        errors = [line.strip() for line in f if line.strip() and line.split()[2] == "ERROR"]
    with open(out_path, "w", encoding="utf-8") as f:
        for line in errors:
            f.write(line + "\n")
    return len(errors)
