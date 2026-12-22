## Hint 1

Convert `amount_text` first. You cannot divide text or add thousands commas to it.

## Hint 2

Start with `label = f"{booking_id} | {city} | "` and add one part at a time. Run the file after each part. `:,` adds the commas and `:.1%` makes the percentage.

## Hint 3

The last two parts are `{amount:,} VND | {amount / city_total:.1%} of city`. `amount` is `int(amount_text)`.
