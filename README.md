# KOTU Sales Analysis

This is my submission for the KOTU (Kids of Tomorrow United) sales data assignment.

I treated it as a small end-to-end pipeline rather than a one-off analysis. The raw Excel file is cleaned with Python, loaded into PostgreSQL, and then visualised in Power BI:

```
Excel (raw) -> Python/Pandas (clean + analyse) -> PostgreSQL (store + query) -> Power BI (dashboard)
```

I answered all five questions twice, once in Pandas and once in SQL, and compared the results. They matched exactly, and the totals in the Power BI dashboard agree with both.

## The dataset in brief

The `KOTU` sheet has 1,284 rows and 9 columns. It covers 479 SKUs across 18 categories and 3 branches. Altogether that's 94,209 units sold and ₹45,211,225.22 in revenue, which works out to an average of ₹479.90 per unit.

Each row is one SKU's sales in one branch. I checked this early on (no SKU appears twice in the same branch), and it matters for the analysis: any per-SKU total has to add up that SKU's rows across the branches.

## Answers

### 1. Top 10 SKUs by quantity sold (all branches combined)

| Rank | SKU | Item | Quantity |
|---|---|---|---|
| 1 | SOCKS-CTN-4M | SOCKS CTN/LYC (U) - UNISEX 4M | 3,981 |
| 2 | SOCKS-CTN-5L | SOCKS CTN/LYC (U) - UNISEX 5L | 3,931 |
| 3 | SOCKS-CTN-6XL | SOCKS CTN/LYC (U) - UNISEX 6XL | 3,128 |
| 4 | SOCKS-CTN-3S | SOCKS CTN/LYC (U) - UNISEX 3S | 2,701 |
| 5 | S-TP-26X37 | Track Pant (U)-26X37 | 2,620 |
| 6 | S-TP-22X29 | Track Pant (U)-22X29 | 2,515 |
| 7 | S-TP-28X40 | Track Pant (U)- 28X40 | 2,223 |
| 8 | S-TP-24X33 | Track Pant (U)-24X33 | 2,200 |
| 9 | SOCKS-CTN-7XXL | SOCKS CTN/LYC (U) - UNISEX 7XXL | 2,160 |
| 10 | S-TP-20X25 | Track Pant (U)-20X25 | 1,734 |

I checked for a tie at 10th place. The 11th SKU (SOCKS-CTN-2XS) sold 1,724 units, so it just misses out.

### 2. Total revenue for Noida, Gurgaon and Faridabad

| Branch | Revenue | Share of total |
|---|---|---|
| Faridabad | ₹19,591,496.11 | 43.3% |
| Noida | ₹14,350,518.68 | 31.7% |
| Gurgaon | ₹11,269,210.43 | 24.9% |
| Total | ₹45,211,225.22 | |

### 3. Best-selling colour in each category (excluding N/A)

I took "best-selling" to mean the highest quantity sold.

| Category | Best colour | Quantity | Next best |
|---|---|---|---|
| House T-Shirt F/S | Yellow | 1,481 | Red, 1,366 |
| House T-Shirt H/S | Green | 993 | Blue, 992 |
| Sweatshirt | Red | 1,954 | Yellow, 1,786 |

Only three categories have colours at all. For half-sleeve house T-shirts, Green beats Blue by a single unit, so I'd treat those two as tied rather than calling Green a clear winner.

### 4. Top 3 items in each branch (by quantity)

| Branch | 1st | 2nd | 3rd |
|---|---|---|---|
| Faridabad | SOCKS-CTN-5L (2,378) | SOCKS-CTN-4M (2,288) | SOCKS-CTN-6XL (1,688) |
| Gurgaon | SOCKS-CTN-4M (884) | SOCKS-CTN-5L (775) | SOCKS-CTN-3S (730) |
| Noida | SOCKS-CTN-6XL (899) | SOCKS-CTN-4M (809) | SOCKS-CTN-5L (778) |

There were no ties between 3rd and 4th place in any branch.

### 5. Average Selling Price (ASP) per SKU

I calculated ASP as total sales divided by total quantity for each SKU, across all branches. I deliberately didn't average the per-branch prices, because that would give a branch that sold one unit the same weight as a branch that sold a hundred.

The full list of 479 SKUs is in `output/q5_asp_per_sku.csv`. ASP ranges from ₹106.57 to ₹2,752.86, with a median of ₹584.87. The most expensive items are the Adidas shoes.

## What stood out

Socks dominate on volume. They hold every top-3 spot in every branch, and half of the overall top 10. The rest of the top 10 is summer track pants. That makes sense for a school uniform supplier, since parents tend to buy socks in multiples.

The sock sizes that sell best aren't the same everywhere. Noida's top seller is the 6XL, while Gurgaon's top three includes the smaller 3S. I'd guess the branches serve schools with different age groups, but I haven't verified that.

Faridabad is clearly the biggest branch, with about 43% of revenue.

The four house colours sell in fairly similar numbers within each category. My reading is that demand follows how many students are in each house, not which colour people prefer.

There may also be a price difference between branches. Faridabad's socks work out to roughly ₹82 a pair, but no SKU has a blended ASP below ₹106.57, so the other branches seem to sell socks for more. I'd want to check this with the business before drawing conclusions.

[TODO: top and bottom category by sales, from the Sales by Category chart with no filters applied.]

## Data cleaning

