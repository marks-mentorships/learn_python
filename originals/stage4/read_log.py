"""Exercise: Read the app's log

data/app.log has one line per event:

    2026-01-05 08:06:17 INFO booking saved booking=B0020

The third word is the level: INFO, WARNING or ERROR.

    count_levels(path)            returns the number of lines per level,
                                  for example {"INFO": 2, "ERROR": 1}
    save_errors(path, out_path)   writes the ERROR lines to a new file, one per
                                  line, unchanged, and returns how many it wrote

Skip empty lines.

Run it:   python exercises/stage4/read_log.py
Check it: press v in the course window.
"""


def count_levels(path):
    """Return a dictionary: level -> number of lines."""
    # TODO


def save_errors(path, out_path):
    """Copy the ERROR lines to out_path and return how many there are."""
    # TODO


if __name__ == "__main__":
    print(count_levels("data/app.log"))
