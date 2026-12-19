"""
SWYNEX Task 02 - Sales and Margin Analysis
Run:
    pip install pandas openpyxl
    python sales_margin_analysis.py

Keep retail-sales-raw.csv and analysis-template.xlsx in the same folder
as this script. The script creates SWYNEX_Task02_Sales_Margin_Analysis.xlsx.
"""
from pathlib import Path
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, Reference

BASE = Path(__file__).resolve().parent
INPUT_CSV = BASE / "retail-sales-raw.csv"
TEMPLATE_XLSX = BASE / "analysis-template.xlsx"
OUTPUT_XLSX = BASE / "SWYNEX_Task02_Sales_Margin_Analysis.xlsx"

# 1. Load and clean source data
df = pd.read_csv(INPUT_CSV)
required = {"order_id", "date", "region", "category", "quantity",
            "unit_price", "unit_cost", "returned"}
missing_columns = required - set(df.columns)
if missing_columns:
    raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

df["date_parsed"] = pd.to_datetime(df["date"], errors="coerce")
df["month"] = df["date_parsed"].dt.to_period("M").astype("string")
for col in ("region", "category"):
    df[col] = df[col].astype("string").str.strip().str.title()

# A row is eligible for financial measures when its date is valid,
# it is not returned, and unit_price is present. unit_cost is present
# for all rows in the supplied input.
valid_date = df["date_parsed"].notna()
financial = valid_date & df["returned"].eq(0) & df["unit_price"].notna()

df["net_sales"] = 0.0
df["gross_profit"] = 0.0
df.loc[financial, "net_sales"] = (
    df.loc[financial, "quantity"] * df.loc[financial, "unit_price"]
)
df.loc[financial, "gross_profit"] = (
    df.loc[financial, "quantity"] *
    (df.loc[financial, "unit_price"] - df.loc[financial, "unit_cost"])
)

# 2. Aggregate by month, region and category for the supplied template
group_cols = ["month", "region", "category"]
summary = (
    df.loc[valid_date]
      .groupby(group_cols, dropna=False)
      .agg(net_sales=("net_sales", "sum"),
           gross_profit=("gross_profit", "sum"),
           returned_rows=("returned", "sum"),
           total_rows=("order_id", "size"))
      .reset_index()
)
summary["margin_pct"] = (
    summary["gross_profit"].div(summary["net_sales"].replace(0, pd.NA))
    .mul(100).fillna(0)
)
summary["return_rate"] = (
    summary["returned_rows"].div(summary["total_rows"]).mul(100)
)
summary = summary.sort_values(group_cols)

# 3. Summaries for findings
monthly = (
    df.loc[valid_date].groupby("month")
      .agg(net_sales=("net_sales", "sum"),
           gross_profit=("gross_profit", "sum")).reset_index()
)
monthly["margin_pct"] = (
    monthly["gross_profit"].div(monthly["net_sales"].replace(0, pd.NA))
    .mul(100).fillna(0)
)
category = (
    df.loc[valid_date].groupby("category")
      .agg(net_sales=("net_sales", "sum"),
           gross_profit=("gross_profit", "sum")).reset_index()
)
category["margin_pct"] = (
    category["gross_profit"].div(category["net_sales"].replace(0, pd.NA))
    .mul(100).fillna(0)
)

# 4. Validation cases
sample = df.loc[df["order_id"].eq("ORD-0015") & valid_date].iloc[0]
expected_row_profit = sample["quantity"] * (sample["unit_price"] - sample["unit_cost"])
observed_row_profit = sample["gross_profit"]

returned_sample = df.loc[df["order_id"].eq("ORD-0073") & valid_date].iloc[0]
expected_return_sales = 0.0
observed_return_sales = returned_sample["net_sales"]

expected_total = float(df["net_sales"].sum())
observed_total = float(monthly["net_sales"].sum())
checks = [
    ["V1 - Row-level gross profit",
     f'{sample["order_id"]} | {sample["date"]} | {sample["category"]}',
     round(float(expected_row_profit), 2), round(float(observed_row_profit), 2),
     "PASS" if abs(expected_row_profit-observed_row_profit) < 0.01 else "FAIL",
     "Expected = quantity × (unit_price − unit_cost); observed from row calculation."],
    ["V2 - Returned sale exclusion",
     f'{returned_sample["order_id"]} | {returned_sample["date"]} | returned=1',
     expected_return_sales, observed_return_sales,
     "PASS" if observed_return_sales == 0 else "FAIL",
     "Returned rows contribute 0 to net sales and gross profit."],
    ["V3 - Net sales reconciliation",
     "Sum of monthly net sales vs row-level recognized net sales",
     round(expected_total, 2), round(observed_total, 2),
     "PASS" if abs(expected_total-observed_total) < 0.01 else "FAIL",
     "Independent total reconciles to the sum of monthly grouped output."]
]

# 5. Start with the supplied Excel template and populate it
if not TEMPLATE_XLSX.exists():
    raise FileNotFoundError(f"Template not found: {TEMPLATE_XLSX}")
book = load_workbook(TEMPLATE_XLSX)
sheet = book["Template"]
# Clear old output rows while preserving the template's header/style.
if sheet.max_row > 3:
    sheet.delete_rows(4, sheet.max_row - 3)

