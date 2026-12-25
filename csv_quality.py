"""Report structural quality counts for the project's three CSV files."""

import csv
import sys
from pathlib import Path


FILES = ("customers_raw.csv", "customers_clean.csv", "customers_features.csv")


def summarize(path):
    """Count blanks only in records with the expected number of fields."""
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, strict=True)
        header = next(reader, [])
        if not header or any(not name.strip() for name in header):
            raise ValueError("missing header or blank column name")

        columns = len(header)
        rows = blank_fields = wrong_width = 0
        for row in reader:
            rows += 1
            if len(row) != columns:
                wrong_width += 1
                continue
            blank_fields += sum(not value.strip() for value in row)
    return rows, columns, blank_fields, wrong_width


def main():
    print("file\trows\tcolumns\tblank_fields\twrong_width_rows")
    exit_code = 0
    for filename in FILES:
        try:
            counts = summarize(Path("Data") / filename)
        except (OSError, ValueError, csv.Error):
            print(f"{filename}: could not read a UTF-8 CSV with a valid header",
                  file=sys.stderr)
            exit_code = 1
            continue
        print(filename, *counts, sep="\t")
        if counts[-1]:
            exit_code = 1
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
