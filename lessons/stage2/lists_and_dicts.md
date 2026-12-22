# Lists and dictionaries

So far one name held one value. Real data has many values: 600 booking ids, or all the columns of one booking. Python has two containers for this. A **list** holds values in order. A **dictionary** holds values with names.

## Lists

Write a list with square brackets and commas. `len()` counts the items.

```python
ids = ["B0001", "B0002"]
print(len(ids), ids[0], ids[-1])
```

```text
2 B0001 B0002
```

The number in the brackets is the **index**, the position of an item. It starts at 0. A negative index counts from the end, so `ids[-1]` is the last item.

`append` adds one item to the end of the list:

```python
ids.append("B0003")
ids.append("B0004")
print(ids)
```

```text
['B0001', 'B0002', 'B0003', 'B0004']
```

A **slice** gives a new list with part of the items. `ids[-3:]` starts at the third item from the end and goes to the end. `ids[:2]` starts at the beginning and stops before index 2.

```python
print(ids[-3:])
print(ids[:2])
```

```text
['B0002', 'B0003', 'B0004']
['B0001', 'B0002']
```

## Dictionaries

Write a dictionary with curly brackets. Each entry is a **key** (the name), a colon and a **value**.

```python
booking = {"city": "Hue", "nights": 2}
print(booking["city"])
```

```text
Hue
```

The same form adds a new key or changes an old one:

```python
booking["status"] = "confirmed"
booking["nights"] = 4
print(booking)
```

```text
{'city': 'Hue', 'nights': 4, 'status': 'confirmed'}
```

## Missing keys

Asking for a key that is not there stops the program:

```python
booking = {"city": "Hue"}
print(booking["note"])
```

The last line of the error is:

```text
KeyError: 'note'
```

`get` does not stop. It takes the key and a **default**, the value to give when the key is missing.

```python
print(booking.get("note", "none"))
print(booking.get("city", "none"))
```

```text
none
Hue
```

## A table is a list of dictionaries

One row is one dictionary. The column names are the keys. The whole table is a list of those dictionaries. A CSV reader and an API give you data in this shape, and you use it in Stages 2 to 4.

![A bookings table with the columns booking_id, city and nights and three rows, next to the same rows written as a list of three dictionaries. The B0002 row and its dictionary are highlighted. An arrow joins the value 10 in the table to "nights": 10 in the dictionary.](../../images/stage2/lists_and_dicts/01_table_as_list.png)

In SQL you would write `SELECT city FROM bookings` to read a column. Here you pick a row by its index, then a value by its key.

```python
bookings = [
    {"booking_id": "B0001", "city": "Hoi An", "nights": 3},
    {"booking_id": "B0002", "city": "Sa Pa", "nights": 10},
]
print(len(bookings), bookings[-1]["city"])
bookings[0]["status"] = "confirmed"
print(bookings[0])
print(bookings[1].get("status", "unknown"))
```

```text
2 Sa Pa
{'booking_id': 'B0001', 'city': 'Hoi An', 'nights': 3, 'status': 'confirmed'}
unknown
```

Read `bookings[-1]["city"]` from left to right: the last row, then its city.

## Two names, one list

`b = a` does not copy a list. It gives the same list a second name.

```python
a = ["B0001", "B0002"]
b = a
b.append("B0003")
print(a)
```

```text
['B0001', 'B0002', 'B0003']
```

Use `copy()` when you want a second list:

```python
c = a.copy()
c.append("B0004")
print(a)
print(c)
```

```text
['B0001', 'B0002', 'B0003']
['B0001', 'B0002', 'B0003', 'B0004']
```

Dictionaries work the same way.

## Common mistakes

- **Writing `ids = ids.append(x)`.** `append` changes the list and gives back `None`, so this sets `ids` to `None`. Write `ids.append(x)` on a line by itself.
- **Reading `ids[len(ids)]`.** The indexes of a list with 2 items are 0 and 1. `ids[2]` stops with `IndexError: list index out of range`. The last item is `ids[-1]`.
- **Using `booking["note"]` for a key that only some rows have.** Use `booking.get("note", "none")`.
- **Thinking `b = a` made a copy.** Use `a.copy()`.

Press `n` and do the exercise.
