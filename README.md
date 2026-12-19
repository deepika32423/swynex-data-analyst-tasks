# SWYNEX Technologies – Data Analyst Internship

## Internship Projects | Task 01 & Task 02

Welcome to my Data Analyst Internship project repository at **SWYNEX Technologies**.

This repository contains the tasks completed as part of my internship, focusing on practical data analysis, data cleaning, data processing, visualization and business insights using Python and related tools.

---

# Projects Overview

## Task 01 – Retail Transaction Data Cleaning

### Project Description

The first task focuses on cleaning and preparing raw retail transaction data to improve data quality and reliability.

### Objectives

- Load and inspect raw retail transaction data.
- Identify missing and invalid values.
- Handle duplicate transaction records.
- Validate transaction dates.
- Perform data quality checks.
- Generate cleaned output data.
- Maintain a data quality log to document identified issues.

### Tools & Technologies

- Python
- Pandas
- VS Code
- Git and GitHub

### Key Activities

1. Imported the raw retail transaction dataset.
2. Inspected columns, data types and missing values.
3. Identified and handled data quality issues.
4. Applied cleaning and validation rules.
5. Generated a cleaned CSV file.
6. Created a quality log to record data issues.
7. Verified the cleaned dataset using validation checks.

### Deliverables

- Cleaned transaction dataset.
- Data quality log.
- Python source code.
- Project documentation.

---

## Task 02 – Sales and Margin Analysis

### Project Description

The second task focuses on analyzing fictional retail sales data to understand sales performance and profitability.

The main objective is to calculate net sales and gross profit by month and product category.

### Objectives

- Calculate net sales.
- Calculate gross profit.
- Perform monthly sales analysis.
- Perform category-wise profitability analysis.
- Create an Excel analysis workbook.
- Validate calculations using test cases.
- Present findings through reports and visualizations.

### Tools & Technologies

- Python
- Pandas
- Excel
- Matplotlib
- VS Code
- Git and GitHub

### Methodology

**1. Data Loading**

Loaded the retail sales dataset using Pandas.

**2. Data Cleaning**

- Converted dates into datetime format.
- Identified invalid dates.
- Checked missing values.
- Standardized category and region names.
- Examined returned transactions.

**3. Net Sales Calculation**

Net Sales = Quantity × Unit Price

Returned transactions are excluded from recognized sales.

**4. Gross Profit Calculation**

Gross Profit = Quantity × (Unit Price − Unit Cost)

Returned transactions are excluded from recognized gross profit.

**5. Monthly Analysis**

Calculated net sales and gross profit for each month.

**6. Category-wise Analysis**

Analyzed sales and profitability across different product categories.

**7. Validation**

Performed validation checks for:
- Row-level gross profit calculations.
- Returned transaction exclusion.
- Monthly sales reconciliation.

### Key Results

| Metric | Result |
|---|---:|
| Net Sales | 734,120.00 |
| Gross Profit | 257,901.32 |
| Gross Margin | 35.13% |
| Valid-date Records | 513 |
| Invalid-date Records | 12 |

### Deliverables

- Python analysis script.
- Excel analysis workbook.
- Monthly and category-wise analysis.
- Validation evidence.
- Project README and findings.

---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming and analysis |
| Pandas | Data cleaning and manipulation |
| Excel | Data reporting and analysis |
| Matplotlib | Data visualization |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Project management and hosting |

---

# Repository Structure

```text
swynex-data-analyst-internship/
│
├── Task 01/
│   ├── README.md
│   ├── Python source files
│   ├── Raw dataset
│   ├── Cleaned dataset
│   └── Quality log
│
├── Task 02/
│   ├── README.md
│   ├── sales_margin_analysis.py
│   ├── retail-sales-raw.csv
│   ├── analysis-template.xlsx
│   └──
