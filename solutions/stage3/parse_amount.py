def parse_amount(text):
    """Return the amount as a whole number, or None when there is no value."""
    if text is None:
        return None
    text = text.replace("VND", "").replace(",", "").strip()
    if text == "":
        return None
    return int(text)
