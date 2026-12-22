# Text and f-strings

## Text is a str

Text in quotes is a **string**, and its type is `str`. `len()` counts its characters. Square brackets pick characters out.

```python
city = "Hanoi"
print(type(city))
print(len(city))
print(city[0])
print(city[:3])
```

```text
<class 'str'>
5
H
Han
```

- Counting starts at 0, so `city[0]` is the first character.
- `city[:3]` is the first three characters: positions 0, 1 and 2.

## Methods

A **method** is an action that belongs to a value. You write it after a dot.

| Method | What it returns |
|---|---|
| `.strip()` | the text without spaces at the ends |
| `.lower()` | all small letters |
| `.upper()` | all capitals |
| `.title()` | a capital at the start of each word |
| `.replace(old, new)` | the text with every `old` changed to `new` |

Each method returns a **new** string. The original does not change unless you store the result.

```python
city = "  hoi an "
city.strip()
print(len(city))
city = city.strip()
print(len(city))
print(city.title())
print(city.upper())
```

```text
9
6
Hoi An
HOI AN
```

The second line made a clean string and threw it away. The fourth line kept it.

Methods **chain**: you write one after another, and they run from left to right.

```python
print("  HANIO ".strip().title().replace("Hanio", "Hanoi"))
```

```text
Hanoi
```

![The text "  HANIO " with its spaces shown as empty cells. It passes through .strip(), which gives "HANIO", then .title(), which gives "Hanio", then .replace("Hanio", "Hanoi"), which gives "Hanoi".](../../images/stage1/strings/01_method_chain.png)

## Comparing

`=` stores a value. `==` compares two values and gives `True` or `False`.

```python
city = "hanoi"
print(city == "Hanoi")
print(city.title() == "Hanoi")
```

```text
False
True
```

Capitals and spaces count. Clean text before you compare it. This is the same problem as a `WHERE city = 'Hanoi'` that misses rows with messy values.

## f-strings

An **f-string** is a string with an `f` before the quotes. Python replaces each `{...}` with the value inside it.

```python
city = "Hue"
nights = 2
print(f"{city}: {nights} nights")
```

```text
Hue: 2 nights
```

A colon inside the braces sets the format.

```python
amount = 2550000
share = 0.256
print(f"{amount:,}")
print(f"{share:.1f}")
print(f"{share:.1%}")
```

```text
2,550,000
0.3
25.6%
```

- `:,` puts commas between thousands.
- `:.1f` shows one decimal.
- `:.1%` multiplies by 100, shows one decimal and adds `%`.

## Text and numbers

`"3"` is text. `3` is a number. Convert with `int()`, `float()` and `str()`.

```python
print(int("3") + 1)
print(float("3.5") + 1)
print(str(3) + " nights")
print("3" * 2)
```

```text
4
4.5
3 nights
33
```

Text times a number repeats the text.

`int()` only reads a whole number written without commas. `int("3.5")` and `int("1,000")` both stop the script:

```text
ValueError: invalid literal for int() with base 10: '3.5'
```

```text
ValueError: invalid literal for int() with base 10: '1,000'
```

## Worked example

```python
raw = "  da nang "
city = raw.strip().title()
print(city, len(raw), len(city))
print(city[0], city[:2])
print(city == "Da Nang", raw == city)
print(f"{city}: {2550000:,} VND, {0.256:.1%} of the total")
```

```text
Da Nang 10 7
D Da
True False
Da Nang: 2,550,000 VND, 25.6% of the total
```

`raw` still has its spaces. Only `city` is clean.

## Common mistakes

- **Calling `city.strip()` without storing it.** Write `city = city.strip()`.
- **Forgetting the `f` before the quotes.** `print("{city}: {nights} nights")` prints the braces and the names as they are.
- **Comparing before cleaning.** `"Hanoi " == "Hanoi"` is `False` because of one space.
- **Doing sums with text.** A number read from a file is often text. Convert it with `int()` first.

Press `n` and do the exercise.
