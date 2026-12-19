# SWYNEX Task 02 – Sales and Margin Analysis

## Project objective
Analyze the supplied fictional retail-sales practice dataset and calculate net sales and gross profit by month and category. The workbook also includes region-level detail because the supplied Excel template requests a `region` field.

## Files
- `retail-sales-raw.csv` – supplied practice input.
- `analysis-template.xlsx` – supplied Excel template.
- `sales_margin_analysis.py` – reproducible Python analysis script.
- `SWYNEX_Task02_Sales_Margin_Analysis.xlsx` – generated analysis workbook.

## Key results
- Net sales: **734,120.00**
- Gross profit: **257,901.32**
- Gross margin: **35.13%**
- Valid-date records: **513**
- Invalid-date records excluded: **12**
- Valid-date rows with missing unit price: **9**
- Returned records with valid dates: **40**

## Calculation rules
- Net sales = quantity × unit_price.
- Gross profit = quantity × (unit_price − unit_cost).
- Returned rows (`returned = 1`) contribute zero net sales and gross profit.
- Rows with invalid dates are excluded from month-based analysis.
- Rows with missing `unit_price` are excluded from sales and profit calculations.
- Gross margin = gross profit ÷ net sales × 100.
- Return rate = returned rows ÷ all valid-date rows in the same month-region-category group × 100.

## Data quality and assumptions
The source contains 525 rows and 8 columns. Twelve dates cannot be parsed and are excluded from monthly grouping. Nine valid-date rows have a missing unit price and therefore cannot contribute to sales or gross profit. Repeated `order_id` values are retained as transaction rows because the source does not provide a unique line identifier or a rule for removing duplicates. No taxes, discounts, shipping costs, or other adjustments are invented.

## Validation
The workbook's `Validation` sheet records three checks:
1. Row-level gross profit calculation.
2. Returned transaction exclusion.
3. Reconciliation of monthly net sales to the recognized row-level total.

## Reproduce the workbook
1. Install Python 3.
2. Install dependencies:
   ```bash
   pip install pandas openpyxl
   ```
3. Place `retail-sales-raw.csv`, `analysis-template.xlsx`, and `sales_margin_analysis.py` in the same folder.
4. Run:
   ```bash
   python sales_margin_analysis.py
   ```
5. Open `SWYNEX_Task02_Sales_Margin_Analysis.xlsx`.

## Limitations
This is a simulated practice case, not a real client engagement. Results depend on the supplied input and the assumptions above. The analysis does not infer missing prices or estimate taxes, discounts, or shipping.
