## Hint 1

Go through the docstring of `refund` sentence by sentence. Each sentence needs a test. A test with 30 days cannot see a mistake at 14.

## Hint 2

Test the exact edges: 14 and 7. Use an amount such as `1_000_000`, where half is easy to see. For the error, use `with pytest.raises(ValueError):` and call `refund` with -1 inside it.

## Hint 3

Add asserts for `refund(1_000_000, 14) == 1_000_000` and `refund(1_000_000, 7) == 500_000`. Add a test with `with pytest.raises(ValueError):` and `refund(1_000_000, -1)` indented below it.
