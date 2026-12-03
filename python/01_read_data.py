import pandas as pd
from pathlib import Path

# Here we have gave project path
project_dir = Path(__file__).resolve().parent.parent

# Now Locate
file_path = project_dir / "data" / "KOTU_Sales_Data.xlsx"

# Now we will read the excel through the provided path
df = pd.read_excel(file_path, sheet_name="KOTU")

print(df.head())