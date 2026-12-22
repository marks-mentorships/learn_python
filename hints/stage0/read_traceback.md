## Hint 1

The last line of the error says what went wrong. The nearest line above it that starts with `File` gives the line number. For a misspelled name, Python even suggests the right one.

## Hint 2

After the first fix you get `TypeError: can only concatenate str (not "int") to str`. `+` joins text with text only. `total` is a number.

## Hint 3

Use `int(nights)` in the `total` line. In the `print` line, change `total` to `str(total)`.
