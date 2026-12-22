## Hint 1

Three steps: sort, take the first `n`, keep only the names. One of `sorted(rows)` and `rows.sort()` changes the original list.

## Hint 2

Sort by a tuple with two parts: the price from high to low, then the name from A to Z. A minus sign flips the order of a number.

## Hint 3

`ranked = sorted(listings, key=lambda row: (-row["price_vnd"], row["name"]))`. Then return a comprehension over `ranked[:n]` that picks `row["name"]`.
