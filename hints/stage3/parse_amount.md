## Hint 1

Handle "no value" first. `None` is not text, so any text method on it crashes. Test for it before anything else.

## Hint 2

Remove `"VND"` and the commas with `.replace(..., "")`, then `.strip()`. If nothing is left, return `None`. Compare with `""`, and do not write `if not amount`, which would also catch 0.

## Hint 3

Order: `if text is None: return None`. Then `text = text.replace("VND", "").replace(",", "").strip()`. Then return `None` if `text == ""`. Then `return int(text)`.
