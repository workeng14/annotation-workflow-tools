"""
Convert between CSV and JSON (list of dicts).
Useful when a tool expects one format and you have the other.
"""
import argparse
import csv
import json


def csv_to_json(input_path, output_path):
    with open(input_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2, ensure_ascii=False)
    return len(rows)


def json_to_csv(input_path, output_path):
    with open(input_path, "r", encoding="utf-8") as f:
        rows = json.load(f)
    if not rows:
        with open(output_path, "w", encoding="utf-8", newline="") as f:
            f.write("")
        return 0
    fieldnames = list(rows[0].keys())
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    return len(rows)


def main():
    p = argparse.ArgumentParser(description="Convert CSV <-> JSON")
    p.add_argument("input", help="Input file (CSV or JSON)")
    p.add_argument("-o", "--output", required=True, help="Output file")
    p.add_argument("--to-json", action="store_true", help="Convert CSV -> JSON")
    p.add_argument("--to-csv", action="store_true", help="Convert JSON -> CSV")
    args = p.parse_args()
    if args.to_json:
        n = csv_to_json(args.input, args.output)
        print(f"Converted {n} rows to JSON -> {args.output}")
    elif args.to_csv:
        n = json_to_csv(args.input, args.output)
        print(f"Converted {n} rows to CSV -> {args.output}")
    else:
        # guess from extension
        if args.input.lower().endswith(".json"):
            n = json_to_csv(args.input, args.output)
            print(f"Converted {n} rows to CSV -> {args.output}")
        else:
            n = csv_to_json(args.input, args.output)
            print(f"Converted {n} rows to JSON -> {args.output}")


if __name__ == "__main__":
    main()
