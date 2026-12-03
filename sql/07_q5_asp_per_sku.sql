-- Q5. Average Selling Price (ASP) per SKU
-- ASP = Total Sales / Total Quantity (across all branches)

SELECT
    sku,
    item_name,
    category_name,
    SUM(total_sales_amount)                                AS total_sales,
    SUM(quantity_sold)                                     AS total_quantity,
    ROUND(SUM(total_sales_amount) / SUM(quantity_sold), 2) AS asp
FROM sales
GROUP BY sku, item_name, category_name
ORDER BY sku;