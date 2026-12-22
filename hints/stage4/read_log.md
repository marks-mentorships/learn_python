## Hint 1

`line.split()` cuts a line into words. The level is the word at position 2. Check for an empty line before you ask for that word.

## Hint 2

Use the counting pattern from Stage 2 for `count_levels`. In `save_errors`, open the second file with mode `"w"`, and add `"\n"` to each line that you write.

## Hint 3

In both loops: `if line.strip() == "": continue`, then `level = line.split()[2]`. Compare `level == "ERROR"`, not `"ERROR" in line`.
