import pandas as pd
from pathlib import Path

# File locations
project_dir = Path(__file__).resolve().parent.parent
raw_path = project_dir / "data" / "KOTU_Sales_Data.xlsx"
processed_dir = project_dir / "data" / "processed"
clean_path = processed_dir / "kotu_sales_clean.csv"

# Read the raw data
df = pd.read_excel(raw_path, sheet_name="KOTU")

# Record totals BEFORE cleaning, so we can prove nothing was lost
rows_before = len(df)
qty_before = df["Quantity Sold"].sum()
sales_before = df["Total Sales Amount"].sum()

# 1. Rename columns to lowercase names without spaces
df = df.rename(columns={
    "Sku": "sku",
    "Item Name": "item_name",
    "Color": "color",
    "Unit": "unit",
    "Category_id": "category_id",
    "Category_name": "category_name",
    "Quantity Sold": "quantity_sold",
    "Total Sales Amount": "total_sales_amount",
    "Branch Name": "branch_name",
})

# 2. Remove extra spaces from the start and end of text values
text_columns = ["sku", "item_name", "color", "unit", "category_name", "branch_name"]
for col in text_columns:
    df[col] = df[col].str.strip()

# 3. Standardise unit: 'pcs' -> 'Pcs'
df["unit"] = df["unit"].str.capitalize()

# 4. Use the branch name from the assignment
df["branch_name"] = df["branch_name"].replace({"Gurugram": "Gurgaon"})

# 5. Blank colour means colour does not apply to the product
df["color"] = df["color"].fillna("N/A")

# 6. Category ID is a label, not a number
df["category_id"] = df["category_id"].astype(str)

# Validation: stop with an error if anything unexpected happened
assert len(df) == rows_before, "Row count changed!"
assert df["quantity_sold"].sum() == qty_before, "Total quantity changed!"
assert df["total_sales_amount"].sum() == sales_before, "Total sales changed!"
assert set(df["branch_name"]) == {"Noida", "Gurgaon", "Faridabad"}, "Unexpected branch names!"
assert set(df["unit"]) == {"Pcs"}, "Unexpected unit values!"

# Save the cleaned data
processed_dir.mkdir(exist_ok=True)
df.to_csv(clean_path, index=False, encoding="utf-8")

# What we have done
print("All validation checks passed.")
print("Rows:", len(df))
print("Total quantity:", df["quantity_sold"].sum())
print("Total sales:", round(df["total_sales_amount"].sum(), 2))
print("\nBranches:\n", df["branch_name"].value_counts())
print("\nColours:\n", df["color"].value_counts())
print("\nCleaned file saved to:", clean_path)