I never edit the original Excel file. `python/05_clean_data.py` reads it, applies the fixes below and writes a cleaned copy to `data/processed/kotu_sales_clean.csv`. Before changing anything, I ran a few scripts (`01` to `04`) to understand the data, so every fix is based on something I actually found.

**Column names.** The source mixed styles (`Sku`, `Item Name`, `Category_name`). I renamed everything to lowercase with underscores so the names are easy to use in SQL and Power BI.

**Hidden spaces.** This was the most important one. Most text values had spaces at the start or end that you can't see when printed: 1,229 item names, 1,193 category names, and every single branch name. Left as they were, a filter like `branch_name = 'Noida'` would quietly return nothing. I stripped them.

**Unit.** `Pcs` (739 rows) and `pcs` (545 rows) meant the same thing, so I standardised them to `Pcs`.

**Gurugram vs Gurgaon.** The data says Gurugram but the assignment says Gurgaon. They're the same city, so I renamed it to match the assignment.

**Blank colours.** 849 rows have no colour. When I broke this down by category, the blanks were in 15 categories where every row is blank, while the 3 coloured categories (house T-shirts and sweatshirts) had no blanks at all. So these aren't missing values. Colour just doesn't apply to belts, ties, trousers and so on. I filled them with `N/A`.

**IDs stored as numbers.** `Category_id` is a 19-digit number, and some SKUs are numeric barcodes. I store both as text because they're identifiers, and treating them as numbers risks losing digits (Excel, for example, would show them in scientific notation).

**One ₹0 sale.** SKU S-TS-FS-B-XL has one unit sold for ₹0 in Gurgaon. It could be a free item or an entry error, and I can't tell which from the data. I kept it, since removing it would understate the quantity, and I'd flag it for someone at KOTU to confirm. Its effect is small: that SKU's ASP is ₹436.98 instead of ₹445.38.

**Things I left alone.** One item name has an extra space in the middle (`Track Pant (U)- 28X40`). It doesn't affect anything because I group by SKU, so I didn't touch it. There were no duplicate rows and no missing values in the key columns.

The cleaning script also checks its own work. It stops with an error if the row count, total quantity or total sales change, or if any unexpected branch or unit value is left over.

## How I built it

**Python and Pandas** for exploring, cleaning and the first version of the analysis (`python/06_analysis.py`).

**PostgreSQL** for the second version. I wrote the table definition myself instead of letting a tool guess the types. Quantities are integers, money is `NUMERIC(12,2)` so it's stored exactly, nothing can be empty, and the primary key is `(sku, branch_name)`, so the database enforces the one-row-per-SKU-per-branch rule. The question queries use `GROUP BY`, CTEs and `RANK()` window functions for the "top N in each group" questions. I chose `RANK()` over `ROW_NUMBER()` so that any ties would show up instead of being silently dropped.

**Power BI** for the dashboard. It connects to the PostgreSQL table and uses four measures (Total Sales, Total Quantity, SKU Count, ASP). It shows sales by branch, sales by category and the top 10 items by quantity, with a branch filter that updates every visual.

To check the work, I compared the results across tools:

| | Pandas | PostgreSQL | Power BI |
|---|---|---|---|
| Rows | 1,284 | 1,284 | 1,284 |
| Unique SKUs | 479 | 479 | 479 |
| Total quantity | 94,209 | 94,209 | 94,209 |
| Total sales | ₹45,211,225.22 | ₹45,211,225.22 | ₹45.21M |

All five question results matched exactly between Pandas and SQL.

## Assumptions

- "Best-selling" in Q3 and Q4 means highest quantity, not revenue.
- "Items" in Q4 means SKUs. Each SKU has exactly one item name, which I checked.
- "N/A" in Q3 refers to the blank colour values in the source.

## Project layout

```
KOTU_Sales_Analysis/
├── data/
│   ├── KOTU_Sales_Data.xlsx           original file, unchanged
│   └── processed/
│       └── kotu_sales_clean.csv       cleaned data
├── python/
│   ├── 01_read_data.py                exploration
│   ├── 02_inspect_data.py             exploration
│   ├── 03_understand_data.py          exploration
│   ├── 04_data_quality_checks.py      exploration
│   ├── 05_clean_data.py               cleaning
│   └── 06_analysis.py                 Q1-Q5 in Pandas
├── sql/
│   ├── 01_create_table.sql            table definition
│   ├── 02_validate_load.sql           checks the load
│   └── 03 to 07                       Q1-Q5 in SQL
├── output/                            result files
├── powerbi/
│   ├── KOTU_Sales_Dashboard.pbix
│   └── KOTU_Sales_Dashboard.pdf
├── README.md
└── requirements.txt
```

## Running it yourself

Python (PowerShell, from the project folder):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

python python/05_clean_data.py
python python/06_analysis.py
```

PostgreSQL:

```powershell
psql -U postgres -c "CREATE DATABASE kotu_sales;"
psql -U postgres -d kotu_sales -f sql/01_create_table.sql
psql -U postgres -d kotu_sales -c "\copy sales FROM 'data/processed/kotu_sales_clean.csv' WITH (FORMAT csv, HEADER true)"
psql -U postgres -d kotu_sales -f sql/02_validate_load.sql
```

After that, any of the question files can be run the same way, e.g. `psql -U postgres -d kotu_sales -f sql/03_q1_top10_skus.sql`.

Power BI: open `powerbi/KOTU_Sales_Dashboard.pbix`. The data is saved inside the file, so you don't need the database just to look at it. If you don't have Power BI, there's a PDF export in the same folder.
