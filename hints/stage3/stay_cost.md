## Hint 1

Work in steps inside the function: first the nights, then the discount, then the fee. Finish with `return`.

## Hint 2

Store the first part in a variable. An `if nights >= 7:` changes that variable. Everything after the `if` runs for both kinds of stay.

## Hint 3

`amount = price_per_night * nights`, then `if nights >= 7:` with `amount = amount * 90 // 100` indented below it, then `return amount + cleaning_fee`.
