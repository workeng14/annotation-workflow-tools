# annotation-workflow-tools

**Built by Manar Ali**

I built these small tools to speed up annotation and dataset preparation work. When you're cleaning exports, checking labels, or splitting data for training, it's easy to waste time in spreadsheets or one-off scripts. This is a set of minimal helpers I actually use — remove duplicates, clean text, validate labels, split train/test, convert CSV/JSON, and quick stats. Nothing fancy; just short scripts that do one thing.

This is a portfolio-friendly sample toolkit: it shows how I structure a small Python utilities project and keep things simple and readable.

## What's in here

- **remove_duplicates** — drop duplicate rows (by full row or by chosen columns)
- **clean_text** — strip/collapse whitespace, optional lowercase
- **validate_labels** — check labels against an allowed set, optionally export invalid rows
- **split_train_test** — reproducible train/test split by ratio
- **convert_format** — CSV ↔ JSON (list of dicts)
- **stats** — row count, columns, label distribution

All scripts are in `src/utils/`, use the standard library only (no pip install needed beyond Python 3.8+), and are run as modules.

## Quick start

From the project root:

```bash
# see row count and label distribution
python -m src.utils.stats data/sample.csv --label-column label

# remove duplicates
python -m src.utils.remove_duplicates data/sample.csv -o data/deduped.csv

# split 80/20
python -m src.utils.split_train_test data/sample.csv --train data/train.csv --test data/test.csv
```

More examples: see [examples/cli_examples.md](examples/cli_examples.md).

## Layout

```
annotation-workflow-tools/
  src/utils/          # scripts (remove_duplicates, clean_text, validate_labels, etc.)
  data/               # sample.csv to try things on
  examples/           # CLI usage examples
  requirements.txt    # (stdlib only; file kept for consistency)
  README.md
```

## Requirements

Python 3.8+. No external packages — everything uses `csv`, `json`, `argparse`, `hashlib`, `re`, `random`.
