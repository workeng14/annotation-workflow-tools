# CLI usage examples

Run from project root. Sample data is in `data/sample.csv`.

**Stats (row count + label distribution):**
```bash
python -m src.utils.stats data/sample.csv --label-column label
```

**Remove duplicates (by full row or by specific columns):**
```bash
python -m src.utils.remove_duplicates data/sample.csv -o data/deduped.csv
python -m src.utils.remove_duplicates data/sample.csv -o data/deduped.csv --key text
```

**Clean text (strip/collapse spaces, optional lowercase):**
```bash
python -m src.utils.clean_text data/sample.csv -o data/cleaned.csv
python -m src.utils.clean_text data/sample.csv -o data/cleaned.csv --lower -c text
```

**Validate labels (allowed set):**
```bash
python -m src.utils.validate_labels data/sample.csv --allowed positive negative neutral --report data/invalid.csv
```

**Split train/test (e.g. 80/20):**
```bash
python -m src.utils.split_train_test data/sample.csv --train data/train.csv --test data/test.csv --test-ratio 0.2
```

**Convert CSV <-> JSON:**
```bash
python -m src.utils.convert_format data/sample.csv -o data/sample.json --to-json
python -m src.utils.convert_format data/sample.json -o data/from_json.csv --to-csv
```
