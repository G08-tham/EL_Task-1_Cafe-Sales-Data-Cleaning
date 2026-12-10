
import pandas as pd

# ==========================================
# STEP 1: LOAD ORIGINAL DATASET
# ==========================================

df = pd.read_csv("data/dirty_cafe_sales.csv")

print("Original dataset shape:", df.shape)

# ==========================================
# STEP 2: STANDARDIZE COLUMN NAMES
# ==========================================

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("\nUpdated column names:")
print(df.columns.tolist())

# ==========================================
# STEP 3: HANDLE INVALID PLACEHOLDERS
# ==========================================

df = df.replace(
    ["ERROR", "UNKNOWN"],
    pd.NA
)

print("\nInvalid placeholders handled.")

# ==========================================
# STEP 4: CONVERT NUMERIC COLUMNS
# ==========================================

numeric_columns = [
    "quantity",
    "price_per_unit",
    "total_spent"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

print("\nNumeric columns converted.")

# ==========================================
# STEP 5: CONVERT DATE COLUMN
# ==========================================

df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce"
)

print("\nTransaction dates converted.")

# ==========================================
# STEP 6: CHECK CURRENT MISSING VALUES
# ==========================================

print("\nMissing values after conversion:")

print(df.isnull().sum())

print("\nCurrent dataset information:")
df.info()


# ==========================================
# STEP 5: HANDLE MISSING VALUES
# ==========================================

print("\n========== STEP 5: MISSING VALUE TREATMENT ==========")

# Keep original numerical values for recovery
original_quantity = df["quantity"].copy()
original_price = df["price_per_unit"].copy()
original_total = df["total_spent"].copy()

# 1. Recover missing quantity using total and price
recover_quantity = (
    original_quantity.isna()
    & original_total.notna()
    & original_price.notna()
    & original_price.ne(0)
)

calculated_quantity = (
    original_total / original_price
)

# Quantity must be a positive whole number
valid_quantity = (
    recover_quantity
    & calculated_quantity.gt(0)
    & calculated_quantity.mod(1).eq(0)
)

df.loc[valid_quantity, "quantity"] = (
    calculated_quantity[valid_quantity]
)

print(
    "Quantity values recovered:",
    valid_quantity.sum()
)

# 2. Recover missing price using total and quantity
recover_price = (
    original_price.isna()
    & original_total.notna()
    & original_quantity.notna()
    & original_quantity.ne(0)
)

df.loc[recover_price, "price_per_unit"] = (
    original_total[recover_price]
    / original_quantity[recover_price]
).round(2)

print(
    "Price values recovered:",
    recover_price.sum()
)

# 3. Recover missing total using quantity and price
recover_total = (
    original_total.isna()
    & original_quantity.notna()
    & original_price.notna()
)

df.loc[recover_total, "total_spent"] = (
    original_quantity[recover_total]
    * original_price[recover_total]
).round(2)

print(
    "Total spent values recovered:",
    recover_total.sum()
)

# 4. Fill missing categorical values
categorical_columns = [
    "item",
    "payment_method",
    "location"
]

for column in categorical_columns:
    df[column] = df[column].fillna("Not Recorded")

print("\nCategorical missing values handled.")

# 5. Convert quantity into nullable integer type
df["quantity"] = df["quantity"].astype("Int64")

# 6. Keep missing transaction dates as NaT
print("\nMissing dates retained as NaT.")

# 7. Display remaining missing values
print("\nRemaining missing values:")

print(df.isnull().sum())

# 8. Display updated dataset information
print("\nUpdated dataset information:")

df.info()

print("\nStep 5 completed!")


# ==========================================
# STEP 6: DATA VALIDATION
# ==========================================

print("\n========== STEP 6: DATA VALIDATION ==========")

# 1. Check duplicate complete records
print("\n--- DUPLICATE RECORD CHECK ---")

print("Duplicate rows:", df.duplicated().sum())

