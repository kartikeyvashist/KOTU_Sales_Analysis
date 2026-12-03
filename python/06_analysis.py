import pandas as pd
from pathlib import Path

# File locations
project_dir = Path(__file__).resolve().parent.parent
clean_path = project_dir / "data" / "processed" / "kotu_sales_clean.csv"
output_dir = project_dir / "output"

# Read the cleaned data (keep category_id as text)
df = pd.read_csv(clean_path, dtype={"category_id": str})

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# ---------------------------------------------------------------
# Q1. Top 10 SKUs by total quantity sold across all branches
# ---------------------------------------------------------------
sku_quantity = (
    df.groupby(["sku", "item_name", "category_name"], as_index=False)["quantity_sold"]
      .sum()
      .sort_values("quantity_sold", ascending=False)
      .reset_index(drop=True)
)
top10_skus = sku_quantity.head(10)

print("Q1. Top 10 SKUs by quantity sold:")
print(top10_skus)

# Tie check: does the 11th SKU have the same quantity as the 10th?
print("\nTie check (10th and 11th place):")
print(sku_quantity.iloc[9:11])

# ---------------------------------------------------------------
# Q2. Total sales revenue for Noida, Gurgaon and Faridabad
# ---------------------------------------------------------------
branch_sales = (
    df.groupby("branch_name", as_index=False)["total_sales_amount"]
      .sum()
      .sort_values("total_sales_amount", ascending=False)
)
branch_sales["total_sales_amount"] = branch_sales["total_sales_amount"].round(2)

print("\nQ2. Total sales by branch:")
print(branch_sales)

# Validation: branch totals must add up to the overall total
overall_total = round(df["total_sales_amount"].sum(), 2)
branch_total = round(branch_sales["total_sales_amount"].sum(), 2)
print("\nOverall total:", overall_total)
print("Sum of branches:", branch_total)
assert abs(overall_total - branch_total) < 0.01, "Branch totals do not add up!"

# Save results
top10_skus.to_csv(output_dir / "q1_top10_skus_by_quantity.csv", index=False)
branch_sales.to_csv(output_dir / "q2_sales_by_branch.csv", index=False)
print("\nResults saved to the output folder.")

# ---------------------------------------------------------------
# Q3. Best-selling colour in each category (excluding N/A)
# ---------------------------------------------------------------
colour_qty = (
    df[df["color"] != "N/A"]
      .groupby(["category_name", "color"], as_index=False)["quantity_sold"]
      .sum()
      .sort_values(["category_name", "quantity_sold"], ascending=[True, False])
)

print("\nQ3 check: quantity by category and colour:")
print(colour_qty)

best_colour = colour_qty.groupby("category_name").head(1)

print("\nQ3. Best-selling colour per category:")
print(best_colour)

# ---------------------------------------------------------------
# Q4. Top 3 selling items in each branch (by quantity)
# ---------------------------------------------------------------
branch_items = (
    df.groupby(["branch_name", "sku", "item_name"], as_index=False)["quantity_sold"]
      .sum()
      .sort_values(["branch_name", "quantity_sold"], ascending=[True, False])
)

print("\nQ4 tie check: top 4 items per branch:")
print(branch_items.groupby("branch_name").head(4))

top3_per_branch = branch_items.groupby("branch_name").head(3)

print("\nQ4. Top 3 items per branch:")
print(top3_per_branch)

# ---------------------------------------------------------------
# Q5. Average Selling Price (ASP) per SKU = Total Sales / Total Quantity
# ---------------------------------------------------------------
sku_asp = (
    df.groupby(["sku", "item_name", "category_name"], as_index=False)[["total_sales_amount", "quantity_sold"]]
      .sum()
)
sku_asp["asp"] = (sku_asp["total_sales_amount"] / sku_asp["quantity_sold"]).round(2)
sku_asp = sku_asp.sort_values("sku").reset_index(drop=True)

print("\nQ5. ASP per SKU (first 10 of", len(sku_asp), "):")
print(sku_asp.head(10))

print("\nQ5 check: the SKU with the zero-sales row:")
print(sku_asp[sku_asp["sku"] == "S-TS-FS-B-XL"])

print("\nQ5 check: ASP summary:")
print(sku_asp["asp"].describe())

# Save results
best_colour.to_csv(output_dir / "q3_best_colour_per_category.csv", index=False)
top3_per_branch.to_csv(output_dir / "q4_top3_items_per_branch.csv", index=False)
sku_asp.to_csv(output_dir / "q5_asp_per_sku.csv", index=False)
print("\nQ3-Q5 results saved to the output folder.")