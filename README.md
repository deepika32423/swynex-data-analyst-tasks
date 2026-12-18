# swynex-data-analyst-task-01
A Python and Pandas project to clean retail transaction records, handle duplicate IDs, invalid dates, missing prices, and validate data quality.

# Retail Transaction Cleaning — Task 01

## Objective
Clean the supplied fictional retail transaction dataset by inspecting duplicate order IDs, invalid dates, and missing unit prices.

## Files
- `retail-sales-raw.csv` — original input supplied for the task (keep a copy beside this README).
- `retail-sales-clean.csv` — cleaned output.
- `quality-log.csv` — row-level issue and action log.
- `validation-report.txt` — validation cases, observed results, and evidence.
- `clean_transactions.py` — reproducible Python script.

## Environment and setup
Requirements: Python 3.9+ and pandas.

Install pandas:
```bash
python -m pip install pandas
```

Place `retail-sales-raw.csv` in the same folder as `clean_transactions.py`, then run:
```bash
python clean_transactions.py
```

The script writes `retail-sales-clean.csv`, `quality-log.csv`, and `validation-report.txt` into the same folder.

## Cleaning decisions and assumptions
1. **Duplicate order IDs:** repeated rows were exact duplicate records. The first occurrence of each `order_id` was retained; later repeated rows were removed.
2. **Invalid dates:** values that cannot be parsed as dates were replaced with blank cells. Their original values and actions are recorded in the quality log. No dates were guessed.
3. **Missing unit prices:** missing `unit_price` values were left blank and logged. No price was estimated because the supplied file does not provide a reliable replacement.
4. Other columns and values were not changed.

## Original-to-output workflow
`retail-sales-raw.csv` → inspect quality issues → remove repeated order IDs → blank invalid dates → preserve and log missing prices → validate → `retail-sales-clean.csv` + `quality-log.csv` + `validation-report.txt`.

## Limitations
The cleaned file still contains blank dates and missing unit prices where the source data did not support a defensible correction. These are transparently flagged rather than fabricated. A business owner would need to provide authoritative values to complete those records.
