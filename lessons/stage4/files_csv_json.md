# Text, CSV and JSON files

Data work starts with a file: an export, a log, an answer from another system. Python reads and writes the three common kinds with its standard library, so you install nothing.

Run every example from the course folder. To try one, save it as `workspace/try.py` and run `python workspace/try.py`. Make the `workspace/` folder first with `mkdir -p workspace`.

## Paths

A **path** says where a file is. `Path` from `pathlib` holds one.

```python
from pathlib import Path

path = Path("data") / "bookings.csv"
print(path)
print(path.name)
print(path.exists())
print(Path("data/nope.csv").exists())
```

```text
data/bookings.csv
bookings.csv
True
False
```

- `/` joins parts of a path.
- `.name` is the file name without the folders.
- `.exists()` is `True` when the file is there.

`data/bookings.csv` is a **relative path**. It starts at the folder where you run the command, not at the folder that holds the script.

## Open and close

```python
with open("data/app.log", encoding="utf-8") as f:
    first = f.readline()
    print(f.closed)
print(f.closed)
print(repr(first))
```

```text
False
True
'2026-01-05 08:06:17 INFO booking saved booking=B0020\n'
```

- `open(...)` opens the file for reading. `f` is the open file.
- `with` closes the file when the indented block ends, also when an error stops the block.
- `f.readline()` reads one line. `repr` shows the value with its quotes, so you can see the `\n` at the end.

Always give `encoding="utf-8"`. It says how letters are stored in the file. Without it, names such as Nguyễn break on some systems.

## Read by line

A `for` loop over a file reads one line at a time, so a big file is fine.

```python
count = 0
with open("data/app.log", encoding="utf-8") as f:
    for line in f:
        if "payment" in line:
            count += 1
print(count)
```

```text
8
```

Each line ends in `\n`, the **newline** character. `line.strip()` removes it, together with spaces at both ends.

## Write

The second argument of `open` is the **mode**. Without it, you read.

| Mode | What it does |
|---|---|
| `"w"` | Writes. Creates the file if it is not there. An existing file is emptied first. |
| `"a"` | Adds to the end of the file. |

```python
from pathlib import Path

Path("workspace").mkdir(exist_ok=True)

with open("workspace/notes.txt", "w", encoding="utf-8") as f:
    f.write("Linh")
    f.write("Tuan")
    f.write("\n")
with open("workspace/notes.txt", "a", encoding="utf-8") as f:
    f.write("Nguyễn\n")
with open("workspace/notes.txt", encoding="utf-8") as f:
    print(repr(f.read()))

with open("workspace/notes.txt", "w", encoding="utf-8") as f:
    f.write("new\n")
with open("workspace/notes.txt", encoding="utf-8") as f:
    print(repr(f.read()))
```

```text
'LinhTuan\nNguyễn\n'
'new\n'
```

- `Path("workspace").mkdir(exist_ok=True)` makes the folder, and does nothing if it is already there.
- `f.write()` does not add a newline. That is why `Linh` and `Tuan` are stuck together.
- `f.read()` reads the whole file into one piece of text.
- The second `"w"` threw away everything that was in the file.

## CSV

A **CSV** file is a table as text: a header line, then one line per row, with commas between the values. `csv.DictReader` gives you one dictionary per row, with the column names as keys.

```python
import csv

with open("data/listings.csv", newline="", encoding="utf-8") as f:
    row = next(csv.DictReader(f))
print(row)
print(repr(row["price_vnd"]), int(row["price_vnd"]) * 2)
print(row["price_vnd"] * 2)
```

```text
{'listing_id': 'L01', 'name': 'Lotus House 1', 'city': 'Hanoi', 'room_type': 'house', 'price_vnd': '1220000', 'max_guests': '6'}
'1220000' 2440000
12200001220000
```

`next(...)` takes the first row only. Every value is text. `int()` turns it into a number. Without `int()`, `* 2` repeats the text, and there is no error to warn you.

`csv.DictWriter` writes dictionaries as rows:

