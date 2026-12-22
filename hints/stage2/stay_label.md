## Hint 1

Go from small to large. Then each branch only needs to check its upper edge, because the smaller cases are already gone.

## Hint 2

The first test is `if nights < 1:`. The next is `elif nights <= 2:`. The last group needs no test at all.

## Hint 3

After those two, add `elif nights <= 6:` with `label = "standard"`, then `else:` with `label = "long"`. Indent each `label` line by four spaces.
