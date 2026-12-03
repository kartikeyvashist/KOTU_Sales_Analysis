import pandas as pd
from pathlib import Path


project_dir = Path(__file__).resolve().parent.parent
file_path = project_dir / "data" / "KOTU_Sales_Data.xlsx"
df = pd.read_excel(file_path, sheet_name="KOTU")


pd.set_option("display.max_columns",None)
pd.set_option("Display.width",200)

print("Shape (rows, Columns):", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nColumn info:")
df.info()

print("\nFirst 5 rows:")
print(df.head())
