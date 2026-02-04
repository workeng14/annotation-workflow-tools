"""
Simple text cleaning for annotation data.
Strips extra whitespace, normalizes line breaks, optional lowercase.
"""
import argparse
import csv
import re


def clean_cell(text, lowercase=False, strip=True, collapse_spaces=True):
    if not isinstance(text, str):
        return text
    if strip:
        text = text.strip()
    if collapse_spaces:
        text = re.sub(r"\s+", " ", text)
    if lowercase:
        text = text.lower()
    return text


def clean_csv(input_path, output_path, text_columns=None, lowercase=False):
    with open(input_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        rows = list(reader)
    # if no columns given, clean every column that looks like text
    if not text_columns:
        text_columns = fieldnames
    for row in rows:
        for col in text_columns:
            if col in row and row[col]:
                row[col] = clean_cell(row[col], lowercase=lowercase)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    return len(rows)


def main():
    p = argparse.ArgumentParser(description="Clean text in CSV columns")
    p.add_argument("input", help="Input CSV")
    p.add_argument("-o", "--output", required=True, help="Output CSV")
    p.add_argument("-c", "--columns", nargs="+", help="Columns to clean (default: all)")
    p.add_argument("--lower", action="store_true", help="Lowercase text")
    args = p.parse_args()
    n = clean_csv(args.input, args.output, args.columns, args.lower)
    print(f"Cleaned {n} rows -> {args.output}")


if __name__ == "__main__":
    main()
