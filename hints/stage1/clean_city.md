## Hint 1

Clean first, then use the clean name for the other two values.

## Hint 2

Chain the methods: `raw_city.strip()` returns text, so you can write `.title()` right after it. Do the `.replace()` last, when the capitals are predictable.

## Hint 3

`city = raw_city.strip().title().replace("Hanio", "Hanoi")` and `code = city[:3].upper()`. For `is_hanoi`, compare `city` with `"Hanoi"` using `==`.
