import pandas as pd
import numpy as np

FILE_PATH = "sales_data.txt"

# STEP 1: Read file safely (non-UTF8 + pipe delimiter)
df = pd.read_csv(
    FILE_PATH,
    delimiter="|",
    encoding="latin-1",
    dtype=str
)

# STEP 2: Track total records
total_records = len(df)

# STEP 3: Drop completely empty rows
df = df.dropna(how="all")

# STEP 4: Clean ProductName (remove commas)
df["ProductName"] = df["ProductName"].str.replace(",", "", regex=False)

# STEP 5: Clean numeric fields
df["Quantity"] = df["Quantity"].str.replace(",", "", regex=False)
df["UnitPrice"] = df["UnitPrice"].str.replace(",", "", regex=False)

df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")

# STEP 6: Apply validation rules
invalid_mask = (
    (~df["TransactionID"].str.startswith("T", na=False)) |
    (df["Quantity"] <= 0) |
    (df["UnitPrice"] <= 0) |
    (df["CustomerID"].isna()) |
    (df["Region"].isna())
)

invalid_records = invalid_mask.sum()

# STEP 7: Keep only valid records
df_clean = df[~invalid_mask]

# STEP 8: Final counts
valid_records = len(df_clean)

# STEP 9: Save clean data
df_clean.to_csv("clean_sales_data.csv", index=False)

# STEP 10: Print required output
print(f"Total records parsed: {total_records}")
print(f"Invalid records removed: {invalid_records}")
print(f"Valid records after cleaning: {valid_records}")
print("\nClean data saved to 'clean_sales_data.csv'")
