## Hint 1

Four small calculations, one line each. The cleaning fee is paid once, not per night.

## Hint 2

30% of a number is the number times `0.3`. That gives a float, so put it inside `round( )`. For weeks, look at `//` and `%` in the lesson.

## Hint 3

`total = price_per_night * nights + cleaning_fee`, `deposit = round(total * 0.3)`, `full_weeks = nights // 7`. The last line uses `%` in the same way.
