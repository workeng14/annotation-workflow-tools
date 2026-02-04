"""
Check that labels in a dataset are from an allowed set.
Prints invalid rows and optional report file.
"""
import argparse
import csv


def validate_labels(input_path, label_column, allowed_labels, output_report=None):
    allowed = set(allowed_labels)
    invalid = []
    with open(input_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        for i, row in enumerate(reader, start=2):  # 2 = after header
            val = row.get(label_column, "").strip()
            if val and val not in allowed:
                invalid.append((i, val, row))
    if output_report and invalid:
        with open(output_report, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            for _, _, row in invalid:
                w.writerow(row)
    return invalid


def main():
    p = argparse.ArgumentParser(description="Validate label column against allowed set")
    p.add_argument("input", help="Input CSV")
    p.add_argument("--label-column", default="label", help="Column name for labels")
    p.add_argument("--allowed", nargs="+", required=True, help="Allowed label values")
    p.add_argument("--report", help="Write invalid rows to this CSV")
    args = p.parse_args()
    invalid = validate_labels(args.input, args.label_column, args.allowed, args.report)
    if not invalid:
        print("All labels valid.")
        return
    print(f"Found {len(invalid)} invalid label(s):")
    for line_no, val, _ in invalid[:20]:
        print(f"  Line {line_no}: '{val}'")
    if len(invalid) > 20:
        print(f"  ... and {len(invalid) - 20} more")
    if args.report:
        print(f"Invalid rows written to {args.report}")


if __name__ == "__main__":
    main()
