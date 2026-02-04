"""
Remove duplicate rows from a dataset.
Handy when you merge exports or re-annotate and get doubles.
"""
import argparse
import csv
import hashlib


def content_hash(row):
    """One row -> stable string so we can dedupe."""
    return hashlib.md5(str(sorted(row.items())).encode()).hexdigest()


def remove_duplicates(input_path, output_path, key_columns=None):
    seen = set()
    kept = []
    with open(input_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        for row in reader:
            # if key_columns given, only use those for dup check; else full row
            if key_columns:
                sub = {k: row[k] for k in key_columns if k in row}
                h = content_hash(sub)
            else:
                h = content_hash(row)
            if h in seen:
                continue
            seen.add(h)
            kept.append(row)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(kept)
    return len(kept), len(seen)


def main():
    p = argparse.ArgumentParser(description="Remove duplicate rows from CSV")
    p.add_argument("input", help="Input CSV path")
    p.add_argument("-o", "--output", required=True, help="Output CSV path")
    p.add_argument("--key", nargs="+", help="Columns to use for dup check (default: full row)")
    args = p.parse_args()
    n_kept, n_unique = remove_duplicates(args.input, args.output, args.key)
    print(f"Kept {n_kept} unique rows, wrote to {args.output}")


if __name__ == "__main__":
    main()
