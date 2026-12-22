def split_rows(rows):
    """Return (good, bad)."""
    good = []
    bad = []
    for row in rows:
        try:
            nights = int(row["nights"])
        except ValueError:
            bad.append(row)
        else:
            good.append({**row, "nights": nights})
    return good, bad
