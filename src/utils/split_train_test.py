"""
Split a CSV into train and test (or dev) by ratio.
Uses a seed so the split is reproducible.
"""
import argparse
import csv
import random


def split_train_test(input_path, train_path, test_path, test_ratio=0.2, seed=42):
    with open(input_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        rows = list(reader)
    random.seed(seed)
    random.shuffle(rows)
    n = len(rows)
    n_test = max(1, int(n * test_ratio))
    n_train = n - n_test
    train_rows = rows[:n_train]
    test_rows = rows[n_train:]
    with open(train_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(train_rows)
    with open(test_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(test_rows)
    return n_train, n_test


def main():
    p = argparse.ArgumentParser(description="Split CSV into train/test")
    p.add_argument("input", help="Input CSV")
    p.add_argument("--train", default="train.csv", help="Output train CSV")
    p.add_argument("--test", default="test.csv", help="Output test CSV")
    p.add_argument("--test-ratio", type=float, default=0.2, help="Fraction for test (default 0.2)")
    p.add_argument("--seed", type=int, default=42, help="Random seed")
    args = p.parse_args()
    n_train, n_test = split_train_test(
        args.input, args.train, args.test, args.test_ratio, args.seed
    )
    print(f"Train: {n_train} rows -> {args.train}")
    print(f"Test:  {n_test} rows -> {args.test}")


if __name__ == "__main__":
    main()
