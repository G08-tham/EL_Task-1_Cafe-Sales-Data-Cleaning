# Cafe Sales Data Cleaning and Preprocessing

## 1. Project Overview

This project focuses on cleaning and preprocessing a real-world cafe sales dataset using Python and Pandas. The dataset contains 10,000 transaction records with missing values, invalid entries, inconsistent data types, and incomplete information.

The objective is to improve data quality, handle missing values, validate numerical consistency, and prepare a cleaned dataset for further analysis.

## 2. Dataset Information

- **Dataset:** Cafe Sales – Dirty Data for Cleaning Training
- **Original records:** 10,000
- **Original columns:** 8
- **Tools:** Python, Pandas, VS Code
- **Input file:** `data/dirty_cafe_sales.csv`
- **Output file:** `data/cleaned_cafe_sales.csv`

### Dataset Columns

- Transaction ID
- Item
- Quantity
- Price Per Unit
- Total Spent
- Payment Method
- Location
- Transaction Date

## 3. Project Structure

```text
Task-1_data cleaning/
├── data/
│   ├── dirty_cafe_sales.csv
│   └── cleaned_cafe_sales.csv
├── python/
│   ├── data_cleaning.py
│   └── data_cleaning_process.py
├── screenshots/
│   ├── 01_data_inspection.png
│   ├── 02_missing_value_treatment.png
│   ├── 03_data_validation.png
│   └── 04_export_and_summary.png
└── README.md
```

## 4. Data Cleaning Process

### Step 1: Dataset Inspection
- Loaded the original CSV using Pandas.
- Examined the dataset shape, column names, and data types.
- Identified missing values and duplicate records.
- Inspected invalid entries such as `ERROR` and `UNKNOWN`.

### Step 2: Column Standardization
- Converted column names to lowercase.
- Replaced spaces with underscores for consistent naming.

### Step 3: Invalid Value Handling
- Replaced `ERROR` and `UNKNOWN` placeholders with missing values.

### Step 4: Data Type Conversion
- Converted quantity, price per unit, and total spent into numeric formats.
- Converted transaction dates into datetime format.

### Step 5: Missing Value Treatment
- Recovered missing numerical values wherever possible using related transaction fields.
- Replaced missing categorical values with `Not Recorded`.
- Retained unrecoverable numerical values and dates as missing.

### Step 6: Data Validation
- Checked duplicate records and transaction IDs.
- Checked numerical ranges and invalid negative or zero values.
- Verified the relationship:

  `Total Spent = Quantity × Price Per Unit`

- Checked date validity and categorical values.

### Step 7: Export
- Saved the cleaned dataset as `data/cleaned_cafe_sales.csv`.
- Reopened the exported CSV to verify its shape and columns.

## 5. Cleaning Results

| Metric | Result |
|---|---:|
| Original records | 10,000 |
| Final records | 10,000 |
| Original columns | 8 |
| Final columns | 8 |
| Duplicate rows | 0 |
| Duplicate transaction IDs | 0 |
| Calculation mismatches | 0 |
| Quantity values recovered | 441 |
| Price values recovered | 495 |
| Total spent values recovered | 462 |

### Remaining Missing Values

| Column | Missing values |
|---|---:|
| Quantity | 38 |
| Price Per Unit | 38 |
| Total Spent | 40 |
| Transaction Date | 460 |

Missing values that could not be reliably recovered were retained rather than replaced with invented information.

## 6. Validation Results

- Quantity values were within the observed range of 1–5.
- Price per unit values were within the observed range of 1–5.
- No negative or zero numerical values were found.
- No duplicate records or transaction IDs were found.
- No mismatches were found in the Total Spent calculation among the 9,942 records checked.

## 7. How to Run the Project

### Requirements

- Python 3
- Pandas

Install Pandas:

```bash
pip install pandas
```

Run the initial inspection:

```bash
py python/data_cleaning.py
```

Run the complete cleaning process:

```bash
py python/data_cleaning_process.py
```

The cleaned dataset will be generated at:

```text
data/cleaned_cafe_sales.csv
```

## 8. Project Outcome

The project demonstrates practical data-cleaning skills, including data inspection, missing-value treatment, data type conversion, validation, and CSV export using Python and Pandas.

## 9. Author

**Gowtham R**

B.Tech – Computer Science Engineering (Data Science)

GitHub: https://github.com/G08-tham