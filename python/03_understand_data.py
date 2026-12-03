import pandas as pd
from pathlib import Path

# Locate and read the Excel file
project_dir = Path(__file__).resolve().parent.parent
file_path = project_dir / "data" / "KOTU_Sales_Data.xlsx"
df = pd.read_excel(file_path, sheet_name="KOTU")

# Show all columns and rows of summaries without hiding anything
pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)
pd.set_option("display.width", 200)

# How many different values each column has
print("Unique values per column:")
print(df.nunique())

# Which values appear in the short label columns, and how often
for col in ["Branch Name", "Unit", "Color"]:
    print(f"\nValue counts for {col}:")
    print(df[col].value_counts(dropna=False))

# Number of rows per category
print("\nRows per category:")
print(df["Category_name"].value_counts())

# Summary statistics for the numeric columns
print("\nNumeric summary:")
print(df[["Quantity Sold", "Total Sales Amount"]].describe())

# Grain check: does any SKU appear more than once in the same branch?
repeated = df.duplicated(subset=["Sku", "Branch Name"]).sum()
print("\nRows where the same SKU + Branch appears again:", repeated)