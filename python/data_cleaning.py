
import pandas as pd

# Step 1: Load the raw dataset
file_path = "data/dirty_cafe_sales.csv"

df = pd.read_csv(file_path)

# Step 2: Display dataset dimensions
print("\n========== DATASET SHAPE ==========")
print("Rows and Columns:", df.shape)

# Step 3: Display first 10 records
print("\n========== FIRST 10 RECORDS ==========")
print(df.head(10))

# Step 4: Display last 5 records
print("\n========== LAST 5 RECORDS ==========")
print(df.tail())

# Step 5: Check column names
print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

# Step 6: Check data types and non-null counts
print("\n========== DATASET INFORMATION ==========")
df.info()

# Step 7: Check missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Step 8: Check duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print("Duplicate rows:", df.duplicated().sum())

# Step 9: Check statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe(include="all"))

# Step 10: Check unique values in each column
print("\n========== UNIQUE VALUES ==========")

for column in df.columns:
    print(f"\n{column}")
    print(df[column].value_counts(dropna=False).head(15))

# Step 11: Identify invalid text entries
print("\n========== ERROR AND UNKNOWN VALUES ==========")

for column in df.select_dtypes(include="object").columns:
    error_count = df[column].isin(["ERROR", "UNKNOWN"]).sum()
    if error_count > 0:
        print(f"{column}: {error_count}")

print("\nDataset inspection completed!")



# ==========================================
# STEP 2: DETAILED DATA QUALITY INVESTIGATION
# ==========================================

print("\n========== STEP 2: DATA QUALITY INVESTIGATION ==========")

# Create a temporary copy for investigation
# Original dataset remains unchanged
check_df = df.copy()

# Treat ERROR and UNKNOWN as missing for analysis
check_df = check_df.replace(["ERROR", "UNKNOWN"], pd.NA)

# 1. Check numeric columns
numeric_columns = [
    "Quantity",
    "Price Per Unit",
    "Total Spent"
]

print("\n--- NUMERIC COLUMN INVESTIGATION ---")

for column in numeric_columns:

    converted = pd.to_numeric(
        check_df[column],
        errors="coerce"
    )

    invalid_count = (
        check_df[column].notna() & converted.isna()
    ).sum()

    print(f"\nColumn: {column}")
    print("Valid numeric values:", converted.notna().sum())
    print("Invalid numeric values:", invalid_count)
    print("Minimum:", converted.min())
    print("Maximum:", converted.max())

# 2. Check transaction date validity
print("\n--- DATE INVESTIGATION ---")

dates = pd.to_datetime(
    check_df["Transaction Date"],
    errors="coerce"
)

print("Valid dates:", dates.notna().sum())
print("Invalid or missing dates:", dates.isna().sum())

print("Earliest date:", dates.min())
print("Latest date:", dates.max())

# 3. Check item categories
print("\n--- ITEM CATEGORY INVESTIGATION ---")

print(check_df["Item"].value_counts(dropna=False))

# 4. Check payment methods
print("\n--- PAYMENT METHOD INVESTIGATION ---")

print(check_df["Payment Method"].value_counts(dropna=False))

# 5. Check location categories
print("\n--- LOCATION INVESTIGATION ---")

print(check_df["Location"].value_counts(dropna=False))

# 6. Validate Total Spent calculation
print("\n--- TOTAL SPENT VALIDATION ---")

quantity = pd.to_numeric(
    check_df["Quantity"],
    errors="coerce"
)

price = pd.to_numeric(
    check_df["Price Per Unit"],
    errors="coerce"
)

total = pd.to_numeric(
    check_df["Total Spent"],
    errors="coerce"
)

valid_records = quantity.notna() & price.notna() & total.notna()

expected_total = quantity * price

mismatch = (
    valid_records &
    ~expected_total.round(2).eq(total.round(2))
)

print("Records suitable for validation:", valid_records.sum())
print("Total Spent mismatches:", mismatch.sum())

print("\nDetailed investigation completed!")
