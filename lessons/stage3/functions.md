# Functions

## Why functions

A **function** is one name for a piece of work. You write the work once and call it for every booking. You can also test it alone.

In SQL you call functions such as `ROUND` and `SUM`. In Python you also write your own.

From here on, the exercises give you the `def` line and you write the body.

## Anatomy

```python
def stay_cost(price, nights, cleaning_fee=150_000):
    """Price of one stay in VND."""
    return price * nights + cleaning_fee
```

- `def` starts a function. `stay_cost` is its name. The line ends with a colon.
- The **parameters** `price`, `nights` and `cleaning_fee` are names for the values that come in.
- The **body** is every indented line below the `def` line.
- The **docstring** is the text in triple quotes. It says what the function does.
- `return` sends the result back.

Defining a function runs nothing. The body runs when you **call** the function, with brackets:

```python
print(stay_cost(850_000, 3))
```

```text
2700000
```

![A box labelled stay_cost. Arrows go in with 850_000 for price and 3 for nights, and a dashed arrow with cleaning_fee=150_000. One arrow labelled return comes out with 2_700_000. Below, show_cost, which only prints, writes 1000000 to the screen, and result is None.](../../images/stage3/functions/01_in_and_out.png)

## `return` is not `print`

`return` hands a value back to the **caller**, the line that called the function. The caller can store it and use it again. `print` only shows text on the screen.

A function without `return` gives back `None`:

```python
def show_cost(price, nights):
    print(price * nights)


result = show_cost(500_000, 2)
print(result)
```

```text
1000000
None
```

The first line of output comes from the `print` inside the function. `result` holds `None`, so the price is lost to the program.

## Default values

`cleaning_fee=150_000` is a **default value**. The caller may leave that argument out, or pass it by name:

```python
print(stay_cost(850_000, 3))
print(stay_cost(850_000, 3, cleaning_fee=0))
```

```text
2700000
2550000
```

An **argument** is a value you pass in a call. Parameters with a default go after the ones without.

## `None` means "no value"

`None` stands for a missing value, like `NULL` in SQL. Test for it with `is None`.

```python
def label(amount):
    if amount is None:
        return "no value"
    return f"{amount:,} VND"


print(label(None))
print(label(0))
```

```text
no value
0 VND
```

Do not write `if not amount` for this. It is also true for `0` and `""`, and 0 is a real amount:

```python
print(not 0, not "", not None)
```

```text
True True True
```

## Leaving early

A `return` inside an `if` ends the function at once. The lines below it do not run. `label` above does this: handle the odd cases first, then write the normal case without extra indentation.

## Worked example

Save this as a file, or read it line by line:

```python
def stay_cost(price, nights, cleaning_fee=150_000):
    """Price of one stay in VND."""
    return price * nights + cleaning_fee


print(stay_cost(850_000, 3))
print(stay_cost(850_000, 3, cleaning_fee=0))


def show_cost(price, nights):
    print(price * nights)


result = show_cost(500_000, 2)
print(result)
```

```text
2700000
2550000
1000000
None
```

## Common mistakes

- **`return` inside a loop by accident.** The function ends at the first item:

```python
def total(nights_list):
    result = 0
    for nights in nights_list:
        result = result + nights
        return result


print(total([2, 10, 8]))
```

```text
2
```

Move `return result` left, to line up with `for`. Then it runs after the loop.

- **Defining a function and never calling it.** The file runs and prints nothing.
- **Leaving out the brackets.** `stay_cost` is the function itself. `stay_cost(850_000, 3)` calls it.
- **Using `print` where you need `return`.** A check sees `None`.

Press `n` and do the exercise.
