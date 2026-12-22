"""Exercise: A script for the terminal

Finish main. This command:

    python exercises/stage8/report_script.py data/bookings.csv --month 2026-03

prints one line, for the confirmed bookings with a check_in in that month:

    2026-03: 78 bookings, 249,470,000 VND

    - csv_path is a required argument, --month a required option
    - when it works, main returns 0
    - when the file does not exist, main logs an error with logging.error, prints
      nothing, and returns 1

Run it with the command above, then with a file name that does not exist. echo $?
right after a command shows its exit code.

Check it: press v in the course window.
"""

import argparse
import csv
import logging
import sys


def main(argv=None):
    """Print the report for one month. Return 0, or 1 when the file is missing."""
    parser = argparse.ArgumentParser(description="Report one month of bookings.")
    # TODO: add the two arguments
    args = parser.parse_args(argv)
    # TODO: read the file, print the line, return 0 or 1


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    sys.exit(main())
