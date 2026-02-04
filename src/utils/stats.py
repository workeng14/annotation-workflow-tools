"""
Quick stats on a CSV: row count, column list, and label distribution.
Nothing fancy — just enough to sanity-check before training.
"""
import argparse
import csv
from collections import Counter


def stats(input_path, label_column="label"):
    with open(input_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or []
        rows = list(reader)
    n = len(rows)
    dist = Counter()
    if rows and label_column in rows[0]:
        for row in rows:
            dist[row.get(label_column, "").strip() or "(empty)"] += 1
    return {
        "rows": n,
        "columns": fieldnames,
        "label_column": label_column,
        "distribution": dict(dist),
    }


def main():
    p = argparse.ArgumentParser(description="Print basic dataset stats")
    p.add_argument("input", help="Input CSV")
    p.add_argument("--label-column", default="label", help="Column to show distribution for")
    args = p.parse_args()
    s = stats(args.input, args.label_column)
    print(f"Rows: {s['rows']}")
    print(f"Columns: {s['columns']}")
    if s["distribution"]:
        print(f"Label distribution ({s['label_column']}):")
        for label, count in sorted(s["distribution"].items(), key=lambda x: -x[1]):
            print(f"  {label}: {count}")


if __name__ == "__main__":
    main()
