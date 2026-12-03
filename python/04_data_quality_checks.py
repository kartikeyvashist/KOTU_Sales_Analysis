import pandas as pd
from pathlib import Path

# Locate and read the Excel file
project_dir = Path(__file__).resolve().parent.parent
file_path = project_dir / "data" / "KOTU_Sales_Data.xlsx"
df = pd.read_excel(file_path, sheet_name="KOTU")

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# Exact duplicate rows (every column identical)
print("Exact duplicate rows:", df.duplicated().sum())

# Text values with extra spaces at the start or end
text_columns = ["Sku", "Item Name", "Color", "Unit", "Category_name", "Branch Name"]
print("\nValues with leading/trailing spaces:")
for col in text_columns:
    values = df[col].dropna()
    count = (values != values.str.strip()).sum()
    print(f"  {col}: {count}")

# Rows where sales amount is zero
zero_sales = df[df["Total Sales Amount"] == 0]
print("\nRows with Total Sales Amount = 0:", len(zero_sales))
print(zero_sales)

# Does each SKU always have the same item name and category?
print("\nMax item names per SKU:", df.groupby("Sku")["Item Name"].nunique().max())
print("Max categories per SKU:", df.groupby("Sku")["Category_name"].nunique().max())

# The 5 rows with the highest quantity sold
print("\nTop 5 rows by Quantity Sold:")
print(df.nlargest(5, "Quantity Sold"))

print("\nRows per category and colour:")
print(pd.crosstab(df["Category_name"], df["Color"].fillna("Blank")))