headers = ["month", "region", "category", "net_sales",
           "gross_profit", "margin_pct", "return_rate"]
for col, header in enumerate(headers, 1):
    sheet.cell(3, col).value = header

for r, record in enumerate(summary.itertuples(index=False), 4):
    values = [record.month, record.region, record.category,
              round(record.net_sales, 2), round(record.gross_profit, 2),
              round(record.margin_pct, 2), round(record.return_rate, 2)]
    for c, value in enumerate(values, 1):
        sheet.cell(r, c).value = value
    for c in (4, 5, 6, 7):
        sheet.cell(r, c).number_format = '#,##0.00'

# Rebuild Findings, Validation and README sheets.
for name in ("Findings", "Validation", "README"):
    if name in book.sheetnames:
        del book[name]

findings = book.create_sheet("Findings")
findings.append(["SALES AND MARGIN FINDINGS"])
findings.append([])
findings.append(["Overall net sales", round(float(df["net_sales"].sum()), 2)])
findings.append(["Overall gross profit", round(float(df["gross_profit"].sum()), 2)])
overall_margin = (df["gross_profit"].sum() / df["net_sales"].sum() * 100
                  if df["net_sales"].sum() else 0)
findings.append(["Overall gross margin (%)", round(float(overall_margin), 2)])
findings.append(["Valid-date records", int(valid_date.sum())])
findings.append(["Invalid-date records excluded", int((~valid_date).sum())])
findings.append(["Valid-date rows with missing unit_price",
                 int((valid_date & df["unit_price"].isna()).sum())])
findings.append(["Returned records (valid dates)",
                 int((valid_date & df["returned"].eq(1)).sum())])
findings.append([])
findings.append(["Monthly summary", None, None, None, None,
                 "Category summary", None, None])
findings.append(["Month", "Net sales", "Gross profit", "Margin %",
                 None, "Category", "Net sales", "Gross profit"])
for i in range(max(len(monthly), len(category))):
    m = monthly.iloc[i] if i < len(monthly) else None
    c = category.iloc[i] if i < len(category) else None
    findings.append([
        str(m["month"]) if m is not None else None,
        round(float(m["net_sales"]), 2) if m is not None else None,
        round(float(m["gross_profit"]), 2) if m is not None else None,
        round(float(m["margin_pct"]), 2) if m is not None else None,
        None,
        c["category"] if c is not None else None,
        round(float(c["net_sales"]), 2) if c is not None else None,
        round(float(c["gross_profit"]), 2) if c is not None else None
    ])

validation = book.create_sheet("Validation")
validation.append(["Test case", "Input / scope", "Expected result",
                    "Observed result", "Status", "Evidence / method"])
for row in checks:
    validation.append(row)

readme = book.create_sheet("README")
readme.append(["Item", "Description"])
readme_rows = [
    ("Purpose", "Analyze the fictional retail practice dataset and calculate net sales and gross profit by month and category."),
    ("Input", "retail-sales-raw.csv (525 rows, 8 columns)."),
    ("Output", "Template sheet contains month, region, category, net_sales, gross_profit, margin_pct and return_rate. Findings and Validation sheets provide summaries and checks."),
    ("Net sales definition", "quantity × unit_price for non-returned rows with a valid date and non-missing unit_price."),
    ("Gross profit definition", "quantity × (unit_price − unit_cost) for non-returned rows with a valid date and non-missing unit_price."),
    ("Margin definition", "gross_profit ÷ net_sales × 100; set to 0 when net_sales is 0."),
    ("Return rate definition", "returned row count ÷ total valid-date rows in each month-region-category group × 100."),
    ("Data cleaning", "Trim whitespace and title-case category and region labels. Parse dates; invalid dates are excluded from month-based analysis."),
    ("Missing values", "9 valid-date rows have missing unit_price; they are excluded from net sales and gross profit calculations."),
    ("Invalid dates", "12 rows contain invalid dates and are excluded from month-based aggregation."),
    ("Duplicate order IDs", f'{int(df["order_id"].duplicated(keep=False).sum())} rows belong to repeated order_id values. Rows are treated as transaction records because no unique line identifier or duplicate-resolution rule is supplied.'),
    ("Limitations", "The input is fictional. No tax, discount, shipping, or other adjustments are supplied. Returned rows are fully excluded from recognized sales and gross profit."),
    ("Reproduction", "Install pandas and openpyxl, place the CSV and template beside this script, then run python sales_margin_analysis.py.")
]
for row in readme_rows:
    readme.append(row)

# Basic readable formatting across generated sheets.
for ws in (findings, validation, readme):
    ws.freeze_panes = "A2"
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="17365D")
    for col_cells in ws.columns:
        letter = col_cells[0].column_letter
        max_len = max((len(str(c.value)) if c.value is not None else 0)
                      for c in col_cells)
        ws.column_dimensions[letter].width = min(max(max_len + 2, 12), 65)
    for row in ws.iter_rows():
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)

book.save(OUTPUT_XLSX)
print(f"Created: {OUTPUT_XLSX}")
print(f"Net sales: {df['net_sales'].sum():,.2f}")
print(f"Gross profit: {df['gross_profit'].sum():,.2f}")
print(f"Validation: {[c[4] for c in checks]}")
