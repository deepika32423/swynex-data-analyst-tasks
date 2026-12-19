import pandas as pd
from pathlib import Path

INPUT = Path("retail-sales-raw.csv")
OUTPUT = Path("retail-sales-clean.csv")
QUALITY_LOG = Path("quality-log.csv")
VALIDATION = Path("validation-report.txt")

raw = pd.read_csv(INPUT)
clean = raw.drop_duplicates(subset=["order_id"], keep="first").copy()

logs = []
duplicate_mask = raw.duplicated(subset=["order_id"], keep="first")
for idx, row in raw.loc[duplicate_mask].iterrows():
    logs.append({
        "source_row_number": int(idx + 2),
        "order_id": row["order_id"],
        "issue_type": "duplicate_order_id",
        "original_value": str(row["order_id"]),
        "action_taken": "Removed repeated row; retained first occurrence.",
        "status": "resolved",
    })

parsed_dates = pd.to_datetime(clean["date"], errors="coerce")
invalid_mask = parsed_dates.isna()
for idx, row in clean.loc[invalid_mask].iterrows():
    original = row["date"]
    source_idx = raw.index[raw["order_id"].eq(row["order_id"])][0]
    logs.append({
        "source_row_number": int(source_idx + 2),
        "order_id": row["order_id"],
        "issue_type": "invalid_date",
        "original_value": str(original),
        "action_taken": "Set date to blank; no valid date can be inferred.",
        "status": "unresolved_value_flagged",
    })
clean.loc[invalid_mask, "date"] = ""

for _, row in clean.loc[clean["unit_price"].isna()].iterrows():
    source_idx = raw.index[raw["order_id"].eq(row["order_id"])][0]
    logs.append({
        "source_row_number": int(source_idx + 2),
        "order_id": row["order_id"],
        "issue_type": "missing_unit_price",
        "original_value": "",
        "action_taken": "Left unit_price blank; no reliable value available.",
        "status": "unresolved_value_flagged",
    })

clean.to_csv(OUTPUT, index=False)
quality = pd.DataFrame(logs)
quality.to_csv(QUALITY_LOG, index=False)

unique_ok = clean["order_id"].is_unique
valid_dates_ok = pd.to_datetime(
    clean.loc[clean["date"].ne(""), "date"], errors="coerce"
).notna().all()
missing_prices = int(clean["unit_price"].isna().sum())
logged_missing = int((quality["issue_type"] == "missing_unit_price").sum())
missing_logged_ok = missing_prices == logged_missing
row_count_ok = len(clean) == raw["order_id"].nunique()

report = f"""VALIDATION REPORT — RETAIL TRANSACTION CLEANING
Input rows: {len(raw)}
Output rows: {len(clean)}
Repeated order ID rows removed: {int(duplicate_mask.sum())}

1. Unique order IDs: expected all unique; observed {clean['order_id'].nunique()} unique IDs.
Evidence: {unique_ok}. Status: {"PASS" if unique_ok else "FAIL"}

2. Populated dates parse: expected all nonblank dates valid; observed {int(clean['date'].eq('').sum())} blank dates.
Evidence: {valid_dates_ok}. Status: {"PASS" if valid_dates_ok else "FAIL"}

3. Missing prices traceable: expected every missing price to be logged; observed {missing_prices} missing and {logged_missing} log entries.
Evidence: {missing_logged_ok}. Status: {"PASS" if missing_logged_ok else "FAIL"}

4. Row reconciliation: expected output rows equal distinct source order IDs; observed {len(clean)} output rows and {raw['order_id'].nunique()} distinct source IDs.
Evidence: {row_count_ok}. Status: {"PASS" if row_count_ok else "FAIL"}

Limitations: invalid dates and missing prices are not guessed; they remain blank and are documented in the quality log.
"""
VALIDATION.write_text(report, encoding="utf-8")
print("Cleaning complete.")