# 2. Check duplicate transaction IDs
print("\n--- TRANSACTION ID CHECK ---")

print(
    "Duplicate transaction IDs:",
    df["transaction_id"].duplicated().sum()
)

# 3. Check numerical ranges
print("\n--- NUMERICAL RANGE CHECK ---")

for column in ["quantity", "price_per_unit", "total_spent"]:

    print(f"\n{column}")
    print("Minimum:", df[column].min())
    print("Maximum:", df[column].max())
    print("Negative values:", (df[column] < 0).sum())
    print("Zero values:", (df[column] == 0).sum())

# 4. Check unique quantity and price values
print("\n--- UNIQUE NUMERICAL VALUES ---")

print("Quantity values:")
print(sorted(df["quantity"].dropna().unique().tolist()))

print("\nPrice per unit values:")
print(sorted(df["price_per_unit"].dropna().unique().tolist()))

# 5. Validate Total Spent
print("\n--- TOTAL SPENT VALIDATION ---")

valid = (
    df["quantity"].notna()
    & df["price_per_unit"].notna()
    & df["total_spent"].notna()
)

expected = (
    df["quantity"] * df["price_per_unit"]
).round(2)

actual = df["total_spent"].round(2)

mismatches = valid & (expected != actual)

print("Records checked:", valid.sum())
print("Calculation mismatches:", mismatches.sum())

# 6. Check date validity
print("\n--- DATE VALIDATION ---")

print("Valid dates:", df["transaction_date"].notna().sum())
print("Missing dates:", df["transaction_date"].isna().sum())

print("Earliest date:", df["transaction_date"].min())
print("Latest date:", df["transaction_date"].max())

# 7. Check categorical values
print("\n--- CATEGORY VALIDATION ---")

for column in ["item", "payment_method", "location"]:
    print(f"\n{column}:")
    print(df[column].value_counts(dropna=False))

# 8. Final missing value report
print("\n--- FINAL MISSING VALUE REPORT ---")

print(df.isnull().sum())

# 9. Final dataset shape
print("\n--- FINAL DATASET SHAPE ---")

print(df.shape)

print("\nData validation completed!")


# ==========================================
# STEP 7: EXPORT CLEANED DATASET
# ==========================================

print("\n========== STEP 7: EXPORT CLEANED DATASET ==========")

output_path = "data/cleaned_cafe_sales.csv"

# Save the cleaned dataset
df.to_csv(output_path, index=False, date_format="%Y-%m-%d")

print("Cleaned dataset saved successfully!")
print("File location:", output_path)

# Verify the exported dataset
cleaned_df = pd.read_csv(output_path)

print("\n--- EXPORTED DATASET VERIFICATION ---")
print("Dataset shape:", cleaned_df.shape)
print("Columns:", cleaned_df.columns.tolist())
print("Duplicate rows:", cleaned_df.duplicated().sum())

print("\nExport completed successfully!")


# ==========================================
# STEP 8: CLEANING SUMMARY REPORT
# ==========================================

print("\n========== STEP 8: CLEANING SUMMARY ==========")

print("Original records: 10000")
print("Final records:", len(df))

print("\nCleaning operations performed:")
print("1. Standardized column names.")
print("2. Replaced ERROR and UNKNOWN placeholders with missing values.")
print("3. Converted numerical columns into numeric data types.")
print("4. Converted transaction_date into datetime format.")
print("5. Recovered missing numerical values where possible.")
print("6. Replaced missing categorical values with 'Not Recorded'.")
print("7. Retained unrecoverable dates as missing values.")
print("8. Checked duplicate records and transaction IDs.")
print("9. Validated Total Spent calculations.")
print("10. Exported the cleaned dataset.")

print("\nNumerical values recovered:")
print("Quantity: 441")
print("Price Per Unit: 495")
print("Total Spent: 462")

print("\nRemaining missing values:")
print(df.isnull().sum())

print("\nFinal dataset shape:", df.shape)

print("\nCleaning process completed successfully!")