```python
import csv
from pathlib import Path

Path("workspace").mkdir(exist_ok=True)
with open("workspace/prices.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["listing_id", "price_vnd"])
    writer.writeheader()
    writer.writerows([
        {"listing_id": "L01", "price_vnd": 1220000},
        {"listing_id": "L02", "price_vnd": 1650000},
    ])
print(Path("workspace/prices.csv").read_text(encoding="utf-8"))
```

```text
listing_id,price_vnd
L01,1220000
L02,1650000
```

- `fieldnames` sets the columns and their order.
- `writeheader()` writes the header line. `writerows()` writes a list of dictionaries.
- `read_text()` reads a whole file from its path.

Open CSV files with `newline=""`, for reading and for writing. The `csv` module then handles the line ends itself.

## JSON

**JSON** is text that holds objects `{...}` and arrays `[...]` inside each other. `data/reviews.json` is an array of review objects. `json.load` turns objects into dictionaries and arrays into lists, at any depth.

```python
import json

with open("data/reviews.json", encoding="utf-8") as f:
    reviews = json.load(f)
print(type(reviews), type(reviews[0]))
print(reviews[1]["guest"])
print(reviews[1]["tags"][0])
```

```text
<class 'list'> <class 'dict'>
{'name': 'Trần Minh', 'country': 'Vietnam'}
good breakfast
```

`reviews[1]["guest"]["country"]` goes step by step: the second review, then its guest, then the country.

`json.dump` writes Python data as JSON. Add these lines to the end of the same script:

```python
from pathlib import Path

Path("workspace").mkdir(exist_ok=True)
with open("workspace/one.json", "w", encoding="utf-8") as f:
    json.dump(reviews[1], f, ensure_ascii=False, indent=2)
print(Path("workspace/one.json").read_text(encoding="utf-8"))
```

```text
{
  "review_id": 2,
  "booking_id": "B0343",
  "rating": 4,
  "guest": {
    "name": "Trần Minh",
    "country": "Vietnam"
  },
  "tags": [
    "good breakfast"
  ]
}
```

`ensure_ascii=False` keeps `Trần` readable. `indent=2` puts each value on its own line.

![The same booking in three forms. A CSV line gives a Python dictionary whose nights value is the text '3'. A JSON object gives a dictionary whose nights value is the number 3.](../../images/stage4/files_csv_json/01_three_forms.png)

A CSV file cannot say that `3` is a number. A JSON file can: `3` is a number and `"3"` is text.

## Worked example

Read both kinds of file and look at the types.

```python
import csv
import json

with open("data/bookings.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
print(len(rows), rows[0]["booking_id"], repr(rows[0]["nights"]))

with open("data/reviews.json", encoding="utf-8") as f:
    reviews = json.load(f)
print(len(reviews), reviews[0]["guest"]["country"], repr(reviews[0]["rating"]))
```

```text
600 B0001 '3'
90 Australia 5
```

`list(...)` keeps all the rows, so you can use them after the file is closed. `'3'` has quotes because it is text. `5` has none because it is a number.

## Common mistakes

- **Opening with `"w"` to read.** The file is emptied as soon as it opens. To read, give no mode.
- **Splitting CSV lines on commas.** A value can hold a comma. This line is from `data/bookings_raw.csv`:

```python
import csv

line = 'B0132,L16,guest017@example.com,2026-04-13,1,2, Confirmed,"830,000"'
print(line.split(","))
print(next(csv.reader([line])))
```

```text
['B0132', 'L16', 'guest017@example.com', '2026-04-13', '1', '2', ' Confirmed', '"830', '000"']
['B0132', 'L16', 'guest017@example.com', '2026-04-13', '1', '2', ' Confirmed', '830,000']
```

`split` cut the amount in two. The `csv` module keeps `830,000` as one value.

- **Forgetting that CSV values are text.** Use `int()` before you add or compare numbers.
- **Running from another folder.** `data/app.log` is then not found. Run from the course folder.

Press `n` and do the exercise.
