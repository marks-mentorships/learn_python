import argparse
import csv
import logging
import sys


def main(argv=None):
    """Print the report for one month. Return 0, or 1 when the file is missing."""
    parser = argparse.ArgumentParser(description="Report one month of bookings.")
    parser.add_argument("csv_path")
    parser.add_argument("--month", required=True)
    args = parser.parse_args(argv)
    try:
        with open(args.csv_path, newline="", encoding="utf-8") as f:
            rows = [row for row in csv.DictReader(f) if row["status"] == "confirmed" and row["check_in"].startswith(args.month)]
    except FileNotFoundError:
        logging.error("file not found: %s", args.csv_path)
        return 1
    total = sum(int(row["amount_vnd"]) for row in rows)
    print(f"{args.month}: {len(rows)} bookings, {total:,} VND")
    return 0


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    sys.exit(main())
